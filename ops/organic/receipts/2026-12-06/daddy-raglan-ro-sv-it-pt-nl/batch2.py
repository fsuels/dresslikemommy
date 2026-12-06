import sys,json
sys.path.insert(0,'/Users/fsuels/Projects/dresslikemommy')
from ops.scripts.store_health_check import Admin
from ops.scripts.shopify_admin_config import load_access_token, resolve_store_domain
a=Admin(resolve_store_domain(),load_access_token()); g=lambda q,v=None:(lambda r:r.get('data',r))(a.gql(q,v))
pid=g('query{productByHandle(handle:"navy-raglan-daddy-and-me-sweatshirts"){id}}')['productByHandle']['id']
NEW={'ro':{'product_type':'Bluze sport tată și copil'},
 'sv':{'title':'Matchande tröjor för pappa och barn med marinblå raglanärmar','meta_title':'Tröjor för pappa och barn med raglanärmar | Dress Like Mommy'},
 'it':{'title':'Felpe coordinate papà e bimbo con maniche raglan blu navy','meta_title':'Felpe raglan blu navy papà e bimbo | Dress Like Mommy'}}
EXPECT_OLD={'ro':{'product_type':'Hanorace tată și copil'},'sv':{'title':'Matchande pappa och barn-tröjor med marinblå raglanärmar','meta_title':'Pappa och barn-tröjor med raglanärmar | Dress Like Mommy'},'it':{'title':'Felpe coordinate papà e bimbi con maniche raglan blu navy','meta_title':'Felpe raglan blu navy papà e bimbi | Dress Like Mommy'}}
W='--write' in sys.argv; before={}; log={}
for l,kv in NEW.items():
  Q='query($id:ID!,$l:String!){translatableResource(resourceId:$id){translatableContent{key digest} translations(locale:$l){key value outdated}}}'
  r=g(Q,{'id':pid,'l':l})['translatableResource']; dg={c['key']:c['digest'] for c in r['translatableContent']}; cur={x['key']:x['value'] for x in r['translations']}
  for k,v in kv.items():
    assert cur.get(k)==EXPECT_OLD[l][k],(l,k,cur.get(k)); assert len(v)<=65
  before[l]={k:cur[k] for k in kv}
  if W:
    res=g('mutation($id:ID!,$t:[TranslationInput!]!){translationsRegister(resourceId:$id,translations:$t){userErrors{message}}}',{'id':pid,'t':[{'locale':l,'key':k,'value':v,'translatableContentDigest':dg[k]} for k,v in kv.items()]})
    rb={x['key']:x for x in g(Q,{'id':pid,'l':l})['translatableResource']['translations']}
    log[l]={'err':res['translationsRegister']['userErrors'],**{k:{'equal':rb[k]['value']==v,'outdated':rb[k]['outdated']} for k,v in kv.items()}}
json.dump(before,open('batch2-before.json','w'),ensure_ascii=False,indent=1)
if W: json.dump({'after':NEW,'readback':log},open('batch2-log.json','w'),ensure_ascii=False,indent=1); print(log)
else: print('dry ok',before)
