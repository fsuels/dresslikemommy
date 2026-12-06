# Native-shopper pass, sv (CEO 2026-12-06): top 15 Daddy listings by impressions. Translations only; dynamic-duo excluded.
import json as _j
_h=list(_j.load(open(__file__.rsplit('/',1)[0]+'/before.json')))
B={h:{'sv':[]} for h in _h}
E=lambda i,*p: B[_h[i]]['sv'].extend(p)
KNIT=[('Tyg:','Material:'),('Tjockt, mjukt stickat material.','Tjock, mjuk stickning.'),('Familjeberättelse:','För familjen:'),('Tryck:','Design:'),
 ('Följ skötseletiketten som är insydd i varje plagg.','Följ anvisningarna på den insydda tvättlappen.'),('Storleksutbud:','Storlekar:'),
 ('Välj en storlek till var och en separat för att skapa er matchande look.','Välj storlek för var och en, så matchar ni.'),
 ('och barnens åldrar är de typiska åldrarna för de angivna kroppslängderna.','och barnens åldrar är ungefärliga för de angivna längderna.'),
 ('så jämför med en tröja som passar bra nu.','så jämför gärna med en tröja som redan sitter bra.'),
 ('Redo för foto:','Snygg på bild:'),('Samordnade färger gjorda för julkort och julfoton.','Färger som passar till julkort och julfoton.')]
for i in (0,1,2,5,6): E(i,*KNIT)
E(6,('Klassiska smala krämfärgade kantlinjer vid ärmsluten och nederkanten.','Tunna krämfärgade ränder vid ärmsluten och nederkanten – en klassisk detalj.'))
E(3,('Brett storleksutbud för män och pojkar som ger bra passform för pappor och deras barn.','Många storlekar för pappor och deras barn.'),('Shortsen sätter stämningen med ett tydligt tropiskt blommönster som sticker ut.','Det tropiska blommönstret syns på långt håll.'),('De här shortsen är inte bara badkläder; de är ett sätt för familjer att komma närmare varandra och njuta av sommaren tillsammans.','Mer än badkläder: ett sätt att njuta av sommaren tillsammans.'))
E(4,('Tröjorna har','T-shirtarna har'),('Storlekar för pappor och spädbarn för en nära och bekväm passform','Storlekar för pappor och barn, med nära och bekväm passform'))
E(7,('så setet visar er fina koppling på ett roligt och snyggt sätt.','så setet visar med humor hur bra ni passar ihop.'))
E(8,('Matchande badshortsmodell visas för en vuxen och ett barn','Matchande badshorts för vuxen och barn'),('Enkla att kombinera med enkla sommaröverdelar','Lätta att kombinera med enkla sommaröverdelar'),('gör denna samordnade stil det enkelt','gör den här stilen det enkelt'))
E(9,('barnstorlekar</strong>– välj en eller lägg till båda för en samordnad far-och-son-klädsel.','barnstorlekar</strong> – välj en eller lägg till båda, så matchar far och son.'),('blom-/lövtryck','blom- och lövtryck'),('Korta ärmar + klassisk krage + knappar framtill','Korta ärmar, klassisk krage och knappar framtill'))
E(10,('Skapa en samordnad strandstil','Skapa en matchande strandstil'),('Det uttrycksfulla palmtrycket','Det tydliga palmtrycket'))
E(11,('Skapa en fräsch, samordnad stil','Skapa en fräsch, matchande stil'),('Den uttrycksfulla färgblocksdesignen','Den tydliga färgblocksdesignen'),('för en samordnad far-och-son-stil','så att far och son matchar'))
E(12,('Skapa en samordnad, semesterfin stil','Skapa en matchande, semesterfin stil'),('Passform/användning: herr- och barnstorlekar finns – lägg till båda storlekarna för ett matchande set','Storlekar: herr och barn – lägg båda i varukorgen så matchar ni'),('använd den angivna storlekstabellen och plaggmåtten','kolla storlekstabellen och plaggmåtten'),('(grönt/rött mot ljus botten)','(grönt och rött mot ljus botten)'))
E(13,('Skapa en samordnad sommarklädsel','Skapa en matchande sommarlook'))
E(14,('Dyk ned i det roliga med','Ha kul i vattnet med'),('och njut av leendena och minnena som utan tvekan följer med de särpräglade strandkläderna.','och njut av stranddagar fulla av skratt och minnen.'))
T={_h[0]:{'sv':'Vinröda matchande tröjor med kontrastkant för pappa och barn'},_h[1]:{'sv':'Marinblå matchande kabelstickade tröjor för pappa och barn'},_h[2]:{'sv':'Koksgrå matchande tröjor i lager-på-lager-stil för pappa och barn'},_h[5]:{'sv':'Röda matchande kabelstickade tröjor för pappa och barn'},_h[6]:{'sv':'Röda matchande tröjor med randiga muddar för pappa och barn'}}
