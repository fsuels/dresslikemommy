import json,re
d=json.load(open('all48.json'))
def st(h):
  h=h or ''
  return {'p':len(re.findall(r'<p[\s>]',h)),'li':len(re.findall(r'<li[\s>]',h)),'h':len(re.findall(r'<h[1-6][\s>]',h)),'tbl':len(re.findall(r'<table',h)),'tr':len(re.findall(r'<tr[\s>]',h)),'chars':len(re.sub(r'<[^>]+>','',re.sub(r'<table.*?</table>','',h,flags=re.S)))}
rows=[];L=sorted(next(iter(d.values()))['tr'])
for h,v in d.items():
  e=st(v['en']); r={'handle':h,'en':e,'tr':{}}
  for l in L:
    b=v['tr'][l].get('body_html'); t=st(b['value'] if b else '')
    diff={k:t[k]-e[k] for k in ('p','li','h','tbl','tr') if t[k]!=e[k]}
    ratio=round(t['chars']/max(1,e['chars']),2)
    r['tr'][l]={'missing':not b,'outdated':bool(b and b['outdated']),'diff':diff,'ratio':ratio}
  rows.append(r)
json.dump(rows,open('parity.json','w'),ensure_ascii=False,indent=1)
bad=[(r['handle'],l,x) for r in rows for l,x in r['tr'].items() if x['missing'] or x['outdated'] or x['diff']]
print('pairs',len(rows)*len(L),'with structure gap',len(bad))
from collections import Counter
print('by listing',Counter(b[0][:40] for b in bad).most_common(50))
print('by lang',Counter(b[1] for b in bad))
lowr=[(r['handle'][:35],l,x['ratio']) for r in rows for l,x in r['tr'].items() if x['ratio']<0.6 and l not in('ja','ko','zh')]
print('low text ratio (<0.6, non-CJK):',len(lowr),lowr[:15])
