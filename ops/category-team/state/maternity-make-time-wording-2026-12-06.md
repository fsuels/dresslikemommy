# Make-time wording — exact replacement per gown (Experto Maternity, 2026-12-06)

Status: GATED. English description edit, awaiting the owner's yes together with the made-to-order policy fix. Nothing has been changed.

Why: the 8 gowns that take 15 days to make promise a delivery window ("allow about 27-31 days for delivery"). The other 18 made-to-order gowns state only the make time and point to the delivery estimate on the page. The make time stays exactly 15 days. Nothing is hidden or shortened.

Current sentence, the same on all 8, inside `<li><strong>Made to order:</strong> …</li>`:

> each gown is sewn after you order and is ready to ship in about 15 days, so please allow about 27-31 days for delivery. Order early for a planned photoshoot.

## `rose-hem-tulle-off-shoulder-maternity-gown`

- Replace: `each gown is sewn after you order and is ready to ship in about 15 days, so please allow about 27-31 days for delivery. Order early for a planned photoshoot.`
- With: `about 15 days to make before it ships. Delivery time after that depends on your country; see the estimate on this page. Order early for a planned photoshoot.`

## `champagne-tulle-puff-sleeve-bow-maternity-gown`

- Replace: `each gown is sewn after you order and is ready to ship in about 15 days, so please allow about 27-31 days for delivery. Order early for a planned photoshoot.`
- With: `about 15 days to make before it ships. Delivery time after that depends on your country; see the estimate on this page. Order early for a planned photoshoot.`

## `one-shoulder-rosette-cape-chiffon-maternity-gown`

- Replace: `each gown is sewn after you order and is ready to ship in about 15 days, so please allow about 27-31 days for delivery. Order early for a planned photoshoot.`
- With: `about 15 days to make before it ships. Delivery time after that depends on your country; see the estimate on this page. Order early for a planned photoshoot.`

## `satin-statement-puff-sleeve-ruffle-train-maternity-gown`

- Replace: `each gown is sewn after you order and is ready to ship in about 15 days, so please allow about 27-31 days for delivery. Order early for a planned photoshoot.`
- With: `about 15 days to make before it ships. Delivery time after that depends on your country; see the estimate on this page. Order early for a planned photoshoot.`

## `ruffle-cloud-3d-bodice-tulle-maternity-gown`

- Replace: `each gown is sewn after you order and is ready to ship in about 15 days, so please allow about 27-31 days for delivery. Order early for a planned photoshoot.`
- With: `about 15 days to make before it ships. Delivery time after that depends on your country; see the estimate on this page. Order early for a planned photoshoot.`

## `ruffle-collar-organza-off-shoulder-maternity-gown`

- Replace: `each gown is sewn after you order and is ready to ship in about 15 days, so please allow about 27-31 days for delivery. Order early for a planned photoshoot.`
- With: `about 15 days to make before it ships. Delivery time after that depends on your country; see the estimate on this page. Order early for a planned photoshoot.`

## `boho-lace-off-shoulder-2-piece-maternity-photoshoot-set`

- Replace: `each gown is sewn after you order and is ready to ship in about 15 days, so please allow about 27-31 days for delivery. Order early for a planned photoshoot.`
- With: `about 15 days to make before it ships. Delivery time after that depends on your country; see the estimate on this page. Order early for a planned photoshoot.`

## `puff-sleeve-ruffle-cloud-high-slit-maternity-gown`

- Replace: `each gown is sewn after you order and is ready to ship in about 15 days, so please allow about 27-31 days for delivery. Order early for a planned photoshoot.`
- With: `about 15 days to make before it ships. Delivery time after that depends on your country; see the estimate on this page. Order early for a planned photoshoot.`

The replacement matches word for word the line on the 18 gowns that take 5–10 days (for example `dotted-tulle-off-shoulder-maternity-gown`: "about 10 days to make before it ships. …").

## After the yes

1. Edit the `<li>` text only, on these 8 products.
2. Re-translate `body_html` in 20 locales. The edit marks them outdated, so use the reviewed translation path and seed the cache.
3. Check that `custom.made_to_order_days` still reads 15.
4. Read back on the storefront in en, es and fr.
