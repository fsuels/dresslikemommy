# Native-quality prose fixes on Daddy sweaters; tables byte-identical. usage: fix.py LANG [--write] [handles...]
import sys,json,re
sys.path.insert(0,'/Users/fsuels/Projects/dresslikemommy')
from ops.scripts.store_health_check import Admin
from ops.scripts.shopify_admin_config import load_access_token, resolve_store_domain
R={
'pl':[('Rodzinna historia:','W rodzinnym stylu:'),
 ('Stosować się do metki z instrukcją pielęgnacji wszytej w każde ubranie.','Postępuj zgodnie z metką z instrukcją pielęgnacji wszytą w każde ubranie.'),
 ('Wybierz rozmiar dla każdego z osobna i stwórzcie wspólną stylizację.','Wybierz rozmiar osobno dla każdego z was, aby stworzyć wspólną stylizację.'),
 ('o kartkach świątecznych i świątecznych zdjęciach.','o kartkach i zdjęciach świątecznych.'),
 ('ze swetrem, który obecnie dobrze pasuje.','ze swetrem, który teraz dobrze leży.'),
 ('a długość ubrania to długość górnej części garderoby.','a długość ubrania to długość swetra.')],
'ro':[('din tricot reiat','din tricot patent'),
 ('garnitură crem la decolteu','bordură crem la decolteu'),
 ('Garnitură în dungi:','Margini în dungi:')],
'it':[('e la lunghezza del capo è la lunghezza della parte superiore.','e la lunghezza del capo è quella del maglione.')],
}
R.update({
'es':[('el largo de la prenda es el largo de la parte de arriba.','el largo de la prenda es el del suéter.')],
'de':[('die Gesamtlänge ist die Länge des Oberteils.','die Gesamtlänge ist die Länge des Pullovers.'),('Weihnachtskarten und Weihnachtsfotos.','Weihnachtskarten und Festtagsfotos.')],
'fr':[('la longueur du vêtement est la longueur du haut.','la longueur du vêtement est celle du pull.'),('les âges enfant sont','les âges des enfants sont')],
'nl':[('de lengte van het bovenstuk.','de lengte van de trui.'),('Kies voor ieder een eigen maat, dan zijn jullie helemaal matchend.','Kies voor ieder een eigen maat voor jullie bijpassende look.')],
'sv':[('plagglängden avser överdelens längd.','plagglängden är tröjans längd.')],
})
L=sys.argv[1]; W='--write' in sys.argv
H=[h for h in sys.argv[2:] if not h.startswith('--')] or ['navy-cable-crew-daddy-and-me-sweaters','burgundy-trim-crew-daddy-and-me-sweaters','charcoal-layered-daddy-and-me-sweaters','red-cable-crew-daddy-and-me-sweaters','red-striped-cuff-daddy-and-me-sweaters']
a=Admin(resolve_store_domain(), load_access_token())
g=lambda q,v=None:(lambda r:r.get('data',r))(a.gql(q,v))
tabs=lambda s:re.findall(r'<table.*?</table>',s,flags=re.S)
log={}
for h in H:
  pid=g('query($h:String!){productByHandle(handle:$h){id}}',{'h':h})['productByHandle']['id']
  t=g('query($id:ID!){translatableResource(resourceId:$id){translatableContent{key digest} translations(locale:"%s"){key value}}}'%L,{'id':pid})['translatableResource']
  dig={c['key']:c['digest'] for c in t['translatableContent']}['body_html']
  old=[x['value'] for x in t['translations'] if x['key']=='body_html'][0]
  new=old; hits=[]
  for o,n in R[L]:
    c=new.count(o); hits.append(c); new=new.replace(o,n)
  assert tabs(new)==tabs(old), h
  log[h]={'hits':hits}
  if W and new!=old:
    json.dump({'id':pid,'locale':L,'body_html':old},open(f'before-{L}-{h}.json','w'),ensure_ascii=False)
    r=g('mutation($id:ID!,$t:[TranslationInput!]!){translationsRegister(resourceId:$id,translations:$t){userErrors{message}}}',{'id':pid,'t':[{'locale':L,'key':'body_html','value':new,'translatableContentDigest':dig}]})
    e=r['translationsRegister']['userErrors']
    rb=[x['value'] for x in g('query($id:ID!){translatableResource(resourceId:$id){translations(locale:"%s"){key value}}}'%L,{'id':pid})['translatableResource']['translations'] if x['key']=='body_html'][0]
    log[h].update(err=e,readback_equal=rb==new,tables_equal=tabs(rb)==tabs(old),old_left=[rb.count(o) for o,n in R[L]])
print(json.dumps(log,ensure_ascii=False))
if W: json.dump(log,open(f'log-{L}.json','w'),ensure_ascii=False,indent=1)
