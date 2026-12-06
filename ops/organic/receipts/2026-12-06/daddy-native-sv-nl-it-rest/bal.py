import json,re,sys
d=json.load(open('before.json')); n=json.load(open(sys.argv[1])); bad=0
for h,ls in n.items():
  for l,b in ls.items():
    for t in ['strong','p','li','a','div','span','ul','em']:
      o=len(re.findall(r'<%s[\s>]'%t,b)); c=len(re.findall(r'</%s>'%t,b))
      o0=len(re.findall(r'<%s[\s>]'%t,d[h][l]['body_html'][0])); c0=len(re.findall(r'</%s>'%t,d[h][l]['body_html'][0]))
      if o-c!=o0-c0: print('UNBAL',list(d).index(h),l,t,o,c,o0,c0); bad+=1
print('bad',bad)
