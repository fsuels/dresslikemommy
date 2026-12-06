# Native-shopper pass, es/de/fr (CEO 2026-12-06). (old, new) pairs; titles in T.
SENDA=['navy-cable-crew-daddy-and-me-sweaters','burgundy-trim-crew-daddy-and-me-sweaters','red-cable-crew-daddy-and-me-sweaters','charcoal-layered-daddy-and-me-sweaters','red-striped-cuff-daddy-and-me-sweaters']
RD='red-diamond-knit-daddy-and-me-sweaters'; RG='navy-raglan-daddy-and-me-sweatshirts'
CG='matching-family-striped-cardigans-navy-and-red-heart-embroidery-knit-sweaters-for-mom-dad-and-kids'
KNIT_ES=[('Seguir la etiqueta de cuidado cosida en cada prenda.','Sigue las instrucciones de la etiqueta cosida en cada prenda.'),
 ('Rango de tallas:','Tallas disponibles:'),
 ('La altura y el peso son una guía general de ajuste, y las edades infantiles son las habituales para esas alturas.','La estatura y el peso son una guía general de ajuste, y las edades de los niños son orientativas para esas estaturas.'),
 ('compáralas con un suéter que hoy te quede bien.','compáralas con un suéter que ya tengas y te quede bien.')]
KNIT_DE=[('Dem im jeweiligen Kleidungsstück eingenähten Pflegeetikett folgen.','Bitte die Hinweise auf dem eingenähten Pflegeetikett beachten.'),
 ('Wählen Sie für jeden von Ihnen die Größe einzeln aus und stellen Sie Ihren Partnerlook zusammen.','Wählen Sie die Größe für jede Person einzeln aus und stellen Sie so Ihren Partnerlook zusammen.'),
 ('die Altersangaben für Kinder sind für diese Körpergrößen typisch.','die Altersangaben für Kinder sind Richtwerte für diese Körpergrößen.'),
 ('mit einem Pullover, der Ihnen heute gut passt.','mit einem Pullover, der Ihnen schon gut passt.')]
KNIT_FR=[("Suivre l'étiquette d'entretien cousue dans chaque vêtement.","Suivez les consignes de l'étiquette cousue dans chaque vêtement."),
 ('et les âges enfant sont ceux habituels pour ces statures.','et les âges enfant sont donnés à titre indicatif pour ces statures.'),
 ("comparez-les avec un pull qui vous va bien aujourd'hui.","comparez-les avec un pull que vous avez déjà et qui vous va bien."),
 ('Papa et enfant peuvent porter','Papa et son enfant peuvent porter')]
