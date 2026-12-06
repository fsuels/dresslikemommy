import sys,json,re,time
sys.path.insert(0,'/Users/fsuels/Projects/dresslikemommy')
from ops.scripts.store_health_check import Admin
from ops.scripts.shopify_admin_config import load_access_token, resolve_store_domain
a=Admin(resolve_store_domain(),load_access_token())
def g(q,v=None):
  for i in range(4):
    try: r=a.gql(q,v); return r.get('data',r)
    except Exception as e: time.sleep(3)
  raise SystemExit('gql failed')
B='/private/tmp/claude-501/s/194722550982/scratchpad/native/'
H=json.load(open(B+'groups3.json'))['rest']
first=['navy-raglan-daddy-and-me-sweatshirts','red-diamond-knit-daddy-and-me-sweaters']
trunks=[h for h in H if 'swim' in h]
tees=[h for h in H if h not in first and h not in trunks]
H=first+tees+trunks
L=['ru','el','ar','hi','he','ja','ko']
def strip_tables(s): return re.sub(r'<table.*?</table>','[TABLE]',s,flags=re.S)
def prose(s): return re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',strip_tables(s))).strip()
out={l:[] for l in L}
for h in H:
  pid=g('query($h:String!){productByHandle(handle:$h){id}}',{'h':h})['productByHandle']['id']
  q='query($id:ID!){translatableResource(resourceId:$id){translatableContent{key value} '+' '.join(f'{l.replace("-","_")}:translations(locale:"{l}"){{key value outdated}}' for l in L)+'}}'
  t=g(q,{'id':pid})['translatableResource']
  en={c['key']:c['value'] for c in t['translatableContent']}
  for l in L:
    tr={x['key']:x for x in t[l] or []}
    b=tr.get('body_html')
    if not b: print('MISSING',l,h); continue
    if b['outdated']: print('OUTDATED',l,h)
    out[l].append({'handle':h,'en_prose':prose(en['body_html']),'target_html_tables_removed':strip_tables(b['value'])})
for l in L: json.dump(out[l],open(B+f'review5/{l}.json','w'),ensure_ascii=False,indent=1)
print({l:len(out[l]) for l in L}); print('order',[h[:25] for h in H])
