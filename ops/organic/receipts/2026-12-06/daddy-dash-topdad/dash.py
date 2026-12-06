import json,sys,re
sys.path.insert(0,'/Users/fsuels/Projects/dresslikemommy')
from ops.scripts.store_health_check import Admin
from ops.scripts.shopify_admin_config import load_access_token, resolve_store_domain
a=Admin(resolve_store_domain(), load_access_token()); g=lambda q,v=None:(lambda r:r.get('data',r))(a.gql(q,v))
S='/private/tmp/claude-501/s/194722550982/scratchpad/bimbi/'
h,L=sys.argv[1],sys.argv[2]
cells=[r['value'] for r in json.load(open(S+'dash-hits.json')) if r['handle']==h and r['locale']==L]
pid=g('query($h:String!){productByHandle(handle:$h){id}}',{'h':h})['productByHandle']['id']
r=g('query($id:ID!,$l:String!){translatableResource(resourceId:$id){translatableContent{key digest} translations(locale:$l){key value}}}',{'id':pid,'l':L})['translatableResource']
b=[t['value'] for t in r['translations'] if t['key']=='body_html'][0]; dg=[c['digest'] for c in r['translatableContent'] if c['key']=='body_html'][0]
json.dump({'handle':h,'locale':L,'body_html':b},open(S+f'dash-before-{h}.{L}.json','w'),ensure_ascii=False)
nb=b;n=0
for c in cells:
  nb,k=re.subn(r'(<td[^>]*>\s*)'+re.escape(c)+r'(\s*</td>)',lambda m:m.group(1)+c.replace('–','-')+m.group(2),nb); n+=k
assert n==len(cells),(n,cells)
x=g('mutation($id:ID!,$t:[TranslationInput!]!){translationsRegister(resourceId:$id,translations:$t){userErrors{message}}}',{'id':pid,'t':[{'locale':L,'key':'body_html','value':nb,'translatableContentDigest':dg}]})
rb=[t['value'] for t in g('query($id:ID!,$l:String!){translatableResource(resourceId:$id){translations(locale:$l){key value}}}',{'id':pid,'l':L})['translatableResource']['translations'] if t['key']=='body_html'][0]
print(h[:40],L,'cells',n,'ok',rb==nb,x['translationsRegister']['userErrors'])