B={h:{'es':list(KNIT_ES),'de':list(KNIT_DE),'fr':list(KNIT_FR)} for h in SENDA}
B['navy-cable-crew-daddy-and-me-sweaters']['es'].append(('Un suéter de punto azul marino con trenzas y cuello redondo, con cuello, puños y bajo acanalados.','Un suéter de punto azul marino con trenzas, cuello redondo y remates acanalados en el cuello, los puños y el bajo.'))
B['charcoal-layered-daddy-and-me-sweaters']['es'].append(('Un suéter gris carbón de punto','Un suéter de punto gris marengo'))
B['red-cable-crew-daddy-and-me-sweaters']['es'].append(('Clásica textura de ochos con ribete crema.','La clásica textura de ochos, con ribete crema.'))
B['red-cable-crew-daddy-and-me-sweaters']['de'].append(('Klassische Zopfstruktur mit cremefarbenen Streifen.','Klassische Zopfstruktur mit cremefarbenen Abschlüssen.'))
B['red-cable-crew-daddy-and-me-sweaters']['fr'].append(('Classique texture torsadée avec liseré crème.','Une texture torsadée classique, avec un liseré crème.'))
B['red-striped-cuff-daddy-and-me-sweaters']['es'].append(('Clásico ribete crema en los puños y el bajo.','Finas rayas crema en los puños y el bajo, un toque clásico.'))
B['red-striped-cuff-daddy-and-me-sweaters']['fr'].append(('Classique liseré crème aux poignets et au bas.','De fines rayures crème aux poignets et au bas, une touche classique.'))
B[RD]={'es':[('Jersey rojo de punto','Suéter rojo de punto'),('Jersey de punto de m','Suéter de punto de m'),('Guía de tallas - Jersey','Guía de tallas - Suéter'),('El jersey no lleva','El suéter no lleva'),
  ('Sigue las instrucciones de la etiqueta de cuidado cosida','Sigue las instrucciones de la etiqueta cosida'),('Rango de tallas:','Tallas disponibles:'),
  ('Elige una talla para cada uno por separado para crear vuestro look a juego.','Elige una talla para cada uno por separado para crear vuestro look a juego.'),
  ('La altura y el peso son una guía general, y las edades infantiles son las habituales para esas alturas.','La estatura y el peso son una guía general, y las edades de los niños son orientativas para esas estaturas.'),
  ('compáralas con un suéter que te quede bien hoy.','compáralas con un suéter que ya tengas y te quede bien.'),
  ('para tu hijo y disfrutad de un look a juego acogedor.','para tu hijo, y disfrutad juntos de un look a juego muy acogedor.')],
 'de':[('die Altersangaben für Kinder sind für diese Körpergrößen üblich.','die Altersangaben für Kinder sind Richtwerte für diese Körpergrößen.'),('mit einem Pullover, der Ihnen heute gut passt.','mit einem Pullover, der Ihnen schon gut passt.'),('Stoff:','Material:')],
 'fr':[('Tissu :','Matière :'),('Détails de design :','Détails du modèle :'),('Gamme de tailles :','Tailles disponibles :'),("Suivez l'étiquette d'entretien cousue dans chaque vêtement.","Suivez les consignes de l'étiquette cousue dans chaque vêtement."),
  ('aux poignets et à la base.','aux poignets et au bas.'),
  ('et les âges indiqués pour les enfants sont ceux qui correspondent habituellement à ces statures.','et les âges indiqués pour les enfants sont donnés à titre indicatif pour ces statures.'),
  ("comparez-les à celles d'un pull qui vous va bien actuellement.","comparez-les à celles d'un pull que vous avez déjà et qui vous va bien.")]}
B[RG]={'es':[('compárala con una sudadera que te quede bien hoy.','compárala con una sudadera que ya tengas y te quede bien.')],
 'de':[('Der cremefarbene Rumpf','Der cremefarbene Korpus'),('cremefarbener Rumpf','cremefarbener Korpus'),
  ('vergleiche sie also mit einem Sweatshirt, das aktuell gut passt.','vergleichen Sie sie also mit einem Sweatshirt, das bereits gut passt.'),
  ('Beachte die Hinweise','Beachten Sie die Hinweise'),
  ('Wähle eine Größe für Papa und eine für dein Kind und kombiniere sie','Wählen Sie eine Größe für Papa und eine für Ihr Kind und kombinieren Sie sie')],
 'fr':[("comparez-la donc avec un sweat qui vous va bien aujourd'hui.","comparez-la donc avec un sweat que vous avez déjà et qui vous va bien.")]}
B[CG]={'es':[('Tanto si sales a pasar un día en familia como si captas momentos en una sesión de fotos,','Tanto para un día en familia como para una sesión de fotos,'),('facilitan ir con estilo todos juntos.','para que toda la familia vaya conjuntada con estilo.')],
 'de':[('Ob für einen Familientag oder zum Festhalten von Momenten beim Fotoshooting –','Ob Familientag oder Fotoshooting –'),('so wird ein gemeinsamer stilvoller Auftritt ganz leicht.','so ist die ganze Familie im Handumdrehen stilvoll aufeinander abgestimmt.')],
 'fr':[("Que vous sortiez pour une journée en famille ou que vous immortalisiez des moments lors d'une séance photo,","Que ce soit pour une journée en famille ou une séance photo,"),("ils permettent d'être élégants ensemble en toute simplicité.","pour que toute la famille soit élégante sans effort.")]}
