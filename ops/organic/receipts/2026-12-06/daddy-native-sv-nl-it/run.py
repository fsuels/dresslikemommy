import json,sys
D=sys.argv[1]; ns={'__file__':D+'/'+sys.argv[2]}; exec(open(D+'/'+sys.argv[2]).read(),ns); B=ns['B']
d=json.load(open(D+'/'+sys.argv[3]))
miss=0;new={};n=0
for h,ls in B.items():
  for l,pairs in ls.items():
    b=d[h][l]['body_html'][0]
    for o,nw in pairs:
      for v,nn in [(o,nw),(o.replace(' :','\xa0:'),nw.replace(' :','\xa0:')),(o.replace("'",'’'),nw.replace("'",'’')),(o.replace(' :','\xa0:').replace("'",'’'),nw.replace(' :','\xa0:').replace("'",'’'))]:
        if v in b:
          if b.count(v)>1: print('MULTI',h[:25],l,v[:50])
          b=b.replace(v,nn); n+=1; break
      else:
        import re as _re
        for oo,nn in [(o,nw),(o.replace(' :','\xa0:'),nw.replace(' :','\xa0:'))]:
          pat=''.join(_re.escape(c)+'(?:<[^>]+>)*' for c in oo[:-1])+_re.escape(oo[-1])
          ms=list(_re.finditer(pat,b))
          if len(ms)==1: b=b[:ms[0].start()]+nn+b[ms[0].end():]; n+=1; print('TAGFIX',list(B).index(h),l,repr(ms[0].group(0)[:90])); break
        else: print('MISS',list(B).index(h),l,o[:80]); miss+=1
    if b!=d[h][l]['body_html'][0]: new.setdefault(h,{})[l]=b
print('miss',miss,'edits',n,'pages',sum(len(v) for v in new.values()))
json.dump(new,open(D+'/'+sys.argv[4],'w'),ensure_ascii=False)
