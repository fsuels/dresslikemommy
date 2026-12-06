# usage: python3 check.py LOCALE  -> validates out-LOCALE.json against work-LOCALE.json (fail closed)
import json,sys,re
S='/private/tmp/claude-501/s/194722550982/scratchpad/seolen/'
L=sys.argv[1]; B=' | Dress Like Mommy'
w=json.load(open(S+f'work-{L}.json')); o=json.load(open(S+f'out-{L}.json'))
bad=[]
for h in w:
  if h not in o: bad.append((h,'missing')); continue
  t,d=o[h].get('title',''),o[h].get('description','')
  if not t.endswith(B): bad.append((h,'title must end with brand'))
  if len(t)>65: bad.append((h,f'title {len(t)}>65'))
  if len(t)-len(B)<15: bad.append((h,'title too short'))
  if not (110<=len(d)<=155): bad.append((h,f'description {len(d)} not 110-155'))
  if re.search(r'(?i)https?://|1688|\$|€|free shipping|bestsell|best-sell|in stock',t+d): bad.append((h,'forbidden claim/link/price'))
  if 'Dress Like Mommy' in d: bad.append((h,'brand in description'))
for h in o:
  if h not in w: bad.append((h,'not in work list'))
print(L,'pairs',len(w),'bad',len(bad)); [print(' ',b) for b in bad[:40]]
