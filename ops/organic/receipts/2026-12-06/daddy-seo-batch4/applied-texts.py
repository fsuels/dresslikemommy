# Daddy & Me batch 4 (CEO yes 2026-12-06): sv swim pairs + residual 66-79 shirt titles, es/de/fr
B=' | Dress Like Mommy'
COT={'es':'Algodón de manga corta, niños de 1 a 10 años y papá M–3XL.','de':'Kurzarm aus Baumwolle, Kinder 1–10 Jahre und Papa M–3XL.','fr':'Coton à manches courtes, enfants 1–10 ans et papa M–3XL.'}
NOCOT={'es':'Manga corta, niños de 1 a 10 años y papá M–3XL, cada talla por persona.','de':'Kurzarm, Kinder 1–10 Jahre und Papa M–3XL, jede Größe pro Person.','fr':'Manches courtes, enfants 1–10 ans et papa M–3XL, une taille par personne.'}
def pair(l,short,long,cotton=True):
    tail=(COT if cotton else NOCOT)[l]
    if l=='es': return ('Camisas papá y peque: '+short+B, f'Camisas de botones a juego para papá y peque: {long}. {tail}')
    if l=='de': return ('Hemden Papa und Kind: '+short+B, f'Partnerlook: Knopfhemden für Papa und Kind, {long}. {tail}')
    if l=='fr': return ('Chemises papa et enfant, '+short+B, f'Chemises boutonnées assorties papa et enfant : {long}. {tail}')
S={  # handle: {locale: (short, long)}
'matching-dad-son-cotton-hawaiian-shirts-palm-print-men-kids':{'de':('Palmen Navy auf Weiß','marineblaue Palmen auf Weiß'),'fr':('palmiers marine','palmiers marine sur blanc')},
'matching-men-s-boys-cotton-floral-button-down-shirts-green-daisy-print':{'es':('margaritas verdes','margaritas verdes'),'de':('grüne Gänseblümchen','grüne Gänseblümchen'),'fr':('marguerites vertes','marguerites vertes')},
'men-s-kids-matching-tropical-floral-cotton-shirt-short-sleeve-button-up-white-holiday-resort-print-dad-son':{'de':('Tropenblüten, Creme','Tropenblüten auf Creme')},
'men-s-cotton-floral-short-sleeve-button-up-shirt-navy-blue':{'es':('flores pequeñas azul','flores pequeñas en azul'),'de':('kleine Blüten, Blau','kleine Blüten auf Blau'),'fr':('petites fleurs bleues','petites fleurs sur bleu')},
'men-s-short-sleeve-cotton-button-up-shirt-gray-paisley-print':{'fr':('cachemire gris','cachemire gris')},
'navy-floral-cotton-short-sleeve-button-down-shirt-for-men-boys':{'es':('floral azul marino','flores en azul marino'),'de':('Blumen in Navy','Blumenmuster in Navy'),'fr':('floral bleu marine','fleurs bleu marine')},
'men-s-boys-matching-hawaiian-shirt-tropical-leaf-rose-print-cotton-short-sleeve':{'fr':('roses rouges','roses rouges sur blanc')},
'men-s-kids-matching-hawaiian-shirt-blue-tropical-cotton-short-sleeve-button-up':{'de':('Palmen im Abendrot','Palmen im Abendrot, Blau'),'fr':('palmiers au couchant','palmiers au couchant, bleu')},
'matching-men-s-and-boys-100-cotton-floral-short-sleeve-button-up-shirt-navy-multi':{'es':('medallones marino','flores en medallón azul marino'),'de':('Blütenmedaillons','Blütenmedaillons auf Marine'),'fr':('rosaces sur marine','rosaces fleuries sur marine')},
'men-s-boys-matching-tropical-floral-shirt-100-cotton-short-sleeve':{'de':('große Blüten, Navy','große Blüten auf Marine'),'fr':('grandes fleurs marine','grandes fleurs sur marine')},
'matching-dad-son-navy-tropical-cotton-shirts':{'fr':('tropical marine','fleurs tropicales bleu marine')},
'daddy-and-me-matching-floral-shirts-black-rose-print-short-sleeve-button-up-set':{'es':('rosas sobre negro','rosas sobre negro',False),'fr':('roses sur noir','roses sur noir',False)},
'men-kids-matching-tropical-leaf-print-cotton-short-sleeve-shirt-cream-green':{'es':('hojas verdes y crema','hojas verdes sobre crema'),'de':('grüne Blätter, Creme','grüne Blätter auf Creme'),'fr':('feuilles vertes','feuilles vertes sur crème')},
'matching-father-son-tropical-floral-shirt-100-cotton-short-sleeve-button-up-teal-green':{'de':('Blüten in Petrol','zarte Blüten in Petrol'),'fr':('fleurs bleu canard','fleurs bleu canard clair')},
'men-s-boys-cotton-hawaiian-shirt-tropical-leaf-print-short-sleeve-button-up-green-black':{'de':('Dschungelblätter','dunkelgrüne Dschungelblätter'),'fr':('jungle vert foncé','feuilles de jungle vert foncé')},
'matching-dad-son-tropical-cotton-button-up-shirts-set-navy-leaf-print-short-sleeve':{'es':('hojas azul marino','hojas en azul marino'),'de':('Blätter auf Navy','Blätter auf Marineblau'),'fr':('feuillage marine','feuillage bleu marine')},
'matching-dad-son-tropical-cotton-button-up-shirts-teal-palm-print':{'de':('Palmblätter, Petrol','Palmblätter in Petrolgrün'),'fr':('palmes bleu canard','palmes bleu canard')},
'family-matching-dad-son-tropical-palm-cotton-shirts-blue':{'es':('palmeras en azul','palmeras en azul'),'fr':('palmiers sur bleu','palmiers sur bleu')},
}
T={h:{l:pair(l,*v) for l,v in d.items()} for h,d in S.items()}
SV={
'father-and-son-matching-swim-trunks-tropical-floral-print-family-swimwear':('Matchande badbyxor far och son – blommönster'+B,'Matchande badbyxor för pappa och barn med tropiskt blommönster, resårmidja och dragsko, för strand och pool. Pappa M–2XL, barn 2–12 år.'),
'matching-dad-and-son-pink-black-color-block-swim-shorts':('Matchande badbyxor far och son – rosa/svart'+B,'Matchande badshorts för pappa och barn i rosa och svart blockfärg, med resårmidja och dragsko för stranden. Pappa M–2XL, barn 2–12 år.'),
'father-and-son-matching-swim-trunks-bold-cow-print-family-beachwear':('Matchande badbyxor far och son – komönster'+B,'Matchande badbyxor för pappa och barn med svartvitt komönster, resårmidja och dragsko. Tvättas i maskin. Pappa M–2XL, barn 2–12 år.'),
}
for h,v in SV.items(): T.setdefault(h,{})['sv']=v
