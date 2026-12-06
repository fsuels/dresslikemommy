import sys,re,json;sys.path.insert(0,'ops/scripts');import organic_engine as oe
S='/private/tmp/claude-501/-Users-fsuels-Projects-dresslikemommy/4b5d421b-a917-4fbb-9908-439a3909a205/scratchpad/stk/'
A=oe.Admin('dresslikemommy-com.myshopify.com')
c=None;P=[]
while True:
  r=A.gql('query($c:String){collectionByHandle(handle:"mommy-and-me"){products(first:100,after:$c){pageInfo{hasNextPage endCursor} nodes{id handle status title seo{title description} descriptionHtml}}}}',{'c':c});r=r.get('data',r)['collectionByHandle']['products'];P+=r['nodes']
  if not r['pageInfo']['hasNextPage']:break
  c=r['pageInfo']['endCursor']
P=[p for p in P if p['status']=='ACTIVE']
PAT={'en':r"\bin[- ]stock\b|\bstocked\b|\bon hand\b|\bwarehouse\b|\bready to ship\b|\bships (?:today|same day|within 24)|\bour store\b|\bin store\b|\bfree returns?\b|\b\d+[- ]day returns?\b|\bbest[- ]?sell",
'es':r"\ben (?:stock|existencia)\b|\balmac[eé]n\b|\bdisponible(?:s)? (?:para env[ií]o )?inmediat|\bdevoluci[oó]n(?:es)? gratis|\bm[aá]s vendid|\btienda f[ií]sica",
'de':r"\bauf Lager\b|\bvorr[aä]tig|\bLager(?:bestand|haus)?\b(?! ?-?look)|\bsofort lieferbar|\bkostenlose? R[uü]ckgabe|\bBestseller",
'fr':r"\ben stock\b|\bentrep[oô]t|\bexp[eé]di[eé] (?:le jour|sous 24)|\bretours? gratuits?|\bmeilleures? ventes?\b",
'pl':r"\bna stanie\b|\bmagazyn|\bdost[eę]pn\w* od r[eę]ki|\bdarmow\w* zwrot|\bbestseller",
'ro':r"\bîn stoc\b|\bdepozit|\bexpediat imediat|\bretur gratuit|\bcele mai v[aâ]ndute",
'it':r"\bin magazzino\b|\bdisponibil\w* subito|\bpronta consegna|\breso gratuito|\bpi[uù] vendut"}
hits=[]
for p in P:
  for l,pat in PAT.items():
    if l=='en': f={'body_html':p['descriptionHtml'] or '','meta_title':p['seo']['title'] or '','meta_description':p['seo']['description'] or '','title':p['title']}
    else:
      q=A.gql('query($id:ID!,$l:String!){translatableResource(resourceId:$id){translations(locale:$l){key value}}}',{'id':p['id'],'l':l});q=q.get('data',q)
      f={x['key']:x['value'] for x in q['translatableResource']['translations'] if x['key'] in ('body_html','meta_title','meta_description','title')}
    for k,v in f.items():
      txt=re.sub('<[^>]+>',' ',v)
      for m in re.finditer(pat,txt,re.I):
        hits.append([p['handle'],l,k,m.group(0),txt[max(0,m.start()-60):m.end()+40].replace('\n',' ')])
json.dump(hits,open(S+'hits.json','w'),ensure_ascii=False,indent=1)
print('listings',len(P),'hits',len(hits))
for h in hits: print(h[0][:30],h[1],h[2],'|',h[3],'|',h[4])
