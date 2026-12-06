import json,re,collections
A=json.load(open('alts.json'))
def typ(h):
  if re.search(r'swim|trunks',h): return 'swim'
  if re.search(r'onesie|t-shirt|tshirt',h): return 'tee'
  if re.search(r'sweater|sweatshirt|knit',h): return 'knit'
  return 'shirt'
# (types, locale, regex, label, swap(old->new) or None)
P=[
 ('swim','pt-BR',r'\bsungas?\b','swim=briefs',{'sungas':'shorts de banho','sunga':'short de banho'}),
 ('swim','da',r'\bbade?trusse(r|rne)?\b|\btrusse(r|rne)?\b','swim=briefs',{'badetrusser':'badeshorts','badetrusserne':'badeshortsene'}),
 ('swim','no',r'\bbadetruse(r|ne)?\b|\btruse(r|ne)?\b','swim=briefs',{'badetruser':'badeshorts','badetrusene':'badeshortsene'}),
 ('swim','ru',r'плавк','swim=briefs',{'плавки':'шорты для плавания'}),
 ('swim','cs',r'\bplavky\b','swim=generic (review)',{'plavky':'plavkové šortky'}),
 ('tee','pl',r'śpiosz|kombinezon','onesie=sleeper/jumpsuit',{}),
 ('tee','da',r'heldragt','onesie=jumpsuit',{'heldragt':'body'}),
 ('tee','pt-BR',r'macacão|macaquinho','onesie=jumpsuit',{}),
 ('tee','fr',r'grenouill','onesie=sleepsuit',{}),
 ('tee','de',r'Strampler','onesie=romper (review)',{}),
 ('tee','nl',r'boxpak','onesie=sleepsuit',{}),
 ('tee','sv',r'sparkdräkt','onesie=sleepsuit',{}),
 ('tee','es',r'pelele','onesie=sleepsuit (review)',{}),
 ('tee','sv',r'tröj','tee=sweater word',{}),
 ('tee','*',r'Gracz|Ølmonster|Mælkemonster|Melkemonster|Oluthirvi|Isä \+ Minä|Monstro d|Papai \+ Eu|Tatuś \+ Ja|Wielkie kłopoty|Piwny|Mleczny|Monstruo de|Monstre de|Bierm|Biermonster|Pappa \+ jag|Far \+ mig|Papa \+ ich|Papá \+ yo|Papa \+ moi','slogan translated',{}),
 ('*','sv',r'\bi lager\b(?![- ]på)','stock word',{}),
 ('*','ru',r'в наличии','stock word',{}),
 ('*','de',r'auf Lager|vorrätig','stock word',{}),
 ('*','da',r'på lager','stock word',{}),('*','no',r'på lager','stock word',{}),
 ('*','nl',r'op voorraad','stock word',{}),('*','fi',r'varastossa','stock word',{}),
 ('shirt','sv',r'tröj','shirt=sweater word',{}),
 ('shirt','nl',r'\bshirts?\b(?!-)','button-up=shirt (review)',{}),
]
hits=[];cnt=collections.Counter()
for h,rows in A.items():
  t=typ(h)
  for r in rows:
    for l,v in r['tr'].items():
      for ty,loc,rx,lab,sw in P:
        if (ty in('*',t)) and loc in('*',l) and re.search(rx,v):
          new=v
          for o,n in sw.items(): new=re.sub(r'\b'+re.escape(o)+r'\b',n,new)
          hits.append({'handle':h,'type':t,'media':r['id'],'locale':l,'label':lab,'old':v,'swap':new if new!=v else None,'en':r['en']})
          cnt[(l,lab)]+=1
json.dump(hits,open('alt-scan.json','w'),ensure_ascii=False,indent=1)
for (l,lab),n in sorted(cnt.items()): print(f'{l:6} {lab:28} {n}')
print('total',len(hits),'listings',len({x["handle"] for x in hits}))
