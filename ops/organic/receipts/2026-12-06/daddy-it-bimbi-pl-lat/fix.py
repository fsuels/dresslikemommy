import json,sys,re
sys.path.insert(0,'.')
from ops.scripts.store_health_check import Admin
from ops.scripts.shopify_admin_config import load_access_token, resolve_store_domain
a=Admin(resolve_store_domain(), load_access_token())
g=lambda q,v=None:(lambda r:r.get('data',r))(a.gql(q,v))
S='/private/tmp/claude-501/s/194722550982/scratchpad/bimbi/'
b=json.load(open(S+'before-it.json'))
h=sys.argv[1]; v=b[h]
old=v['tr']['body_html']['value']
# only first-column cells of the size table
new,n=re.subn(r'(<td[^>]*>\s*)Bambino/a(\s)',r'\1Bimbi\2',old)
assert n==9,n
assert old.replace('Bambino/a','Bimbi')==new
r=g('mutation($id:ID!,$t:[TranslationInput!]!){translationsRegister(resourceId:$id,translations:$t){userErrors{message} translations{key}}}',{'id':v['id'],'t':[{'locale':'it','key':'body_html','value':new,'translatableContentDigest':v['content']['body_html']['digest']}]})
print(r)
rb=g('query($id:ID!){translatableResource(resourceId:$id){translations(locale:"it"){key value outdated}}}',{'id':v['id']})['translatableResource']['translations']
t=[x for x in rb if x['key']=='body_html'][0]
log={'handle':h,'cells':n,'readback_equal':t['value']==new,'outdated':t['outdated'],'bambino_a_left':t['value'].count('Bambino/a')}
print(log); json.dump(log,open(S+f'log-{h}.json','w'))
