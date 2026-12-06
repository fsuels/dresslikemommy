# Hand-written translations for 9 dad-and-son shirt meta descriptions + 4 meta titles.
L=['ar','cs','da','de','el','es','fi','fr','he','hi','it','ja','ko','nl','no','pl','pt-BR','ro','ru','sv']
SIZES={'ar':'الأب M-3XL، والأولاد 1-10 سنوات.','cs':'Táta M–3XL, chlapci 1–10 let.','da':'Far M-3XL, drenge 1-10 år.',
'de':'Papa M–3XL, Jungen 1–10 Jahre.','el':'Μπαμπάς M-3XL, αγόρια 1-10 ετών.','es':'Papá M-3XL, niños de 1 a 10 años.',
'fi':'Isä M–3XL, pojat 1–10 vuotta.','fr':'Papa M-3XL, garçons 1-10 ans.','he':'אבא M-3XL, בנים 1-10 שנים.',
'hi':'पापा M-3XL, लड़के 1-10 साल।','it':'Papà M-3XL, bambini 1-10 anni.','ja':'パパM～3XL、男の子1～10歳。',
'ko':'아빠 M-3XL, 남아 1-10세.','nl':'Papa M-3XL, jongens 1-10 jaar.','no':'Pappa M–3XL, gutter 1–10 år.',
'pl':'Tata M–3XL, chłopcy 1–10 lat.','pt-BR':'Pai M-3XL, meninos de 1 a 10 anos.','ro':'Tata M-3XL, băieți 1-10 ani.',
'ru':'Папа M–3XL, мальчики 1–10 лет.','sv':'Pappa M–3XL, pojkar 1–10 år.'}
# cotton body: "matching shirts for dad and son in cotton, short sleeves, collar and button front."
BODY={'ar':'قمصان قطنية متطابقة للأب والابن، بأكمام قصيرة وياقة وأزرار أمامية.',
'cs':'ladící bavlněné košile pro tátu a syna, krátký rukáv, límeček a zapínání na knoflíky.',
'da':'matchende bomuldsskjorter til far og søn, korte ærmer, krave og knaplukning.',
'de':'passende Baumwollhemden für Papa und Sohn, kurzarm mit Kragen und Knopfleiste.',
'el':'ασορτί βαμβακερά πουκάμισα για μπαμπά και γιο, κοντομάνικα με γιακά και κουμπιά.',
'es':'camisas de algodón a juego para papá e hijo, manga corta, cuello y botones.',
'fi':'yhteensopivat puuvillapaidat isälle ja pojalle, lyhyet hihat, kaulus ja nappilista.',
'fr':'chemises assorties en coton pour papa et fils, manches courtes, col et boutonnage.',
'he':'חולצות כותנה תואמות לאבא ולבן, שרוול קצר, צווארון וכפתורים.',
'hi':'पापा और बेटे के लिए मैचिंग कॉटन शर्ट, छोटी आस्तीन, कॉलर और बटन।',
'it':'camicie coordinate in cotone per papà e figlio, maniche corte, colletto e bottoni.',
'ja':'パパと息子のお揃いコットンシャツ。半袖、襟付き、前ボタン。',
'ko':'아빠와 아들 커플 면 셔츠, 반소매, 칼라, 앞 단추.',
'nl':'bijpassende katoenen overhemden voor papa en zoon, korte mouwen, kraag en knoopsluiting.',
'no':'matchende bomullsskjorter til pappa og sønn, korte ermer, krage og knapper.',
'pl':'pasujące bawełniane koszule dla taty i syna, krótki rękaw, kołnierzyk i guziki.',
'pt-BR':'camisas de algodão combinando para pai e filho, manga curta, gola e botões.',
'ro':'cămăși asortate din bumbac pentru tată și fiu, mânecă scurtă, guler și nasturi.',
'ru':'парные хлопковые рубашки для папы и сына, короткий рукав, воротник и пуговицы.',
'sv':'matchande bomullsskjortor för pappa och son, kort ärm, krage och knappar.'}
BODY_NOCOTTON={'ar':'قمصان بأزرار متطابقة للأب والابن، بأكمام قصيرة.','cs':'ladící košile na knoflíky pro tátu a syna, krátký rukáv.',
'da':'matchende skjorter med knapper til far og søn, korte ærmer.','de':'passende Knopfhemden für Papa und Sohn, kurzarm.',
'el':'ασορτί πουκάμισα με κουμπιά για μπαμπά και γιο, κοντομάνικα.','es':'camisas con botones a juego para papá e hijo, manga corta.',
'fi':'yhteensopivat nappipaidat isälle ja pojalle, lyhyet hihat.','fr':'chemises boutonnées assorties pour papa et fils, manches courtes.',
'he':'חולצות מכופתרות תואמות לאבא ולבן, שרוול קצר.','hi':'पापा और बेटे के लिए मैचिंग बटन वाली शर्ट, छोटी आस्तीन।',
'it':'camicie abbottonate coordinate per papà e figlio, maniche corte.','ja':'パパと息子のお揃いボタンシャツ。半袖。',
'ko':'아빠와 아들 커플 버튼업 셔츠, 반소매.','nl':'bijpassende overhemden met knopen voor papa en zoon, korte mouwen.',
'no':'matchende skjorter med knapper til pappa og sønn, korte ermer.','pl':'pasujące koszule z guzikami dla taty i syna, krótki rękaw.',
'pt-BR':'camisas de botão combinando para pai e filho, manga curta.','ro':'cămăși cu nasturi asortate pentru tată și fiu, mânecă scurtă.',
'ru':'парные рубашки на пуговицах для папы и сына, короткий рукав.','sv':'matchande knappskjortor för pappa och son, kort ärm.'}
PAT={
'navytrop':{'ar':'نقشة زهور استوائية كحلية','cs':'Tmavě modrý tropický květinový vzor','da':'Marineblåt tropisk blomsterprint','de':'Navy Tropen-Blumenprint','el':'Navy τροπικό φλοράλ','es':'Estampado floral tropical azul marino','fi':'Laivastonsininen trooppinen kukkakuosi','fr':'Imprimé floral tropical bleu marine','he':'הדפס פרחים טרופי בכחול כהה','hi':'नेवी ट्रॉपिकल फ्लोरल प्रिंट','it':'Stampa floreale tropicale blu navy','ja':'ネイビーのトロピカル花柄','ko':'네이비 트로피컬 꽃무늬','nl':'Marineblauwe tropische bloemenprint','no':'Marineblått tropisk blomstermønster','pl':'Granatowy tropikalny wzór w kwiaty','pt-BR':'Estampa floral tropical azul-marinho','ro':'Imprimeu floral tropical bleumarin','ru':'Тёмно-синий тропический цветочный принт','sv':'Marinblått tropiskt blommönster'},
'daisy':{'ar':'طبعة أزهار الأقحوان الخضراء','cs':'Zelený vzor sedmikrásek','da':'Grønt marguerit-print','de':'Grüner Gänseblümchen-Print','el':'Πράσινο σχέδιο με μαργαρίτες','es':'Estampado verde de margaritas','fi':'Vihreä päivänkakkarakuosi','fr':'Imprimé marguerites vert','he':'הדפס חיננית ירוק','hi':'हरा डेज़ी प्रिंट','it':'Stampa margherite verde','ja':'グリーンのデイジー柄','ko':'그린 데이지 프린트','nl':'Groene madeliefjesprint','no':'Grønt prestekrage-mønster','pl':'Zielony wzór w stokrotki','pt-BR':'Estampa verde de margaridas','ro':'Imprimeu verde cu margarete','ru':'Зелёный принт с ромашками','sv':'Grönt prästkragsmönster'},
'hawaii':{'ar':'قمصان هاواي: طبعة الكركديه والنخيل على أبيض','cs':'Havajský vzor: ibišky a palmy na bílé','da':'Hawaii-print: hibiscus og palmer på hvid','de':'Hawaii-Print: Hibiskus und Palmen auf Weiß','el':'Χαβανέζικο σχέδιο: ιβίσκος και φοίνικες σε λευκό','es':'Estilo hawaiano: hibiscos y palmeras sobre blanco','fi':'Havaijilainen kuosi: hibiskus ja palmut valkoisella','fr':'Imprimé hawaïen : hibiscus et palmiers sur fond blanc','he':'הדפס הוואי: היביסקוס ודקלים על לבן','hi':'हवाईयन प्रिंट: सफ़ेद पर हिबिस्कस और पाम','it':'Stampa hawaiana: ibisco e palme su bianco','ja':'ハワイアン柄：白地にハイビスカスとヤシ','ko':'하와이안 프린트: 흰 바탕에 히비스커스와 야자수','nl':'Hawaïprint: hibiscus en palmen op wit','no':'Hawaii-mønster: hibiskus og palmer på hvitt','pl':'Hawajski wzór: hibiskus i palmy na białym tle','pt-BR':'Estampa havaiana: hibiscos e palmeiras no branco','ro':'Imprimeu hawaiian: hibiscus și palmieri pe alb','ru':'Гавайский принт: гибискус и пальмы на белом','sv':'Hawaiimönster: hibiskus och palmer på vitt'},
'bwpalm':{'ar':'طبعة نخيل بالأسود والأبيض','cs':'Černobílý vzor palem','da':'Sort-hvidt palmeprint','de':'Schwarz-weißer Palmen-Print','el':'Ασπρόμαυρο σχέδιο με φοίνικες','es':'Estampado de palmeras blanco y negro','fi':'Mustavalkoinen palmukuosi','fr':'Imprimé palmiers noir et blanc','he':'הדפס דקלים בשחור-לבן','hi':'ब्लैक एंड व्हाइट पाम प्रिंट','it':'Stampa palme bianca e nera','ja':'ブラック＆ホワイトのヤシ柄','ko':'블랙 앤 화이트 야자수 프린트','nl':'Zwart-witte palmprint','no':'Svart-hvitt palmemønster','pl':'Czarno-biały wzór w palmy','pt-BR':'Estampa de palmeiras preto e branco','ro':'Imprimeu cu palmieri alb-negru','ru':'Чёрно-белый принт с пальмами','sv':'Svartvitt palmmönster'},
'navyflor':{'ar':'نقشة زهور كحلية','cs':'Tmavě modrý květinový vzor','da':'Marineblåt blomsterprint','de':'Navy Blumenprint','el':'Navy φλοράλ','es':'Estampado floral azul marino','fi':'Laivastonsininen kukkakuosi','fr':'Imprimé floral bleu marine','he':'הדפס פרחים בכחול כהה','hi':'नेवी फ्लोरल प्रिंट','it':'Stampa floreale blu navy','ja':'ネイビーの花柄','ko':'네이비 꽃무늬','nl':'Marineblauwe bloemenprint','no':'Marineblått blomstermønster','pl':'Granatowy wzór w kwiaty','pt-BR':'Estampa floral azul-marinho','ro':'Imprimeu floral bleumarin','ru':'Тёмно-синий цветочный принт','sv':'Marinblått blommönster'},
'tropflor':{'ar':'طبعة زهور استوائية','cs':'Tropický květinový vzor','da':'Tropisk blomsterprint','de':'Tropischer Blumenprint','el':'Τροπικό φλοράλ σχέδιο','es':'Estampado floral tropical','fi':'Trooppinen kukkakuosi','fr':'Imprimé floral tropical','he':'הדפס פרחים טרופי','hi':'ट्रॉपिकल फ्लोरल प्रिंट','it':'Stampa floreale tropicale','ja':'トロピカル花柄','ko':'트로피컬 꽃무늬','nl':'Tropische bloemenprint','no':'Tropisk blomstermønster','pl':'Tropikalny wzór w kwiaty','pt-BR':'Estampa floral tropical','ro':'Imprimeu floral tropical','ru':'Тропический цветочный принт','sv':'Tropiskt blommönster'},
'pinkpalm':{'ar':'طبعة نخيل وردية','cs':'Růžový vzor palem','da':'Lyserødt palmeprint','de':'Rosa Palmen-Print','el':'Ροζ σχέδιο με φοίνικες','es':'Estampado rosa de palmeras','fi':'Vaaleanpunainen palmukuosi','fr':'Imprimé palmiers rose','he':'הדפס דקלים ורוד','hi':'पिंक पाम प्रिंट','it':'Stampa palme rosa','ja':'ピンクのヤシ柄','ko':'핑크 야자수 프린트','nl':'Roze palmprint','no':'Rosa palmemønster','pl':'Różowy wzór w palmy','pt-BR':'Estampa rosa de palmeiras','ro':'Imprimeu roz cu palmieri','ru':'Розовый принт с пальмами','sv':'Rosa palmmönster'},
'blackrose':{'ar':'طبعة ورود على أسود','cs':'Vzor růží na černé','da':'Roser på sort','de':'Rosen auf Schwarz','el':'Τριαντάφυλλα σε μαύρο','es':'Estampado de rosas sobre negro','fi':'Ruusukuosi mustalla','fr':'Imprimé roses sur fond noir','he':'הדפס ורדים על שחור','hi':'काले पर गुलाब प्रिंट','it':'Stampa rose su nero','ja':'黒地にバラ柄','ko':'블랙 로즈 프린트','nl':'Rozenprint op zwart','no':'Roser på svart','pl':'Wzór w róże na czarnym tle','pt-BR':'Estampa de rosas no preto','ro':'Imprimeu cu trandafiri pe negru','ru':'Принт с розами на чёрном','sv':'Rosor på svart'},
}
EXTRA={
'pocket':{'ar':'مع جيب على الصدر.','cs':'S náprsní kapsou.','da':'Med brystlomme.','de':'Mit Brusttasche.','el':'Με τσέπη στο στήθος.','es':'Con bolsillo en el pecho.','fi':'Rintataskulla.','fr':'Avec poche poitrine.','he':'עם כיס בחזה.','hi':'छाती पर जेब के साथ।','it':'Con taschino sul petto.','ja':'胸ポケット付き。','ko':'가슴 포켓 포함.','nl':'Met borstzak.','no':'Med brystlomme.','pl':'Z kieszonką na piersi.','pt-BR':'Com bolso no peito.','ro':'Cu buzunar la piept.','ru':'С нагрудным карманом.','sv':'Med bröstficka.'},
'photos':{'ar':'لصور العائلة والعطلات.','cs':'Na rodinné fotky a prázdniny.','da':'Til familiebilleder og ferier.','de':'Für Familienfotos und Urlaub.','el':'Για οικογενειακές φωτογραφίες και διακοπές.','es':'Para fotos familiares y vacaciones.','fi':'Perhekuviin ja lomille.','fr':'Pour les photos de famille et les vacances.','he':'לצילומי משפחה ולחופשות.','hi':'फैमिली फ़ोटो और छुट्टियों के लिए।','it':'Per foto di famiglia e vacanze.','ja':'家族写真や休日に。','ko':'가족사진과 휴가에 딱.','nl':'Voor familiefoto\'s en vakanties.','no':'Til familiebilder og ferier.','pl':'Na rodzinne zdjęcia i wakacje.','pt-BR':'Para fotos de família e feriados.','ro':'Pentru fotografii de familie și vacanțe.','ru':'Для семейных фото и праздников.','sv':'För familjefoton och semestrar.'},
'vacation':{'ar':'للعطلات والصور.','cs':'Na dovolenou a fotky.','da':'Til ferier og billeder.','de':'Für Urlaub und Fotos.','el':'Για διακοπές και φωτογραφίες.','es':'Para vacaciones y fotos.','fi':'Lomille ja kuviin.','fr':'Pour les vacances et les photos.','he':'לחופשות ולצילומים.','hi':'छुट्टियों और फ़ोटो के लिए।','it':'Per vacanze e foto.','ja':'旅行や写真撮影に。','ko':'휴가와 사진 촬영에 딱.','nl':'Voor vakanties en foto\'s.','no':'Til ferier og bilder.','pl':'Na wakacje i zdjęcia.','pt-BR':'Para viagens e fotos.','ro':'Pentru vacanțe și fotografii.','ru':'Для отпуска и фото.','sv':'För semester och foton.'},
'summer':{'ar':'للنزهات الصيفية.','cs':'Na letní výlety.','da':'Til sommerudflugter.','de':'Für Sommerausflüge.','el':'Για καλοκαιρινές βόλτες.','es':'Para salidas de verano.','fi':'Kesäretkille.','fr':'Pour les sorties d\'été.','he':'לבילויי קיץ.','hi':'गर्मियों की सैर के लिए।','it':'Per le uscite estive.','ja':'夏のお出かけに。','ko':'여름 나들이에 딱.','nl':'Voor zomeruitjes.','no':'Til sommerturer.','pl':'Na letnie wyjścia.','pt-BR':'Para passeios de verão.','ro':'Pentru ieșirile de vară.','ru':'Для летних прогулок.','sv':'För sommarutflykter.'},
'beach':{'ar':'لأيام الشاطئ وصور العائلة.','cs':'Na pláž a rodinné fotky.','da':'Til stranddage og familiebilleder.','de':'Für Strandtage und Familienfotos.','el':'Για μέρες στην παραλία και οικογενειακές φωτογραφίες.','es':'Para días de playa y fotos familiares.','fi':'Rantapäiviin ja perhekuviin.','fr':'Pour la plage et les photos de famille.','he':'לימי חוף ולצילומי משפחה.','hi':'बीच के दिनों और फैमिली फ़ोटो के लिए।','it':'Per giornate al mare e foto di famiglia.','ja':'ビーチや家族写真に。','ko':'해변 나들이와 가족사진에 딱.','nl':'Voor stranddagen en familiefoto\'s.','no':'Til stranddager og familiebilder.','pl':'Na plażę i rodzinne zdjęcia.','pt-BR':'Para dias de praia e fotos de família.','ro':'Pentru zile la plajă și fotografii de familie.','ru':'Для пляжа и семейных фото.','sv':'För stranddagar och familjefoton.'},
'perperson':{'ar':'تُختار المقاسات لكل شخص.','cs':'Velikost se volí pro každého zvlášť.','da':'Størrelsen vælges pr. person.','de':'Jede Größe pro Person wählbar.','el':'Το μέγεθος επιλέγεται ανά άτομο.','es':'Cada talla se elige por persona.','fi':'Koko valitaan henkilöittäin.','fr':'Chaque taille se choisit par personne.','he':'כל מידה נבחרת לכל אדם.','hi':'हर व्यक्ति के लिए अलग साइज़ चुनें।','it':'Ogni taglia si sceglie per persona.','ja':'サイズは一人ずつ選べます。','ko':'사이즈는 1인 기준으로 선택.','nl':'Elke maat kies je per persoon.','no':'Størrelsen velges per person.','pl':'Rozmiar wybierasz dla każdej osoby.','pt-BR':'Cada tamanho é escolhido por pessoa.','ro':'Fiecare mărime se alege per persoană.','ru':'Размер выбирается для каждого отдельно.','sv':'Storleken väljs per person.'},
}
PROD={
'matching-dad-son-navy-tropical-cotton-shirts':('navytrop',BODY,None),
'matching-men-s-boys-cotton-floral-button-down-shirts-green-daisy-print':('daisy',BODY,None),
'matching-father-son-hawaiian-shirts-100-cotton-tropical-print':('hawaii',BODY,None),
'father-son-matching-cotton-tropical-shirts-black-white-palm-print':('bwpalm',BODY,'pocket'),
'navy-floral-cotton-short-sleeve-button-down-shirt-for-men-boys':('navyflor',BODY,'photos'),
'men-s-boys-matching-tropical-floral-cotton-short-sleeve-button-down-shirt':('tropflor',BODY,'vacation'),
'matching-dad-son-tropical-cotton-shirt-short-sleeve':('tropflor',BODY,'summer'),
'matching-dad-son-palm-print-cotton-button-up-shirt-pink-black':('pinkpalm',BODY,'beach'),
'daddy-and-me-matching-floral-shirts-black-rose-print-short-sleeve-button-up-set':('blackrose',BODY_NOCOTTON,'perperson'),
}
def desc(handle,l):
    k,body,ex=PROD[handle]
    s=f"{PAT[k][l]}: {body[l]}"
    if ex: s+=' '+EXTRA[ex][l]
    s+=' '+SIZES[l]
    if l=='ja': s=s.replace(': ','：').replace(' ','')
    if l=='fr': s=s.replace(': ',' : ',1)
    return s