S1='matching-dad-son-navy-tropical-cotton-shirts'; S2='matching-dad-son-cotton-hawaiian-shirts-palm-print-men-kids'; S3='men-s-boys-matching-hawaiian-shirt-tropical-leaf-rose-print-cotton-short-sleeve'
S4='matching-father-son-hawaiian-shirts-100-cotton-tropical-print'; S5='matching-men-s-boys-cotton-floral-button-down-shirts-green-daisy-print'
S6='men-s-kids-matching-tropical-floral-cotton-shirt-short-sleeve-button-up-white-holiday-resort-print-dad-son'; S7='matching-dad-son-tropical-cotton-button-up-shirts-set-navy-leaf-print-short-sleeve'
S8='navy-floral-cotton-short-sleeve-button-down-shirt-for-men-boys'; S9='matching-men-s-and-boys-100-cotton-floral-short-sleeve-button-up-shirt-navy-multi'
B[S1]={'es':[('niño—elige una o añade las dos para un conjunto a juego de papá e hijo.','niño: elige una o añade las dos al carrito para que papá e hijo vayan a juego.'),('Manga corta + cuello clásico + botones delante','Manga corta, cuello clásico y botones delante')],
 'de':[('Mit diesem Tropen-Look im Partnerlook sind Sie','Im tropischen Partnerlook sind Sie'),('Kindergrößen—wählen Sie eine Größe oder legen Sie beide in den Warenkorb, für ein Papa-Sohn-Outfit im Partnerlook.','Kindergrößen: Wählen Sie eine Größe oder legen Sie beide in den Warenkorb – für Papa und Sohn im Partnerlook.'),('Kurze Ärmel + klassischer Kragen + Knopfleiste','Kurze Ärmel, klassischer Kragen und Knopfleiste'),('Blüten-/Blattmuster','Blüten- und Blattmuster')],
 'fr':[('enfant—choisissez-en une ou ajoutez les deux pour une tenue assortie papa et fils.','enfant : choisissez-en une ou ajoutez les deux au panier pour un duo papa-fils assorti.'),('Manches courtes + col classique + boutonnage devant','Manches courtes, col classique et boutonnage devant')]}
B[S2]={'de':[('Mit passenden Hawaiihemden für Papa und Sohn aus weicher Baumwolle sind Sie bei Familienfotos, im Urlaub und bei Sommeranlässen im abgestimmten Strandlook gekleidet.','Mit passenden Hawaiihemden aus weicher Baumwolle tragen Papa und Sohn bei Familienfotos, im Urlaub und bei Sommerfesten denselben Strandlook.')]}
B[S3]={'es':[('en las salidas con calor','en las salidas de verano'),('Ajuste/uso: disponibles tallas de hombre y de niño; añade ambas tallas para formar un conjunto a juego','Tallas: de hombre y de niño; añade las dos al carrito para ir a juego'),('sigue las instrucciones de la etiqueta de cuidado.','sigue las instrucciones de la etiqueta.')],
 'de':[('Passform/Verwendung: Herren- und Kindergrößen erhältlich – fügen Sie beide Größen für ein abgestimmtes Set hinzu','Größen: Herren- und Kindergrößen – legen Sie beide in den Warenkorb für den Partnerlook'),('nutzen Sie vor der Bestellung die angegebene Größentabelle und die Kleidungsmaße','prüfen Sie vor der Bestellung die Größentabelle und die Kleidungsmaße'),('Den Hinweisen auf dem Pflegeetikett folgen.','Bitte die Hinweise auf dem Pflegeetikett beachten.')],
 'fr':[('Coupe/usage : tailles homme et enfant disponibles – ajoutez les deux tailles pour un ensemble assorti','Tailles : homme et enfant – ajoutez les deux au panier pour un duo assorti'),('utilisez le guide des tailles et les mesures du vêtement fournis','consultez le guide des tailles et les mesures du vêtement')]}
