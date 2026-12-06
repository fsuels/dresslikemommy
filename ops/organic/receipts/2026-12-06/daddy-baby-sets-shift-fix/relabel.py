# -*- coding: utf-8 -*-
# Relabel first-column cells of localized size-chart tables from the product's own translated Size option values.
import sys,re,json; sys.path.insert(0,'.')
from ops.scripts.store_health_check import Admin
from ops.scripts.shopify_admin_config import load_access_token, resolve_store_domain
a=Admin(resolve_store_domain(), load_access_token())
L=['ar','cs','da','de','el','es','fi','fr','he','hi','it','ja','ko','nl','no','pl','pt-BR','ro','ru','sv']
handles=sys.argv[1].split(','); execute='--execute' in sys.argv; R=sys.argv[2]
cellre=re.compile(r'(<tr>\s*<td>)(.*?)(</td>)',re.S)
def tables(html):
  return [(m.start(),m.end()) for m in re.finditer(r'<table.*?</table>',html,re.S)]
out=[]
for h in handles:
  p=a.gql('query($h:String!){productByHandle(handle:$h){id descriptionHtml options{name optionValues{id name}}}}',{'h':h})['productByHandle']
  size=[o for o in p['options'] if o['name'].lower()=='size'][0]['optionValues']
  lab={}
  for ov in size:
    for l in L:
      t=a.gql('query($i:ID!,$l:String!){translatableResource(resourceId:$i){translations(locale:$l){key value outdated}}}',{'i':ov['id'],'l':l})['translatableResource']['translations']
      v=[x['value'] for x in t if x['key']=='name']
      lab.setdefault(l,{})[ov['name']]=v[0] if v else None
  src=p['descriptionHtml']; st=tables(src)
  srclabels=[[c[1].strip() for c in cellre.findall(src[s:e])] for s,e in st]
  tr=a.gql('query($i:ID!){translatableResource(resourceId:$i){translatableContent{key digest} '+' '.join(f'{l.replace("-","_")}:translations(locale:"{l}"){{key value outdated}}' for l in L)+'}}',{'i':p['id']})['translatableResource']
  dig=[c['digest'] for c in tr['translatableContent'] if c['key']=='body_html'][0]
  regs=[]
  for l in L:
    body=[x for x in tr[l.replace('-','_')] if x['key']=='body_html'][0]['value']
    lt=tables(body)
    if len(lt)!=len(st): out.append({'handle':h,'locale':l,'skip':'table count differs'}); continue
    new=body; changed=0; problems=[]
    for (s,e),labels in reversed(list(zip(lt,srclabels))):
      seg=new[s:e]; cells=cellre.findall(seg)
      if len(cells)!=len(labels): problems.append(f'rows {len(cells)} vs {len(labels)}'); continue
      sold=[x for x in labels if x in lab[l]]
      if not sold: continue  # not a size table keyed by sold sizes
      k=iter(labels)
      def rep(m):
        en=next(k); loc=lab[l].get(en)
        return m.group(1)+(loc if loc else m.group(2))+m.group(3)
      seg2=cellre.sub(rep,seg)
      missing=[x for x in labels if not lab[l].get(x)]
      if missing: problems.append(f'no translated label for {missing}')
      if seg2!=seg: changed+=1; new=new[:s]+seg2+new[e:]
    rec={'handle':h,'locale':l,'tables_changed':changed,'problems':problems}
    if changed and not problems: regs.append({'locale':l,'key':'body_html','value':new,'translatableContentDigest':dig}); rec['before_cells']=[c[1] for c in cellre.findall(body)][:16]; rec['after_cells']=[c[1] for c in cellre.findall(new)][:16]
    out.append(rec)
  if execute and regs:
    res=a.gql('mutation($id:ID!,$t:[TranslationInput!]!){translationsRegister(resourceId:$id,translations:$t){userErrors{field message} translations{locale}}}',{'id':p['id'],'t':regs})['translationsRegister']
    out.append({'handle':h,'registered':len(res['translations'] or []),'errors':res['userErrors']})
json.dump(out,open(R,'w'),ensure_ascii=False,indent=1)
for o in out:
  if 'registered' in o or o.get('problems') or o.get('skip'): print(o)
  elif o['tables_changed']: print(o['handle'][:35],o['locale'],'changed',o['after_cells'][:4])
