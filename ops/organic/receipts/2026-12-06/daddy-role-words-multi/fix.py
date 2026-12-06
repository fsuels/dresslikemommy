import json,re,sys,os
sys.path.insert(0,'/Users/fsuels/Projects/dresslikemommy')
from ops.scripts.store_health_check import Admin
from ops.scripts.shopify_admin_config import load_access_token, resolve_store_domain
a=Admin(resolve_store_domain(), load_access_token()); g=lambda q,v=None:(lambda r:r.get('data',r))(a.gql(q,v))
WF=json.load(open('../itbaby/calidad.json'))['word_fix']
LOCS=['pl','ja','el','hi','pt-BR','he','ko','ar','ru']
d=json.load(open('before.json')); only=None if sys.argv[1]=='ALL' else sys.argv[1].split(',')
M='mutation($id:ID!,$t:[TranslationInput!]!){translationsRegister(resourceId:$id,translations:$t){userErrors{field message}}}'
Q='query($id:ID!,$l:String!){translatableResource(resourceId:$id){translations(locale:$l){key value outdated}}}'
log=json.load(open('log.json')) if os.path.exists('log.json') else []
done={(x['handle'],x['locale']) for x in log}
for h,v in d.items():
  if only and h not in only: continue
  for l in LOCS:
    m=WF.get(l) or {}; b=v.get(l)
    if not m or not b or (h,l) in done: continue
    keys=sorted(m,key=len,reverse=True); n=[0]; changed=[]
    pat=re.compile(r'(<t[dh][^>]*>\s*(?:<[^>/][^>]*>\s*)*)('+'|'.join(map(re.escape,keys))+r')(?=[\s\d(（])')
    def c(mm): n[0]+=1; changed.append(mm.group(2)); return mm.group(1)+m[mm.group(2)]
    nb=re.sub(r'<table[\s\S]*?</table>',lambda t: pat.sub(c,t.group(0)),b)
    if not n[0]: continue
    strip=lambda s: re.sub('|'.join(map(re.escape,sorted(set(keys)|set(m.values()),key=len,reverse=True))),'',s)
    assert strip(nb)==strip(b),(h,l)
    assert re.sub(r'<table[\s\S]*?</table>','',nb)==re.sub(r'<table[\s\S]*?</table>','',b)
    e=g(M,{'id':v['id'],'t':[{'locale':l,'key':'body_html','value':nb,'translatableContentDigest':v['digest']}]})['translationsRegister']['userErrors']
    rb=[x for x in g(Q,{'id':v['id'],'l':l})['translatableResource']['translations'] if x['key']=='body_html'][0]
    ok=rb['value']==nb and not rb['outdated']
    log.append({'handle':h,'locale':l,'cells':n[0],'words':sorted(set(changed)),'errors':e,'readback':ok}); print(h[:40],l,n[0],e,ok)
json.dump(log,open('log.json','w'),ensure_ascii=False,indent=1)
print('total cells',sum(x['cells'] for x in log),'pages',len(log),'listings',len({x['handle'] for x in log}),'bad',sum(1 for x in log if x['errors'] or not x['readback']))
