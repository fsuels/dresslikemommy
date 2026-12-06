# usage: python3 apply.py LOCALE ; fails closed if check finds anything
import json,sys,subprocess,datetime
sys.path.insert(0,'/Users/fsuels/Projects/dresslikemommy')
from ops.scripts.store_health_check import Admin
from ops.scripts.shopify_admin_config import load_access_token, resolve_store_domain
S='/private/tmp/claude-501/s/194722550982/scratchpad/seolen/'
L=sys.argv[1]
chk=subprocess.run(['python3',S+'check.py',L],capture_output=True,text=True).stdout
if ' bad 0' not in chk.splitlines()[0]: print('ABORT',chk); sys.exit(1)
a=Admin(resolve_store_domain(), load_access_token()); g=lambda q,v=None:(lambda r:r.get('data',r))(a.gql(q,v))
o=json.load(open(S+f'out-{L}.json'))
before={};log=[]
for h,v in o.items():
  pid=g('query($h:String!){productByHandle(handle:$h){id}}',{'h':h})['productByHandle']['id']
  r=g('query($id:ID!,$l:String!){translatableResource(resourceId:$id){translatableContent{key digest} translations(locale:$l){key value}}}',{'id':pid,'l':L})['translatableResource']
  dg={c['key']:c['digest'] for c in r['translatableContent']}; cur={t['key']:t['value'] for t in r['translations']}
  before[h]={'meta_title':cur.get('meta_title'),'meta_description':cur.get('meta_description')}
  if 'meta_title' not in dg or 'meta_description' not in dg: log.append([h,'NO_DIGEST']); continue
  x=g('mutation($id:ID!,$t:[TranslationInput!]!){translationsRegister(resourceId:$id,translations:$t){userErrors{message}}}',{'id':pid,'t':[{'locale':L,'key':'meta_title','value':v['title'],'translatableContentDigest':dg['meta_title']},{'locale':L,'key':'meta_description','value':v['description'],'translatableContentDigest':dg['meta_description']}]})
  rb={t['key']:t for t in g('query($id:ID!,$l:String!){translatableResource(resourceId:$id){translations(locale:$l){key value outdated}}}',{'id':pid,'l':L})['translatableResource']['translations']}
  ok=rb.get('meta_title',{}).get('value')==v['title'] and rb.get('meta_description',{}).get('value')==v['description'] and not rb['meta_title']['outdated']
  log.append([h,ok,x['translationsRegister']['userErrors']])
json.dump(before,open(S+f'before-{L}.json','w'),ensure_ascii=False,indent=1)
json.dump({'at':datetime.datetime.utcnow().isoformat()+'Z','log':log},open(S+f'log-{L}.json','w'),ensure_ascii=False,indent=1)
print(L,'written',len(log),'ok',sum(1 for l in log if l[1] is True),'bad',[l for l in log if l[1] is not True][:5])
