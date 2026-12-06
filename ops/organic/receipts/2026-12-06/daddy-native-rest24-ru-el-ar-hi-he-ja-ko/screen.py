import json,re,sys
f=json.load(open(sys.argv[1]))
for l,xs in f.items():
  print('=====',l,len(xs))
  for i,x in enumerate(xs):
    fl=[]
    if re.findall(r'\d',x['old'])!=re.findall(r'\d',x['new']): fl.append('DIGITS')
    if len(x['new'])>len(x['old'])*1.6+20: fl.append('LONG')
    if re.search(r'(?i)cotton|polyester|viscose|nylon|хлоп|полиэ|βαμβ|πολυεσ|綿|ポリ|면|폴리|قطن|כותנה|सूती|कॉटन',x['old']+x['new']): fl.append('MAT')
    print(i,x['handle'][:22],'|',x['old'][:90],'→',x['new'][:90],'|',x['why'][:60],' '.join(fl))
