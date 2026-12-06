# Proposal: daddy-and-me-christmas-outfits cs/el structural insert (Experto SEO, 2026-12-06, for CEO decision; NOT applied)

Gap: the English body has 2 blocks right after the intro paragraph that the cs and el bodies lack: (1) the sizes sentence, (2) the 3-product picks block (dlm-guide-picks, 3 images + links). cs/el bodies: 33 blocks, 14 links, 0 images; English: 35 blocks, 17 links, 3 images.

Anchor: insert both blocks immediately after the first </p> of the cs/el body_html (end of the intro, before the first <h2>), same position as English.

Parity check (Admin, 2026-12-06): all 3 linked products ACTIVE; sizes Child 6-12 Months ... Child 13-14 Years and Father S ... Father 4XL on each (16 values); 16/16 variants sellable on each. English sentence "children's sizes from 6-12 Months to 13-14 Years and men's sizes S to 4XL" matches. No stock, speed or review words. No pajama words. Image URLs = the same CDN files English uses. Captions/alts use each product's own live cs/el title (before the em dash).

## cs

Insert after the first </p>:

```html
<p>Tyto sladěné svetry pro tátu a dítě mají dětské velikosti od 6–12 měsíců do 13–14 let a pánské velikosti S až 4XL. Každý svetr má vlastní velikost a cenu.</p>
<div class="dlm-guide-picks" style="display:flex;gap:10px;margin:16px 0">
<a href="/cs/products/burgundy-trim-crew-daddy-and-me-sweaters" style="flex:1 1 0;min-width:0;max-width:240px;text-align:center"><img src="https://cdn.shopify.com/s/files/1/1557/1635/files/image1_82ee4806-850a-497c-965a-c5288c6cb4af.png?v=1790565314&amp;width=480" alt="Bordó svetry s kontrastním lemováním pro tátu a dítě" width="480" height="853" loading="lazy" style="width:100%;height:auto;margin:0"><span style="display:block;font-size:0.85em;line-height:1.3">Bordó svetry s kontrastním lemováním pro tátu a dítě</span></a><a href="/cs/products/red-cable-crew-daddy-and-me-sweaters" style="flex:1 1 0;min-width:0;max-width:240px;text-align:center"><img src="https://cdn.shopify.com/s/files/1/1557/1635/files/image1_422174b4-f2a6-4cae-addb-36c65c7f4bde.png?v=1790557537&amp;width=480" alt="Červené copánkové svetry s kulatým výstřihem pro tátu a dítě" width="480" height="853" loading="lazy" style="width:100%;height:auto;margin:0"><span style="display:block;font-size:0.85em;line-height:1.3">Červené copánkové svetry s kulatým výstřihem pro tátu a dítě</span></a><a href="/cs/products/red-striped-cuff-daddy-and-me-sweaters" style="flex:1 1 0;min-width:0;max-width:240px;text-align:center"><img src="https://cdn.shopify.com/s/files/1/1557/1635/files/image1_1c74120c-8eac-408b-b2a0-0900b81ed949.png?v=1790557085&amp;width=480" alt="Červené svetry s pruhovanými manžetami pro tátu a dítě" width="480" height="853" loading="lazy" style="width:100%;height:auto;margin:0"><span style="display:block;font-size:0.85em;line-height:1.3">Červené svetry s pruhovanými manžetami pro tátu a dítě</span></a>
</div>
```

## el

Insert after the first </p>:

```html
<p>Αυτά τα ασορτί πουλόβερ για μπαμπά και παιδί κυκλοφορούν σε παιδικά μεγέθη από 6–12 μηνών έως 13–14 ετών και σε ανδρικά μεγέθη S έως 4XL. Κάθε πουλόβερ έχει το δικό του μέγεθος και τιμή.</p>
<div class="dlm-guide-picks" style="display:flex;gap:10px;margin:16px 0">
<a href="/el/products/burgundy-trim-crew-daddy-and-me-sweaters" style="flex:1 1 0;min-width:0;max-width:240px;text-align:center"><img src="https://cdn.shopify.com/s/files/1/1557/1635/files/image1_82ee4806-850a-497c-965a-c5288c6cb4af.png?v=1790565314&amp;width=480" alt="Μπορντό πουλόβερ με κοντράστ τελειώματα για μπαμπά και παιδί" width="480" height="853" loading="lazy" style="width:100%;height:auto;margin:0"><span style="display:block;font-size:0.85em;line-height:1.3">Μπορντό πουλόβερ με κοντράστ τελειώματα για μπαμπά και παιδί</span></a><a href="/el/products/red-cable-crew-daddy-and-me-sweaters" style="flex:1 1 0;min-width:0;max-width:240px;text-align:center"><img src="https://cdn.shopify.com/s/files/1/1557/1635/files/image1_422174b4-f2a6-4cae-addb-36c65c7f4bde.png?v=1790557537&amp;width=480" alt="Κόκκινα πουλόβερ με πλεξούδες για μπαμπά και παιδί" width="480" height="853" loading="lazy" style="width:100%;height:auto;margin:0"><span style="display:block;font-size:0.85em;line-height:1.3">Κόκκινα πουλόβερ με πλεξούδες για μπαμπά και παιδί</span></a><a href="/el/products/red-striped-cuff-daddy-and-me-sweaters" style="flex:1 1 0;min-width:0;max-width:240px;text-align:center"><img src="https://cdn.shopify.com/s/files/1/1557/1635/files/image1_1c74120c-8eac-408b-b2a0-0900b81ed949.png?v=1790557085&amp;width=480" alt="Κόκκινα πουλόβερ με ριγέ μανσέτες για μπαμπά και παιδί" width="480" height="853" loading="lazy" style="width:100%;height:auto;margin:0"><span style="display:block;font-size:0.85em;line-height:1.3">Κόκκινα πουλόβερ με ριγέ μανσέτες για μπαμπά και παιδί</span></a>
</div>
```

Apply path if yes: translationsRegister on body_html (cs, el) with the same verify guards (pajama count unchanged, hrefs /cs|/el, HTML balance, claim words), readback, live check, Calidad read.