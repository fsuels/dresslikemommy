import sys,json
sys.path.insert(0,'/Users/fsuels/Projects/dresslikemommy')
from ops.scripts.store_health_check import Admin
from ops.scripts.shopify_admin_config import load_access_token, resolve_store_domain
a=Admin(resolve_store_domain(),load_access_token())
g=lambda q,v=None:(lambda r:r.get('data',r))(a.gql(q,v))
W='--write' in sys.argv
d=json.load(open('ja.json')); before={}; log={}
Q='query($id:ID!){translatableResource(resourceId:$id){translatableContent{key digest value} translations(locale:"ja"){key value outdated}}}'
for h,p in d.items():
  if 'セット' in p['seo']['description'] or 'set' in p['seo']['description'].lower(): continue
  r=g(Q,{'id':p['id']})['translatableResource']
  cur={t['key']:t for t in r['translations']}
  md=cur.get('meta_description',{}).get('value','')
  if 'Tシャツセット' not in md: continue
  new=md.replace('Tシャツセット','Tシャツ')
  dg=[c['digest'] for c in r['translatableContent'] if c['key']=='meta_description'][0]
  before[h]=md; print(h[:45],'|',len(md),'->',len(new)); print('  ',new)
  if W:
    res=g('mutation($id:ID!,$t:[TranslationInput!]!){translationsRegister(resourceId:$id,translations:$t){userErrors{message}}}',{'id':p['id'],'t':[{'locale':'ja','key':'meta_description','value':new,'translatableContentDigest':dg}]})
    rb={t['key']:t for t in g(Q,{'id':p['id']})['translatableResource']['translations']}['meta_description']
    log[h]={'err':res['translationsRegister']['userErrors'],'readback_equal':rb['value']==new,'outdated':rb['outdated']}
json.dump(before,open('before.json','w'),ensure_ascii=False,indent=1)
if W: json.dump(log,open('log.json','w'),ensure_ascii=False,indent=1); print(json.dumps(log))
