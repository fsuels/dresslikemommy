import sys,json,datetime;sys.path.insert(0,'/Users/fsuels/Projects/dresslikemommy')
from ops.scripts.store_health_check import Admin
from ops.scripts.shopify_admin_config import load_access_token, resolve_store_domain
a=Admin(resolve_store_domain(), load_access_token())
g=lambda q,v=None:(lambda r:r.get('data',r))(a.gql(q,v))
D,bf,nf,tf,out=sys.argv[1:6]
d=json.load(open(D+'/'+bf));nb=json.load(open(D+'/'+nf));T=json.load(open(D+'/'+tf)) if tf!='-' else {}
M='mutation($id:ID!,$t:[TranslationInput!]!){translationsRegister(resourceId:$id,translations:$t){userErrors{field message}}}'
log=[]
for h in d:
  for l in tuple(__import__('os').environ.get('LOCS','es,de,fr').split(',')):
    t=[]
    if l in nb.get(h,{}): t.append({'locale':l,'key':'body_html','value':nb[h][l],'translatableContentDigest':d[h]['digest']['body_html']})
    if l in T.get(h,{}): t.append({'locale':l,'key':'title','value':T[h][l],'translatableContentDigest':d[h]['digest']['title']})
    if not t: continue
    e=g(M,{'id':d[h]['id'],'t':t})['translationsRegister']['userErrors']
    log.append({'handle':h,'locale':l,'keys':[x['key'] for x in t],'errors':e})
    if e: print('ERR',h,l,e)
q='query($id:ID!){translatableResource(resourceId:$id){sv:translations(locale:"sv"){key value outdated} nl:translations(locale:"nl"){key value outdated} it:translations(locale:"it"){key value outdated}}}'
ok=bad=outd=0
for h in d:
  t=g(q,{'id':d[h]['id']})['translatableResource']
  for l in tuple(__import__('os').environ.get('LOCS','es,de,fr').split(',')):
    m={x['key']:x for x in t[l]}
    outd+=m['title']['outdated']+m['body_html']['outdated']
    if m['body_html']['value']==nb.get(h,{}).get(l,d[h][l]['body_html'][0]) and m['title']['value']==T.get(h,{}).get(l,d[h][l]['title'][0]): ok+=1
    else: bad+=1; print('MISMATCH',h,l)
print('writes',len(log),'readback ok',ok,'bad',bad,'outdated',outd)
json.dump({'applied_at':datetime.datetime.utcnow().isoformat()+'Z','log':log,'readback_ok':ok,'mismatch':bad,'outdated':outd},open(D+'/'+out,'w'),indent=1)
