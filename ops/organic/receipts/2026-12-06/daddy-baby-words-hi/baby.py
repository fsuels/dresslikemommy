import json,sys,re,os
sys.path.insert(0,'/Users/fsuels/Projects/dresslikemommy')
from ops.scripts.store_health_check import Admin
from ops.scripts.shopify_admin_config import load_access_token, resolve_store_domain
a=Admin(resolve_store_domain(), load_access_token()); g=lambda q,v=None:(lambda r:r.get('data',r))(a.gql(q,v))
S='/private/tmp/claude-501/s/194722550982/scratchpad/bimbi/'
MAP={'sv':[('Bebis 6-9 månader','Baby 6-9 månader'),('Bebis 9-12 månader','Baby 9-12 månader')],
 'ko':[('아기 6~9개월','베이비 6~9개월'),('아기 9~12개월','베이비 9~12개월')],
 'ja':[('赤ちゃん6～9ヶ月','ベビー 6～9ヶ月'),('9～12ヶ月の赤ちゃん','ベビー 9～12ヶ月'),('赤ちゃん9～12ヶ月','ベビー 9～12ヶ月')]}
h,L=sys.argv[1],sys.argv[2]
def newval(cur):
  if L=='hi':
    if cur.startswith('बेबी '): return 'शिशु '+cur[len('बेबी '):]
    if cur.startswith('बच्चों के लिए '): return 'बच्चा '+cur[len('बच्चों के लिए '):]
    return None
  return dict(MAP[L]).get(cur)
p=g('query($h:String!){productByHandle(handle:$h){id options{name optionValues{id name}}}}',{'h':h})['productByHandle']
def tr(id):
  r=g('query($id:ID!,$l:String!){translatableResource(resourceId:$id){translatableContent{key digest} translations(locale:$l){key value outdated}}}',{'id':id,'l':L})['translatableResource']
  return {c['key']:c['digest'] for c in r['translatableContent']},{t['key']:t['value'] for t in r['translations']}
before={'handle':h,'locale':L,'options':[],'body_html':None}; log={'handle':h,'locale':L,'options':[],'cells':0}
for o in p['options']:
  if o['name'].lower()!='size': continue
  for v in o['optionValues']:
    dg,t=tr(v['id']); cur=t.get('name')
    if cur and newval(cur):
      before['options'].append({'id':v['id'],'en':v['name'],'value':cur})
      x=g('mutation($id:ID!,$t:[TranslationInput!]!){translationsRegister(resourceId:$id,translations:$t){userErrors{message}}}',{'id':v['id'],'t':[{'locale':L,'key':'name','value':newval(cur),'translatableContentDigest':dg['name']}]})
      _,t2=tr(v['id']); log['options'].append([v['name'],cur,t2.get('name'),t2.get('name')==newval(cur),x['translationsRegister']['userErrors']])
dg,t=tr(p['id']); b=t['body_html']; before['body_html']=b
nb=b; n=0
def sub(m):
  nv=newval(m.group(2).strip())
  return m.group(1)+nv+m.group(3) if nv else m.group(0)
nb,n=re.subn(r'(<td[^>]*>\s*)([^<]*?)(\s*</td>)',sub,nb)
log['cells']=n
os.makedirs(S+'baby-before',exist_ok=True); json.dump(before,open(S+f'baby-before/{h}.{L}.json','w'),ensure_ascii=False)
if n:
  x=g('mutation($id:ID!,$t:[TranslationInput!]!){translationsRegister(resourceId:$id,translations:$t){userErrors{message}}}',{'id':p['id'],'t':[{'locale':L,'key':'body_html','value':nb,'translatableContentDigest':dg['body_html']}]})
  _,t2=tr(p['id']); log['body_ok']=t2['body_html']==nb; log['body_err']=x['translationsRegister']['userErrors']
os.makedirs(S+'baby-log',exist_ok=True); json.dump(log,open(S+f'baby-log/{h}.{L}.json','w'),ensure_ascii=False)
print(json.dumps(log,ensure_ascii=False))
