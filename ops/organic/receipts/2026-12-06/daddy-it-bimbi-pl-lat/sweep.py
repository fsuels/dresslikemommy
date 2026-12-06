import json,sys,re,collections
sys.path.insert(0,'/Users/fsuels/Projects/dresslikemommy')
from ops.scripts.store_health_check import Admin
from ops.scripts.shopify_admin_config import load_access_token, resolve_store_domain
a=Admin(resolve_store_domain(), load_access_token()); g=lambda q,v=None:(lambda r:r.get('data',r))(a.gql(q,v))
S='/private/tmp/claude-501/s/194722550982/scratchpad/'
AL=json.load(open(S+'bimbi/aliases.json'))
def parse(t):
  t=(t or '').strip()
  for d in AL:
    for al in d['c']:
      e=re.escape(al).replace('\\ ',' ').replace(' ',r'\s+')
      m=re.match('^'+e+r'(\s+|\s*[-–/]\s*)(.+)$',t,re.I) or re.match(r'^(.+?)(\s+|\s*[-–/]\s*)'+e+'$',t,re.I)
      if m: return d['key'], ('/' in m.group(1) if m.re.pattern.startswith('^'+e) else '/' in m.group(2)), al
  return None,False,None
LOC=[l['locale'] for l in g('{shopLocales(published:true){locale primary}}')['shopLocales'] if not l['primary']]
hs=list(json.load(open(S+'cs/before.json')))
def q(id):
  Q='query($id:ID!){translatableResource(resourceId:$id){'+' '.join(f'{l.replace("-","_")}:translations(locale:"{l}"){{key value}}' for l in LOC)+'}}'
  t=g(Q,{'id':id})['translatableResource']; return {l:{x['key']:x['value'] for x in t[l.replace('-','_')]} for l in LOC}
rows=[]
for h in hs:
  p=g('query($h:String!){productByHandle(handle:$h){id status options{name optionValues{id name}}}}',{'h':h})['productByHandle']
  if not p: continue
  bodies=q(p['id'])
  for o in p['options']:
    if o['name'].lower()!='size': continue
    for v in o['optionValues']:
      er=parse(v['name'])[0]
      tr=q(v['id'])
      for l in LOC:
        val=tr[l].get('name')
        if not val: continue
        r,slash,al=parse(val)
        rows.append(dict(kind='option',handle=h,status=p['status'],id=v['id'],en=v['name'],en_role=er,locale=l,value=val,role=r,slash=slash))
  for l in LOC:
    b=bodies[l].get('body_html') or ''
    tb=(re.search(r'<table[\s\S]*?</table>',b) or [None])[0] if re.search(r'<table',b) else ''
    for tr_ in re.findall(r'<tr[\s\S]*?</tr>',tb or ''):
      c=re.search(r'<t[dh][^>]*>([\s\S]*?)</t[dh]>',tr_)
      if not c or '<th' in tr_[:40]: continue
      cell=re.sub(r'<[^>]+>','',c.group(1)).strip()
      r,slash,al=parse(cell)
      rows.append(dict(kind='table',handle=h,status=p['status'],locale=l,value=cell,role=r,slash=slash))
json.dump(rows,open(S+'bimbi/sweep.json','w'),ensure_ascii=False)
print(len(rows),'rows', len(hs),'handles', len(LOC),'locales')