B[S4]={'es':[('flores + hojas de palmera','flores y hojas de palmera')],'de':[('Tropisches Blumen- + Palmblattmuster auf Weiß','Tropisches Muster aus Blüten und Palmblättern auf Weiß')],'fr':[('Imprimé tropical fleurs + feuilles de palmier','Imprimé tropical de fleurs et de feuilles de palmier')]}
B[S5]={'es':[('(elige la opción de talla correcta)','(elige la talla de cada uno)')],
 'de':[('Ein Klassiker für warmes Wetter aus Baumwolle, mit einem fröhlichen grünen Blumenmuster mit Gänseblümchen.','Ein Baumwoll-Klassiker für warme Tage, mit fröhlichem grünem Gänseblümchenmuster.'),('passt gut zu Urlaub, Tagen am Meer, Sommeranlässen und dem Alltag.','passt zu Urlaub, Tagen am Meer, Sommerfesten und zum Alltag.'),('(wählen Sie die richtige Größenoption)','(Größe für jede Person wählen)'),('Blumen-/Gänseblümchenmuster','Gänseblümchenmuster')],
 'fr':[('Un incontournable pour le beau temps en coton,','Un incontournable en coton pour les beaux jours,'),('(choisissez la bonne option de taille)','(choisissez la taille de chacun)')]}
B[S6]={'es':[('disponibles opciones de talla de hombre y de niño (selecciona las tallas por separado)','de hombre y de niño (elige cada talla por separado)')],
 'fr':[('Réalisée dans un confortable tissu de coton,','Réalisée dans un coton confortable,'),('options de taille homme et enfant disponibles (sélectionnez les tailles séparément)','homme et enfant (choisissez chaque taille séparément)')]}
B[S7]={'es':[('con camisas de manga corta con botones para hombre y niño hechas de algodón.','con estas camisas de algodón de manga corta y botones para hombre y niño.'),('disponibles en tallas de hombre y niño (elige entre las opciones)','de hombre y de niño')],
 'de':[('Schaffen Sie einen abgestimmten Sommerlook mit passenden Herren- und Jungen-Kurzarmhemden mit Knopfleiste aus Baumwolle.','Kurzarmhemden aus Baumwolle mit Knopfleiste für Herren und Jungen – für einen abgestimmten Sommerlook.'),('erhältlich in Herren- und Kindergrößen (aus den Optionen wählen)','Herren- und Kindergrößen')],
 'fr':[('pour homme et garçon en coton.','en coton pour homme et garçon.'),('disponibles en tailles homme et enfant (choisissez parmi les options)','homme et enfant')]}
B[S8]={'es':[('Ocasiones: informal,','Ocasiones: día a día,')],'de':[('Kreieren Sie','Gestalten Sie'),('Anlässe: lässig,','Anlässe: Freizeit,')],'fr':[('Occasions : décontracté,','Occasions : quotidien,')]}
B[S9]={'es':[('con esta camisa abotonada de manga corta a juego para hombre y niño.','con esta camisa de manga corta con botones para hombre y niño.'),('floral/de mandalas','floral de mandalas')],
 'de':[('Stellen Sie mühelos einen abgestimmten Look zusammen mit diesem passenden kurzärmeligen Knopfhemd für Herren und Jungen.','Mit diesem kurzärmeligen Knopfhemd für Herren und Jungen ist der Partnerlook im Handumdrehen fertig.'),('Blumen-/Mandala-Muster','Blumen- und Mandalamuster')],
 'fr':[('avec cette chemise boutonnée à manches courtes assortie pour homme et garçon.','avec cette chemise boutonnée à manches courtes pour homme et garçon.'),('floral/mandala','floral façon mandala')]}
T={'navy-cable-crew-daddy-and-me-sweaters':{'de':'Marineblaue Zopfpullover mit Rundhals für Papa und Kind im Partnerlook'},
 'burgundy-trim-crew-daddy-and-me-sweaters':{'de':'Bordeauxrote Pullover mit Kontrastblende für Vater und Kind im Partnerlook'},
 'red-cable-crew-daddy-and-me-sweaters':{'de':'Rote Zopfpullover mit Rundhals für Vater und Kind im Partnerlook'},
 'red-striped-cuff-daddy-and-me-sweaters':{'de':'Rote Pullover mit gestreiften Bündchen für Vater und Kind im Partnerlook'},
 'charcoal-layered-daddy-and-me-sweaters':{'de':'Anthrazitfarbene Partnerlook-Strickpullover im Lagenlook für Papa und Kind'},
 S1:{'fr':'Chemises assorties papa et fils en coton, motif tropical marine'},
 S5:{'es':'Camisas de algodón a juego para hombre y niño con margaritas verdes','de':'Partnerlook-Baumwollhemden für Herren und Jungen mit grünem Gänseblümchenmuster'},
 S8:{'es':'Camisa de algodón azul marino con flores y manga corta, para hombre y niño'}}
