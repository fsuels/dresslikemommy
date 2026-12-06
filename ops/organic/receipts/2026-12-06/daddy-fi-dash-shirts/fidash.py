import json,sys,re,datetime
sys.path.insert(0,'/Users/fsuels/Projects/dresslikemommy')
from ops.scripts.store_health_check import Admin
from ops.scripts.shopify_admin_config import load_access_token, resolve_store_domain
a=Admin(resolve_store_domain(), load_access_token()); g=lambda q,v=None:(lambda r:r.get('data',r))(a.gql(q,v))
S='/private/tmp/claude-501/s/194722550982/scratchpad/bimbi/'
D=json.load(open(S+'fi-dash.json'))
for h in sys.argv[1:]:
  v=D[h]
  r=g('query($id:ID!){translatableResource(resourceId:$id){translatableContent{key digest} translations(locale:"fi"){key value}}}',{'id':v['id']})['translatableResource']
  b=[t['value'] for t in r['translations'] if t['key']=='body_html'][0]; dg=[c['digest'] for c in r['translatableContent'] if c['key']=='body_html'][0]
  json.dump({'handle':h,'locale':'fi','body_html':b},open(S+f'fidash-before-{h}.json','w'),ensure_ascii=False)
  nb=b;n=0
  for c in v['cells']:
    nb,k=re.subn(r'(<tr[^>]*>\s*<td[^>]*>\s*)'+re.escape(c)+r'(\s*</td>)',lambda m:m.group(1)+c.replace('–','-')+m.group(2),nb); n+=k
  diff=sum(1 for x,y in zip(b,nb) if x!=y)
  assert n==len(v['cells']) and diff==n and len(b)==len(nb),(h,n,diff)
  x=g('mutation($id:ID!,$t:[TranslationInput!]!){translationsRegister(resourceId:$id,translations:$t){userErrors{message}}}',{'id':v['id'],'t':[{'locale':'fi','key':'body_html','value':nb,'translatableContentDigest':dg}]})
  rb=[t['value'] for t in g('query($id:ID!){translatableResource(resourceId:$id){translations(locale:"fi"){key value}}}',{'id':v['id']})['translatableResource']['translations'] if t['key']=='body_html'][0]
  print(h[:45],'cells',n,'ok',rb==nb,x['translationsRegister']['userErrors'],datetime.datetime.utcnow().strftime('%H:%M:%SZ'))