# meta titles: "Daddy and Me Button-Down Shirts - X" for 8 locales
BTN={'ar':'قمصان بأزرار للأب والابن','el':'Πουκάμισα με κουμπιά για μπαμπά και γιο','he':'חולצות מכופתרות לאבא ולבן','hi':'पापा और बेटे की बटन-डाउन शर्ट्स','ja':'パパと息子のお揃いボタンダウンシャツ','ko':'아빠와 아들 커플 버튼다운 셔츠','pt-BR':'Camisas de botão pai e filho','ru':'Рубашки на пуговицах для папы и сына'}
SHIRT={'ar':'قمصان متطابقة للأب والابن','el':'Ασορτί πουκάμισα μπαμπά και γιου','he':'חולצות תואמות לאבא ולבן','hi':'पापा और बेटे की मैचिंग शर्ट्स','ja':'パパと息子のお揃いシャツ','ko':'아빠와 아들 커플 셔츠','pt-BR':'Camisas pai e filho','ru':'Парные рубашки для папы и сына'}
SUF=' | Dress Like Mommy'
def ttl(handle,l):
    if handle=='matching-men-s-boys-cotton-floral-button-down-shirts-green-daisy-print':
        return f"{BTN[l]} - {PAT['daisy'][l].replace('طبعة ','')}"+SUF
    if handle=='navy-floral-cotton-short-sleeve-button-down-shirt-for-men-boys':
        return f"{BTN[l]} - {PAT['navyflor'][l]}"+SUF
    if handle=='men-s-boys-matching-tropical-floral-cotton-short-sleeve-button-down-shirt':
        return f"{SHIRT[l]} - {PAT['tropflor'][l]}"+SUF
    if handle=='matching-dad-son-tropical-cotton-shirt-short-sleeve':
        return FS[l]+SUF
