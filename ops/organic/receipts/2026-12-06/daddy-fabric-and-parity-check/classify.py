import json,re
d=json.load(open('/private/tmp/claude-501/s/194722550982/scratchpad/native/fab/all48.json'))
COT={'en':r'cotton','es':r'algod','fr':r'coton','de':r'baumwoll','it':r'cotone','pt-BR':r'algod','nl':r'katoen','pl':r'bawełn','ro':r'bumbac','sv':r'bomull','da':r'bomuld','no':r'bomull','fi':r'puuvill','cs':r'bavln','el':r'βαμβ','ru':r'хлоп','ar':r'قطن|قطني','he':r'כותנה','hi':r'कॉटन|सूती|कपास','ja':r'綿|コットン','ko':r'면|코튼'}
BL={'en':r'blend','es':r'mezcla','fr':r'mélange','de':r'mischung|gemisch','it':r'mist|miscel','pt-BR':r'mistura|mescla','nl':r'mix|mengsel|gemengd','pl':r'mieszank|mieszan','ro':r'amestec','sv':r'blandning','da':r'blanding','no':r'blanding','fi':r'sekoit','cs':r'směs','el':r'μείγμα|μίγμα|μεικτ','ru':r'смес','ar':r'مزيج|خليط|ممزوج','he':r'תערובת','hi':r'मिश्रण|मिश्रित|ब्लेंड','ja':r'混|ブレンド','ko':r'혼방|혼합|블렌드'}
PURE={'en':r'100\s*%|pure'}
def cls(lang,html):
  t=re.sub(r'<table.*?</table>',' ',html,flags=re.S); t=re.sub(r'<[^>]+>',' ',t); t=re.sub(r'\s+',' ',t)
  ms=list(re.finditer(COT[lang],t,flags=re.I))
  if lang=='ko': ms=[m for m in re.finditer(r'(?<![가-힣])면(?![가-힣])|면\s?(소재|원단|혼방|100)|코튼',t)]
  if not ms: return 'none',''
  kinds=[]; ctx=[]
  for m in ms:
    w=t[max(0,m.start()-30):m.end()+30]
    kinds.append('blend' if re.search(BL[lang],w,flags=re.I) else 'cotton'); ctx.append(w)
  k='blend' if all(x=='blend' for x in kinds) else ('cotton' if all(x=='cotton' for x in kinds) else 'mixed')
  return k,' || '.join(ctx)[:200]
G=json.load(open('/private/tmp/claude-501/s/194722550982/scratchpad/native/groups3.json'))
scope=[h for h in G['shirts']+G['rest'] if 'swim' not in h and 'sweat' not in h]
FAB={'69622399073':'Cotton','69622366305':'Polyester'}
rows=[]
for h in scope:
  v=d[h]; fab='+'.join(FAB.get(x,x[-6:]) for x in re.findall(r'Metaobject/(\d+)',' '.join(v['fabric'])))
  ek,ec=cls('en',v['en'])
  tr={}
  for l,x in v['tr'].items():
    b=x.get('body_html')
    tr[l]=cls(l,b['value'])[0] if b else 'MISSING'
  rows.append({'handle':h,'field':fab,'en':ek,'en_ctx':ec,'tr':tr})
json.dump(rows,open('/private/tmp/claude-501/s/194722550982/scratchpad/native/fab/fabric-table.json','w'),ensure_ascii=False,indent=1)
L=sorted(rows[0]['tr'])
print('handle | field | EN | '+' '.join(L))
for r in rows:
  print(r['handle'][:38],'|',r['field'],'|',r['en'],'|',' '.join({'blend':'B','cotton':'C','mixed':'M','none':'-','MISSING':'?'}[r['tr'][l]] for l in L))
