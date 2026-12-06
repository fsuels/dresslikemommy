# 9 tees: EN search description size phrase + all 20 translations re-registered. usage: tees9.py [--write] [--only handle-prefix]
import sys,json
sys.path.insert(0,'/Users/fsuels/Projects/dresslikemommy')
from ops.scripts.store_health_check import Admin
from ops.scripts.shopify_admin_config import load_access_token, resolve_store_domain
W='--write' in sys.argv; only=sys.argv[sys.argv.index('--only')+1] if '--only' in sys.argv else ''
# per locale: (old phrase, [preferred new, shorter fallback])
R={
'cs':[('Miminko od 6 měsíců do 12 let',['Od miminka 6 měsíců po dítě 12 let'])],
'da':[('Baby 6 måneder til 12 år',['Størrelser fra baby 6 måneder til børn 12 år','Fra baby 6 måneder til børn 12 år','Baby 6 mdr. til barn 12 år'])],
'de':[('Von Baby 6 Monate bis 12 Jahre',['Von Baby 6 Monate bis Kind 12 Jahre']),('Baby 6 Monate bis 12 Jahre',['Größen von Baby 6 Monate bis Kind 12 Jahre','Von Baby 6 Monate bis Kind 12 Jahre','Baby 6 Monate bis Kind 12 Jahre'])],
'el':[('Μωρό 6 μηνών έως 12 ετών',['Μεγέθη από μωρό 6 μηνών έως παιδί 12 ετών','Από μωρό 6 μηνών έως παιδί 12 ετών','Μωρό 6 μηνών έως παιδί 12 ετών']),('Βρεφικά 6 μηνών έως 12 ετών',['Από μωρό 6 μηνών έως παιδί 12 ετών'])],
'es':[('de bebé 6 meses a 12 años',['de bebé 6 meses a niños de 12 años']),('Bebé de 6 meses a 12 años',['Tallas de bebé 6 meses a niños de 12 años','De bebé 6 meses a niños de 12 años','Bebé 6 meses a niños 12 años'])],
'fi':[('Vauvan koot 6 kk–12 v',['Koot vauvasta 6 kk lapseen 12 v']),('Vauva 6 kk – 12 vuotta',['Koot vauvasta 6 kk lapseen 12 vuotta','Vauvasta 6 kk lapseen 12 v','Vauva 6 kk–lapsi 12 v']),('Vauva 6 kk–12 v',['Koot vauvasta 6 kk lapseen 12 v','Vauvasta 6 kk lapseen 12 v','Vauva 6 kk–lapsi 12 v'])],
'fr':[('du bébé 6 mois à 12 ans',["du bébé 6 mois à l'enfant de 12 ans"]),('Bébé 6 mois à 12 ans',['Tailles bébé 6 mois à enfant 12 ans','Du bébé 6 mois à enfant 12 ans','Bébé 6 mois à enfant 12 ans'])],
'he':[('תינוק 6 חודשים עד 12 שנים',['מידות מתינוק 6 חודשים עד ילד 12 שנים','מתינוק 6 חודשים עד ילד 12 שנים','תינוק 6 חודשים עד ילד 12 שנים'])],
'ja':[('ベビー6か月〜12歳',['ベビー6か月〜キッズ12歳'])],
'ko':[('아기 6개월~12세',['아기 6개월~아동 12세'])],
'nl':[('Baby 6 maanden t/m 12 jaar',['Maten van baby 6 maanden t/m kind 12 jaar','Van baby 6 maanden t/m kind 12 jaar','Baby 6 mnd t/m kind 12 jaar'])],
'no':[('Baby 6 mnd. til 12 år',['Fra baby 6 mnd. til barn 12 år','Baby 6 mnd.–barn 12 år']),('Baby 6 måneder til 12 år',['Størrelser fra baby 6 måneder til barn 12 år','Fra baby 6 måneder til barn 12 år','Baby 6 mnd.–barn 12 år'])],
'pt-BR':[('Bebê de 6 meses a 12 anos',['Tamanhos de bebê 6 meses a crianças de 12 anos','De bebê 6 meses a crianças de 12 anos','Bebê 6 meses a criança 12 anos'])],
'ro':[('Bebeluș 6 luni – 12 ani',['Mărimi de la bebeluș 6 luni la copil 12 ani','De la bebeluș 6 luni la copil 12 ani','Bebeluș 6 luni–copil 12 ani','Bebe 6 luni–copil 12 ani']),('Bebeluș 6 luni–12 ani',['Mărimi de la bebeluș 6 luni la copil 12 ani','De la bebeluș 6 luni la copil 12 ani','Bebeluș 6 luni–copil 12 ani','Bebe 6 luni–copil 12 ani']),('Bebe 6 luni–12 ani',['Mărimi de la bebeluș 6 luni la copil 12 ani','De la bebeluș 6 luni la copil 12 ani','Bebeluș 6 luni–copil 12 ani','Bebe 6 luni–copil 12 ani'])],
'ru':[('малыш от 6 мес. до 12 лет',['от малыша 6 мес. до ребёнка 12 лет']),('Малыши от 6 месяцев до 12 лет',['От малышей 6 месяцев до детей 12 лет'])],
'sv':[('Bebis 6 mån till 12 år',['Från bebis 6 mån till barn 12 år','Bebis 6 mån till barn 12 år']),('Baby 6 månader till 12 år',['Storlekar från bebis 6 månader till barn 12 år','Från bebis 6 månader till barn 12 år','Bebis 6 mån till barn 12 år'])],
}
EXTRA={'sv':[('Matchande tröjor för pappa','Matchande T-shirts för pappa')]}
a=Admin(resolve_store_domain(), load_access_token())
g=lambda q,v=None:(lambda r:r.get('data',r))(a.gql(q,v))
P=json.load(open('before9.json')); log={}
locs=[l['locale'] for l in g('{shopLocales{locale}}')['shopLocales'] if l['locale']!='en']
for h,r in P.items():
  if not h.startswith(only): continue
  plan={};
  for l in locs:
    d=r['tr'][l]['meta_description']['value']; nd=d; ch=None
    for o,news in R.get(l,[]):
      if o in nd:
        for n in news:
          c=nd.replace(o,n,1)
          if len(c)<=155: nd=c; ch=n; break
        else: raise SystemExit(f'too long {h} {l}')
        break
    for o2,n2 in EXTRA.get(l,[]): nd=nd.replace(o2,n2)
    assert len(nd)<=155
    plan[l]={'old':d,'new':nd,'changed':nd!=d,'len':len(nd)}
  assert len(r['new'])<=155
  rec={'en_old':r['old'],'en_new':r['new'],'title':r['title'],'plan':plan}
  if W:
    e=g('mutation($p:ProductUpdateInput!){productUpdate(product:$p){userErrors{message}}}',{'p':{'id':r['id'],'seo':{'title':r['title'],'description':r['new']}}})
    e=(e.get('productUpdate') or e)['userErrors'] if isinstance(e,dict) else e
    t=g('query($id:ID!){translatableResource(resourceId:$id){translatableContent{key value digest}}}',{'id':r['id']})['translatableResource']
    dig={c['key']:c for c in t['translatableContent']}
    assert dig['meta_description']['value']==r['new'], 'EN not updated'
    errs=[]
    for l in locs:
      x=g('mutation($id:ID!,$t:[TranslationInput!]!){translationsRegister(resourceId:$id,translations:$t){userErrors{message}}}',{'id':r['id'],'t':[{'locale':l,'key':'meta_description','value':plan[l]['new'],'translatableContentDigest':dig['meta_description']['digest']}]})['translationsRegister']['userErrors']
      if x: errs.append((l,x))
    q='query($id:ID!){product(id:$id){seo{title description}} translatableResource(resourceId:$id){'+' '.join(f'l{i}:translations(locale:"{l}"){{key value outdated}}' for i,l in enumerate(locs))+'}}'
    rb=g(q,{'id':r['id']})
    bad=[];outd=[]
    for i,l in enumerate(locs):
      m={x['key']:x for x in rb['translatableResource'][f'l{i}']}
      if m['meta_description']['value']!=plan[l]['new']: bad.append(l)
      outd+=[(l,k) for k,x in m.items() if x['outdated'] and k in('meta_description','meta_title')]
    rec.update(en_err=e,reg_err=errs,en_readback=rb['product']['seo'],readback_bad=bad,outdated=outd)
  log[h]=rec
  print(h[:22],'EN',len(r['new']),'changed',sum(p['changed'] for p in plan.values()),'maxlen',max(p['len'] for p in plan.values()),('bad',rec.get('readback_bad'),'outdated',rec.get('outdated'),'err',rec.get('en_err'),rec.get('reg_err')) if W else '')
json.dump(log,open(('log9' if W else 'plan9')+(('-'+only[:12]) if only else '')+'.json','w'),ensure_ascii=False,indent=1)