FS={'ar':'قمصان زهور استوائية متطابقة للأب والابن','cs':'Košile s tropickými květy pro tátu a syna','da':'Matchende far og søn-skjorter med tropiske blomster',
'de':'Vater-Sohn-Partnerlook: Hemden mit Tropenblumen','el':'Ασορτί τροπικά φλοράλ πουκάμισα πατέρα και γιου','es':'Camisas florales tropicales a juego padre e hijo',
'fi':'Isän ja pojan trooppiset kukkapaidat','fr':'Chemises florales tropicales assorties père et fils','he':'חולצות פרחים טרופיות תואמות לאבא ולבן',
'hi':'पिता और बेटे की मैचिंग ट्रॉपिकल फ्लोरल शर्ट्स','it':'Camicie floreali tropicali coordinate padre e figlio','ja':'父と息子のお揃いトロピカル花柄シャツ',
'ko':'아빠와 아들 커플 트로피컬 꽃무늬 셔츠','nl':'Bijpassende tropische bloemenoverhemden vader en zoon','no':'Matchende tropiske blomsterskjorter far og sønn',
'pl':'Pasujące tropikalne koszule w kwiaty ojciec i syn','pt-BR':'Camisas florais tropicais combinando pai e filho','ro':'Cămăși florale tropicale asortate tată și fiu',
'ru':'Парные рубашки с тропическими цветами для отца и сына','sv':'Matchande tropiska blomskjortor far och son'}
