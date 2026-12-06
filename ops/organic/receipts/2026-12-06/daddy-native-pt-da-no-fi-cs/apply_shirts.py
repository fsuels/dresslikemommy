# Apply reviewed native-quality fixes to shirt body_html translations. usage: apply_shirts.py FIXES.json LANG [--write] [--only handle]
import sys,json,re
sys.path.insert(0,'/Users/fsuels/Projects/dresslikemommy')
from ops.scripts.store_health_check import Admin
from ops.scripts.shopify_admin_config import load_access_token, resolve_store_domain
F,L=sys.argv[1],sys.argv[2]; W='--write' in sys.argv
only=sys.argv[sys.argv.index('--only')+1] if '--only' in sys.argv else None
fx=[f for f in json.load(open(F))[L] if not only or f['handle']==only]
a=Admin(resolve_store_domain(), load_access_token())
g=lambda q,v=None:(lambda r:r.get('data',r))(a.gql(q,v))
tabs=lambda s:re.findall(r'<table.*?</table>',s,flags=re.S)
by={}
for f in fx: by.setdefault(f['handle'],[]).append(f)
log={}
for h,fs in by.items():
  pid=g('query($h:String!){productByHandle(handle:$h){id}}',{'h':h})['productByHandle']['id']
  t=g('query($id:ID!){translatableResource(resourceId:$id){translatableContent{key digest} translations(locale:"%s"){key value}}}'%L,{'id':pid})['translatableResource']
  dig={c['key']:c['digest'] for c in t['translatableContent']}['body_html']
  old=[x['value'] for x in t['translations'] if x['key']=='body_html'][0]
  new=old; bad=[]
  for f in fs:
    o=f['old']
    if '<' in o or '>' in o or new.count(o)!=1 or any(o in tb for tb in tabs(new)): bad.append(o); continue
    new=new.replace(o,f['new'])
  assert tabs(new)==tabs(old),h
  rec={'n':len(fs),'skipped':bad}
  if W and new!=old:
    json.dump({'id':pid,'locale':L,'body_html':old},open(f'shirt-before-{L}-{h}.json','w'),ensure_ascii=False)
    e=g('mutation($id:ID!,$t:[TranslationInput!]!){translationsRegister(resourceId:$id,translations:$t){userErrors{message}}}',{'id':pid,'t':[{'locale':L,'key':'body_html','value':new,'translatableContentDigest':dig}]})['translationsRegister']['userErrors']
    rb=[x['value'] for x in g('query($id:ID!){translatableResource(resourceId:$id){translations(locale:"%s"){key value}}}'%L,{'id':pid})['translatableResource']['translations'] if x['key']=='body_html'][0]
    rec.update(err=e,readback_equal=rb==new,tables_equal=tabs(rb)==tabs(old))
  log[h]=rec
print(json.dumps({'lang':L,'handles':len(log),'fixes':sum(v['n'] for v in log.values()),'skipped':sum(len(v['skipped']) for v in log.values()),'all_ok':all(v.get('readback_equal',True) and v.get('tables_equal',True) and not v.get('err') for v in log.values())}))
if W: json.dump(log,open(f'shirt-log-{L}.json','w'),ensure_ascii=False,indent=1)
