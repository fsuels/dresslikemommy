import sys,json
sys.path.insert(0,'/Users/fsuels/Projects/dresslikemommy')
from ops.scripts.store_health_check import Admin
from ops.scripts.shopify_admin_config import load_access_token, resolve_store_domain
a=Admin(resolve_store_domain(),load_access_token()); g=lambda q,v=None:(lambda r:r.get('data',r))(a.gql(q,v))
pid=g('query{productByHandle(handle:"navy-raglan-daddy-and-me-sweatshirts"){id}}')['productByHandle']['id']
Q='query($id:ID!){translatableResource(resourceId:$id){translatableContent{key digest} translations(locale:"ro"){key value outdated}}}'
r=g(Q,{'id':pid})['translatableResource']; dg={c['key']:c['digest'] for c in r['translatableContent']}; cur={x['key']:x['value'] for x in r['translations']}
NEW={'title':'Bluze sport asortate tată și copil cu mâneci raglan bleumarin','meta_title':'Bluze sport raglan bleumarin tată și copil | Dress Like Mommy','meta_description':'Bluze sport asortate în blocuri de culoare pentru tată și copil, corp crem, mâneci bleumarin, guler roșu. Copil 1-2 până la 11-12 ani, tată M–XL.'}
assert len(NEW['title'])<=65 and len(NEW['meta_title'])<=65 and 110<=len(NEW['meta_description'])<=155
json.dump({'id':pid,'locale':'ro','before':{k:cur[k] for k in NEW}},open('ro-before.json','w'),ensure_ascii=False,indent=1)
res=g('mutation($id:ID!,$t:[TranslationInput!]!){translationsRegister(resourceId:$id,translations:$t){userErrors{message}}}',{'id':pid,'t':[{'locale':'ro','key':k,'value':v,'translatableContentDigest':dg[k]} for k,v in NEW.items()]})
rb={x['key']:x for x in g(Q,{'id':pid})['translatableResource']['translations']}
log={k:{'equal':rb[k]['value']==v,'outdated':rb[k]['outdated']} for k,v in NEW.items()}
json.dump({'errors':res['translationsRegister']['userErrors'],'after':NEW,'readback':log},open('ro-log.json','w'),ensure_ascii=False,indent=1)
print(res['translationsRegister']['userErrors'],log)
