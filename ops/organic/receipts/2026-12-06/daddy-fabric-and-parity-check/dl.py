import sys,json,time
sys.path.insert(0,'/Users/fsuels/Projects/dresslikemommy')
from ops.scripts.store_health_check import Admin
from ops.scripts.shopify_admin_config import load_access_token, resolve_store_domain
a=Admin(resolve_store_domain(),load_access_token())
def g(q,v=None):
  for i in range(5):
    try: r=a.gql(q,v); return r.get('data',r)
    except Exception: time.sleep(4)
  raise SystemExit('fail')
B='/private/tmp/claude-501/s/194722550982/scratchpad/native/'
G=json.load(open(B+'groups3.json')); H=G['sweaters']+G['shirts']+G['rest']
L=['ar','cs','da','de','el','es','fi','fr','he','hi','it','ja','ko','nl','no','pl','pt-BR','ro','ru','sv']
out={}
for h in H:
  p=g('query($h:String!){productByHandle(handle:$h){id status title tags descriptionHtml metafield(namespace:"shopify",key:"fabric"){value references(first:10){nodes{... on Metaobject{handle displayName}}}}}}',{'h':h})['productByHandle']
  q='query($id:ID!){translatableResource(resourceId:$id){'+' '.join(f'{l.replace("-","_")}:translations(locale:"{l}"){{key value outdated}}' for l in L)+'}}'
  t=g(q,{'id':p['id']})['translatableResource']
  mf=p['metafield']; fab=[n.get('displayName') or n.get('handle') for n in ((mf.get('references') or {}).get('nodes') or [])] if mf else []; fab=fab or ([mf['value']] if mf else [])
  out[h]={'id':p['id'],'status':p['status'],'title':p['title'],'fabric':fab,'en':p['descriptionHtml'],'tr':{l:{x['key']:x for x in (t[l.replace('-','_')] or [])} for l in L}}
json.dump(out,open(B+'fab/all48.json','w'),ensure_ascii=False)
print(len(out)); print({h[:35]:(v['status'],v['fabric']) for h,v in out.items()})