# raw-HTML versions for phrases split by <strong> tags (replace the plain versions above)
import re as _re
def _st(s): return s
B[S1]['es'][0]=('</strong>—elige una o añade las dos para un conjunto a juego de papá e hijo.','</strong>: elige una o añade las dos al carrito para que papá e hijo vayan a juego.')
B[S1]['de'][1]=('</strong>—wählen Sie eine Größe oder legen Sie beide in den Warenkorb, für ein Papa-Sohn-Outfit im Partnerlook.','</strong>: Wählen Sie eine Größe oder legen Sie beide in den Warenkorb – für Papa und Sohn im Partnerlook.')
B[S1]['fr'][0]=('</strong>—choisissez-en une ou ajoutez les deux pour une tenue assortie papa et fils.','</strong> : choisissez-en une ou ajoutez les deux au panier pour un duo papa-fils assorti.')
B[S5]['de'][0]=('Ein Klassiker für warmes Wetter aus <strong data-start="1780" data-end="1790">Baumwolle</strong>, mit einem fröhlichen grünen Blumenmuster mit Gänseblümchen.','Ein <strong data-start="1780" data-end="1790">Baumwoll</strong>-Klassiker für warme Tage, mit fröhlichem grünem Gänseblümchenmuster.')
B[S5]['fr'][0]=('Un incontournable pour le beau temps en <strong data-start="1780" data-end="1790">coton</strong>,','Un incontournable en <strong data-start="1780" data-end="1790">coton</strong> pour les beaux jours,')
B[S7]={'es':[('con camisas de manga corta con botones para <strong data-end="2165" data-start="2156">hombre</strong> y <strong data-end="2179" data-start="2170">niño</strong> hechas de <strong data-end="2230" data-start="2220">algodón</strong>.','con estas camisas de <strong data-end="2230" data-start="2220">algodón</strong> de manga corta y botones para <strong data-end="2165" data-start="2156">hombre</strong> y <strong data-end="2179" data-start="2170">niño</strong>.'),(' (elige entre las opciones)</li>','</li>')],
 'de':[('Schaffen Sie einen abgestimmten Sommerlook mit passenden ','Für einen abgestimmten Sommerlook: passende '),(' (aus den Optionen wählen)</li>','</li>')],
 'fr':[('pour <strong data-end="2165" data-start="2156">homme</strong> et <strong data-end="2179" data-start="2170">garçon</strong> en <strong data-end="2230" data-start="2220">coton</strong>.','en <strong data-end="2230" data-start="2220">coton</strong> pour <strong data-end="2165" data-start="2156">homme</strong> et <strong data-end="2179" data-start="2170">garçon</strong>.'),(' (choisissez parmi les options)</li>','</li>')]}
B[S8]={'es':[('Ocasiones:</strong> informal,','Ocasiones:</strong> día a día,')],'de':[('Kreieren Sie','Gestalten Sie'),('lässig, Urlaub','Freizeit, Urlaub')],'fr':[('</strong> décontracté, vacances','</strong> quotidien, vacances')]}
B[S9]['es'][0]=('esta camisa abotonada de manga corta a juego para hombre y niño</strong>','esta camisa de manga corta con botones para hombre y niño</strong>')
B[S9]['de'][0]=('Stellen Sie mühelos einen abgestimmten Look zusammen mit <strong data-start="1310" data-end="1368">diesem passenden kurzärmeligen Knopfhemd für Herren und Jungen</strong>.','Mit <strong data-start="1310" data-end="1368">diesem kurzärmeligen Knopfhemd für Herren und Jungen</strong> ist der Partnerlook im Handumdrehen fertig.')
B[S9]['fr'][0]=('cette chemise boutonnée à manches courtes assortie pour homme et garçon</strong>','cette chemise boutonnée à manches courtes pour homme et garçon</strong>')
