import json,sys,re
sys.path.insert(0,'/Users/fsuels/Projects/dresslikemommy')
from ops.scripts.store_health_check import Admin
from ops.scripts.shopify_admin_config import load_access_token, resolve_store_domain
a=Admin(resolve_store_domain(), load_access_token()); g=lambda q,v=None:(lambda r:r.get('data',r))(a.gql(q,v))
S='/private/tmp/claude-501/s/194722550982/scratchpad/bimbi/'
h=sys.argv[1]
p=g('query($h:String!){productByHandle(handle:$h){id}}',{'h':h})['productByHandle']
r=g('query($id:ID!){translatableResource(resourceId:$id){translatableContent{key digest} translations(locale:"pl"){key value outdated}}}',{'id':p['id']})['translatableResource']
old=[t for t in r['translations'] if t['key']=='body_html'][0]['value']
dg=[c for c in r['translatableContent'] if c['key']=='body_html'][0]['digest']
json.dump({'handle':h,'id':p['id'],'pl_body_html':old},open(S+f'lata-before-{h}.json','w'),ensure_ascii=False)
new,n=re.subn(r'(<td[^>]*>\s*[^<\d]*?\d+\s*[-–]\s*\d+\s+)lata(\s*</td>)',r'\1lat\2',old)
print('cells',n)
if n==0: sys.exit()
x=g('mutation($id:ID!,$t:[TranslationInput!]!){translationsRegister(resourceId:$id,translations:$t){userErrors{message}}}',{'id':p['id'],'t':[{'locale':'pl','key':'body_html','value':new,'translatableContentDigest':dg}]})
rb=[t for t in g('query($id:ID!){translatableResource(resourceId:$id){translations(locale:"pl"){key value outdated}}}',{'id':p['id']})['translatableResource']['translations'] if t['key']=='body_html'][0]
log={'handle':h,'cells':n,'errors':x['translationsRegister']['userErrors'],'readback_equal':rb['value']==new,'outdated':rb['outdated'],'diff_only_lata':old.replace(' lata<','#')!=new and len(old)-len(new)==n}
print(log); json.dump(log,open(S+f'lata-log-{h}.json','w'))
