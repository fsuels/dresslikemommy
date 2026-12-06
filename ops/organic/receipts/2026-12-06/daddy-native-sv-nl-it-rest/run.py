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
          if len(ms)==1:
            st=[];cl=[]
            for m in _re.finditer(r'<(/?)(\w+)[^>]*>',ms[0].group(0)):
              if m.group(1):
                if st and st[-1][0]==m.group(2): st.pop()
                else: cl.append('</%s>'%m.group(2))
              else: st.append((m.group(2),m.group(0)))
            r=nn
            if cl: r=(r[:-1]+''.join(cl)+':') if r.endswith(':') else ''.join(cl)+r
            r=r+''.join(t for _,t in st)
            b=b[:ms[0].start()]+r+b[ms[0].end():]; n+=1; print('TAGFIX',list(B).index(h),l,repr(ms[0].group(0)[:90])); break
        else: print('MISS',list(B).index(h),l,o[:80]); miss+=1
    if b!=d[h][l]['body_html'][0]: new.setdefault(h,{})[l]=b
print('miss',miss,'edits',n,'pages',sum(len(v) for v in new.values()))
json.dump(new,open(D+'/'+sys.argv[4],'w'),ensure_ascii=False)
