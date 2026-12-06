import json,re,sys
sys.path.insert(0,'/Users/fsuels/Projects/dresslikemommy')
from ops.scripts.store_health_check import Admin
from ops.scripts.shopify_admin_config import load_access_token, resolve_store_domain
a=Admin(resolve_store_domain(), load_access_token()); g=lambda q,v=None:(lambda r:r.get('data',r))(a.gql(q,v))
d=json.load(open('before.json')); only=sys.argv[1].split(',') if sys.argv[1]!='ALL' else None
SKIP={'dynamic-duo-father-and-son-matching-swim-trunks-family-beachwear-set'}
M='mutation($id:ID!,$t:[TranslationInput!]!){translationsRegister(resourceId:$id,translations:$t){userErrors{field message}}}'
Q='query($id:ID!){translatableResource(resourceId:$id){translations(locale:"cs"){key value outdated}}}'
log=json.load(open('log.json')) if __import__('os').path.exists('log.json') else []
done={x['handle'] for x in log}
cell=re.compile(r'(<t[dh][^>]*>\s*(?:<[^>/][^>]*>\s*)*)(Táta|Máma)(?=[\s<])')
for h,v in d.items():
  if h in SKIP or h in done or (only and h not in only): continue
  b=v['cs']; n=[0]
  def tab(m):
    def c(mm): n[0]+=1; return mm.group(1)+{'Táta':'Tatínek','Máma':'Maminka'}[mm.group(2)]
    return cell.sub(c,m.group(0))
  nb=re.sub(r'<table[\s\S]*?</table>',tab,b)
  if not n[0]: continue
  assert nb.replace('Tatínek','Táta').replace('Maminka','Máma')==b.replace('Tatínek','Táta').replace('Maminka','Máma')
  e=g(M,{'id':v['id'],'t':[{'locale':'cs','key':'body_html','value':nb,'translatableContentDigest':v['digest']}]})['translationsRegister']['userErrors']
  rb=[x for x in g(Q,{'id':v['id']})['translatableResource']['translations'] if x['key']=='body_html'][0]
  ok=rb['value']==nb and not rb['outdated']
  log.append({'handle':h,'cells':n[0],'errors':e,'readback':ok}); print(h[:50],n[0],e,ok)
json.dump(log,open('log.json','w'),ensure_ascii=False,indent=1)
print('total cells',sum(x['cells'] for x in log),'listings',len(log),'bad',sum(1 for x in log if not x['readback'] or x['errors']))
