import json,re,sys,os
sys.path.insert(0,'/Users/fsuels/Projects/dresslikemommy')
from ops.scripts.store_health_check import Admin
from ops.scripts.shopify_admin_config import load_access_token, resolve_store_domain
a=Admin(resolve_store_domain(), load_access_token()); g=lambda q,v=None:(lambda r:r.get('data',r))(a.gql(q,v))
L=json.load(open('calidad.json'))['it_baby_wrong_role']; want={}
for x in L: want.setdefault(x['handle'],set()).add(x['label'])
only=None if sys.argv[1]=='ALL' else sys.argv[1].split(',')
Q='query($id:ID!){translatableResource(resourceId:$id){translatableContent{key digest} translations(locale:"it"){key value outdated}}}'
M='mutation($id:ID!,$t:[TranslationInput!]!){translationsRegister(resourceId:$id,translations:$t){userErrors{field message}}}'
before=json.load(open('before.json')) if os.path.exists('before.json') else {}
log=json.load(open('log.json')) if os.path.exists('log.json') else []
done={x['handle'] for x in log}
for h,labels in want.items():
  if h in done or (only and h not in only): continue
  pid=g('query($h:String!){productByHandle(handle:$h){id}}',{'h':h})['productByHandle']['id']
  t=g(Q,{'id':pid})['translatableResource']; dg={c['key']:c['digest'] for c in t['translatableContent']}
  b=[x for x in t['translations'] if x['key']=='body_html'][0]['value']; before[h]={'id':pid,'it':b}
  n=[0];hit=set()
  def tab(m):
    def c(mm):
      lab=mm.group(2)
      if lab in labels: n[0]+=1; hit.add(lab); return mm.group(1)+'Bebè'+lab[len('Bambino'):]+mm.group(3)
      return mm.group(0)
    return re.sub(r'(<t[dh][^>]*>\s*(?:<[^>/][^>]*>\s*)*)(Bambino [^<]*?)(\s*<)',c,m.group(0))
  nb=re.sub(r'<table[\s\S]*?</table>',tab,b)
  assert nb.replace('Bebè ','Bambino ')==b.replace('Bebè ','Bambino '), h
  if hit!=labels: print('LABEL MISMATCH',h,labels-hit); continue
  e=g(M,{'id':pid,'t':[{'locale':'it','key':'body_html','value':nb,'translatableContentDigest':dg['body_html']}]})['translationsRegister']['userErrors']
  rb=[x for x in g(Q,{'id':pid})['translatableResource']['translations'] if x['key']=='body_html'][0]
  ok=rb['value']==nb and not rb['outdated']; log.append({'handle':h,'cells':n[0],'labels':sorted(hit),'errors':e,'readback':ok}); print(h[:50],n[0],e,ok)
json.dump(before,open('before.json','w'),ensure_ascii=False); json.dump(log,open('log.json','w'),ensure_ascii=False,indent=1)
print('total cells',sum(x['cells'] for x in log),'listings',len(log),'bad',sum(1 for x in log if x['errors'] or not x['readback']))
