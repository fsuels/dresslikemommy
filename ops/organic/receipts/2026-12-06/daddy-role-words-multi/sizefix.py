import json,re,sys
sys.path.insert(0,'/Users/fsuels/Projects/dresslikemommy')
from ops.scripts.store_health_check import Admin
from ops.scripts.shopify_admin_config import load_access_token, resolve_store_domain
a=Admin(resolve_store_domain(), load_access_token()); g=lambda q,v=None:(lambda r:r.get('data',r))(a.gql(q,v))
h='matching-family-striped-cardigans-navy-and-red-heart-embroidery-knit-sweaters-for-mom-dad-and-kids'
d=json.load(open('before.json')); pid=d[h]['id']; dg=d[h]['digest']
MAP={'hi':{'माँ':None,'पिता':None,'_s':{'एस':'S','एम':'M','एल':'L','एक्सएल':'XL','2एक्सएल':'2XL','3एक्सएल':'3XL'}},
     'ru':{'Мама':None,'Папа':None,'_s':{'С':'S','М':'M','Л':'L'}}}
Q='query($id:ID!,$l:String!){translatableResource(resourceId:$id){translations(locale:$l){key value outdated}}}'
M='mutation($id:ID!,$t:[TranslationInput!]!){translationsRegister(resourceId:$id,translations:$t){userErrors{field message}}}'
log=[];cur={}
for l,m in MAP.items():
  b=[x for x in g(Q,{'id':pid,'l':l})['translatableResource']['translations'] if x['key']=='body_html'][0]['value']; cur[l]=b
  roles=[k for k in m if k!='_s']; n=[0]
  pat=re.compile(r'(<t[dh][^>]*>\s*(?:<[^>/][^>]*>\s*)*(?:'+'|'.join(roles)+r') )([^<\s]+)(\s*<)')
  def c(mm):
    s=mm.group(2)
    if s in m['_s']: n[0]+=1; return mm.group(1)+m['_s'][s]+mm.group(3)
    return mm.group(0)
  nb=re.sub(r'<table[\s\S]*?</table>',lambda t: pat.sub(c,t.group(0)),b)
  assert re.sub(r'<table[\s\S]*?</table>','',nb)==re.sub(r'<table[\s\S]*?</table>','',b)
  e=g(M,{'id':pid,'t':[{'locale':l,'key':'body_html','value':nb,'translatableContentDigest':dg}]})['translationsRegister']['userErrors']
  rb=[x for x in g(Q,{'id':pid,'l':l})['translatableResource']['translations'] if x['key']=='body_html'][0]
  log.append({'handle':h,'locale':l,'cells':n[0],'errors':e,'readback':rb['value']==nb and not rb['outdated']}); print(log[-1])
json.dump({'before':cur,'log':log},open('sizefix.json','w'),ensure_ascii=False)
