# Dad-son swim trunks: outdated translated descriptions (expert daddy-and-me, 2026-12-05)

Scope: the 10 active dad-son swim trunks in /collections/daddy-and-me, 20 languages each. Before the fix, 192 description translations were marked outdated.

Cause: the English descriptions were re-saved without HTML comments (for example `<!-- Father Sizes -->`), empty `<ul></ul>` and `<p> </p>`, and editor `data-*` attributes. The translations still carried them. Wording, numbers and images were the same as English.

Separate error: the "Length" column of the size chart (garment length) was translated as body height in most languages (fr Stature, de Körpergröße, es Altura, it Altezza, pl Wzrost, ru Рост, ja 身長, and others). 157 headers were corrected to the garment-length word: fr Longueur, de Länge, es Largo, it Lunghezza, pl Długość, ru Длина, ja 着丈, ko 총장, cs Délka, da Længde, no Lengde, el Μήκος, he אורך, hi लंबाई, nl Lengte, pt-BR Comprimento, ro Lungime. ar, fi and sv already used a word that covers length and were not changed.

Method: the translation tool (`poll_shopify_product_translations.py`) could not translate, because Google's endpoint answered 429. It wrote nothing; this was checked on one product. Instead, each existing translation was cleaned (comments, empty tags, data attributes removed; Length header corrected) and re-registered on body_html only, against the current English digest. It was applied only where the cleaned translation matched English in HTML tag sequence, the numbers in every table cell, and the image URLs. One Japanese translation (classic paisley) lacked the "Practical" label and had one bullet out of order; it was fixed by hand to match English.

Readback (readback.json), 10 products × 20 languages:
- descriptions 200/200 not outdated: the 192, plus 8 that only received the Length header fix;
- translated title and meta_title 400/400 byte-identical to before;
- every other translated key unchanged.

Before-state: before.json, which holds every translation and the English content for each product and language. Rollback: translationsRegister with the before value (it will show outdated again).
