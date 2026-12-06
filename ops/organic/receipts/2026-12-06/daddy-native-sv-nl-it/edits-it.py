# Native-shopper pass, it (CEO 2026-12-06): top 15 Daddy listings. Translations only.
import json as _j
_h=list(_j.load(open(__file__.rsplit('/',1)[0]+'/before.json')))
B={h:{'it':[]} for h in _h}
E=lambda i,*p: B[_h[i]]['it'].extend(p)
KNIT=[('Tessuto:','Materiale:'),("Seguire l'etichetta di cura cucita in ogni capo.","Segui le istruzioni dell'etichetta cucita in ogni capo."),
 ('e le età dei bambini sono quelle tipiche per quelle altezze.','e le età dei bambini sono indicative per quelle altezze.'),
 ('quindi confrontale con un maglione che oggi ti sta bene.','quindi confrontale con un maglione che hai già e che ti sta bene.')]
for i in (0,1,2,5,6): E(i,*KNIT)
E(5,('Classica trama a trecce con bordino crema.','La classica trama a trecce, con bordino crema.'))
E(6,("Classico bordino crema ai polsini e all'orlo.","Sottili righe crema ai polsini e all'orlo, un tocco classico."))
E(3,('Ampia gamma di taglie per uomo e bambino, per papà e i loro figli.','Tante taglie per papà e figli.'),('Questi pantaloncini danno il tono con un audace motivo floreale tropicale che si fa notare.','Il motivo floreale tropicale non passa inosservato.'),("Questi pantaloncini non sono solo un costume: sono un modo per le famiglie di stare insieme e godersi l'estate.","Più di un costume: un modo per godersi l'estate insieme."))
E(4,('Taglie disponibili per papà e neonati','Taglie per papà e bambini'))
E(7,('Realizzato in morbido tessuto in misto cotone','Realizzato in morbido misto cotone'),('Stile a maniche corte, perfetto per il caldo o da sovrapporre','Maniche corte, perfette per il caldo o da sovrapporre'))
E(8,('Stile di pantaloncini da bagno coordinati mostrato per un adulto e un bambino','Pantaloncini da bagno coordinati per adulto e bambino'),('Pannello inferiore rosa acceso con parte superiore nera a contrasto','Parte inferiore rosa acceso e parte superiore nera a contrasto'))
E(9,('—scegline una oppure aggiungile entrambe per un outfit coordinato papà e figlio.',': scegline una o prendile entrambe per un outfit coordinato papà e figlio.'),('Maniche corte + colletto classico + chiusura con bottoni sul davanti','Maniche corte, colletto classico e bottoni sul davanti'))
E(10,("L'audace motivo di palme","Il vivace motivo di palme"))
E(11,('Linea essenziale e moderna da pantaloncino da bagno,','Linea essenziale e moderna,'))
E(12,('Vestibilità/uso: disponibili taglie da uomo e da bambino: aggiungi entrambe le taglie per un set coordinato','Taglie: uomo e bambino – prendile entrambe per un set coordinato'),('(verde/rosso su base chiara)','(verde e rosso su fondo chiaro)'),('usa la tabella delle taglie e le misure del capo indicate','controlla la tabella delle taglie e le misure del capo'))
E(13,('Stampa tropicale a fiori + foglie di palma','Stampa tropicale con fiori e foglie di palma'))
E(14,('di tutte le età, per tutti.','di tutte le età.'),('e goditi i sorrisi e i ricordi che sicuramente seguiranno con questo originale abbigliamento da spiaggia.','e goditi giornate al mare piene di sorrisi e ricordi.'))
T={_h[0]:{'it':'Maglioni bordeaux coordinati per papà e bambino, con bordi a contrasto'},_h[8]:{'it':'Pantaloncini da bagno coordinati per papà e figlio, a blocchi rosa e nero'},_h[9]:{'it':'Camicie tropicali in cotone blu scuro coordinate per papà e figlio'},_h[11]:{'it':'Costumi da bagno coordinati a righe verdi per papà e figlio'}}
