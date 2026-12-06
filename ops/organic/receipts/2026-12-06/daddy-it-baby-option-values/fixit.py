import json,sys,os
sys.path.insert(0,'/Users/fsuels/Projects/dresslikemommy')
from ops.scripts.store_health_check import Admin
from ops.scripts.shopify_admin_config import load_access_token, resolve_store_domain
a=Admin(resolve_store_domain(), load_access_token()); g=lambda q,v=None:(lambda r:r.get('data',r))(a.gql(q,v))
hs=sorted({x['handle'] for x in json.load(open('../itbaby/log.json'))}); only=None if sys.argv[1]=='ALL' else sys.argv[1].split(',')
Q='query($id:ID!){translatableResource(resourceId:$id){translatableContent{key value digest} translations(locale:"it"){key value outdated}}}'
M='mutation($id:ID!,$t:[TranslationInput!]!){translationsRegister(resourceId:$id,translations:$t){userErrors{field message}}}'
log=json.load(open('log-it.json')) if os.path.exists('log-it.json') else []; done={x['id'] for x in log}
for h in hs:
  if only and h not in only: continue
  p=g('query($h:String!){productByHandle(handle:$h){options{name optionValues{id name}}}}',{'h':h})['productByHandle']
  for o in p['options']:
    for v in o['optionValues']:
      if v['id'] in done: continue
      t=g(Q,{'id':v['id']})['translatableResource']; tr=[x for x in t['translations'] if x['key']=='name']
      cur=tr[0]['value'] if tr else None
      if not cur or not cur.startswith('Bambino ') or not v['name'].startswith('Baby'): continue
      new='Bebè'+cur[len('Bambino'):]
      e=g(M,{'id':v['id'],'t':[{'locale':'it','key':'name','value':new,'translatableContentDigest':t['translatableContent'][0]['digest']}]})['translationsRegister']['userErrors']
      rb=[x for x in g(Q,{'id':v['id']})['translatableResource']['translations'] if x['key']=='name'][0]
      log.append({'handle':h,'id':v['id'],'en':v['name'],'before':cur,'after':new,'errors':e,'readback':rb['value']==new and not rb['outdated']}); print(h[:40],v['name'],cur,'->',new,e,log[-1]['readback'])
json.dump(log,open('log-it.json','w'),ensure_ascii=False,indent=1)
print('values',len(log),'bad',sum(1 for x in log if x['errors'] or not x['readback']))
