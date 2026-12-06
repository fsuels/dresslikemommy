import json,sys,collections
sys.path.insert(0,'/Users/fsuels/Projects/dresslikemommy')
from ops.scripts.store_health_check import Admin
from ops.scripts.shopify_admin_config import load_access_token, resolve_store_domain
a=Admin(resolve_store_domain(), load_access_token()); g=lambda q,v=None:(lambda r:r.get('data',r))(a.gql(q,v))
WF=json.load(open('../itbaby/calidad.json'))['word_fix']
LOC=['cs','ja','ko','pl','ar','he','hi','ru']
hs=list(json.load(open('../cs/before.json')))
Q='query($id:ID!){translatableResource(resourceId:$id){translatableContent{key value digest} '+' '.join(f'{l.replace("-","_")}:translations(locale:"{l}"){{key value outdated}}' for l in LOC)+'}}'
rows=[]
for h in hs:
  p=g('query($h:String!){productByHandle(handle:$h){options{name optionValues{id name}}}}',{'h':h})['productByHandle']
  for o in p['options']:
    if o['name'].lower()!='size': continue
    for v in o['optionValues']:
      t=g(Q,{'id':v['id']})['translatableResource']
      for l in LOC:
        tr=[x for x in t[l.replace('-','_')] if x['key']=='name']
        cur=tr[0]['value'] if tr else None
        rows.append({'handle':h,'id':v['id'],'en':v['name'],'locale':l,'value':cur,'digest':t['translatableContent'][0]['digest']})
json.dump(rows,open('scan.json','w'),ensure_ascii=False)
c=collections.Counter();ex={}
for r in rows:
  if not r['value']: continue
  for k in sorted(WF.get(r['locale'],{}),key=len,reverse=True):
    if r['value'].startswith(k+' ') or r['value'].startswith(k) and r['value'][len(k):len(k)+1].isdigit():
      c[(r['locale'],k)]+=1; ex.setdefault((r['locale'],k),r['handle'][:30]+' '+r['value']); break
print('values scanned',len(rows)); [print(k,n,ex[k]) for k,n in sorted(c.items())]
