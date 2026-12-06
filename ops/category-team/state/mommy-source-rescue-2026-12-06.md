# Mommy & Me source rescue: the 24 sold listings with no source (2026-12-06, Experto Couples, asked by the CEO)

Read-only search of the repo (frozen exports in group B, sourcing runs in group D, listing records in group E) and of git history. Each listing was matched by its Shopify product id, its current and old handle, its SKUs and its image names. The found supplier links went only to the private index (`~/.config/dresslikemommy/source-index.tsv`, never committed): 13 rows, tagged "Experto Couples mommy rescue". This file has no links or offer ids. Nothing was changed in Shopify or in the frozen exports.

**Result: 13 of 24 have a source (34 of 72 units). 11 have none (38 units, including cream-heart with 12).**

## How the sources were kept
- Until spring 2026, the 1688 link sat in each product's own **Vendor** or **Tags** field. A later clean-up set Vendor to "Dress Like Mommy" and removed the tag, so the only copy left is in the frozen exports from 2026-04-28 (`01_EXPORTS_RAW/SHOPIFY/*_raw.json`, `GPT/products_export_1.csv`, `products_export_1 2_IMPORT_READY.csv`). **These exports must not be cleaned before the index holds every link they contain.**
- Four pajama listings were renamed after launch. Their listing files and the index rows still use the old handle, which is why the earlier check counted them as "no source":
  - autumn-peter-rabbit is now autumn-woodland-bunny
  - peter-rabbit-gauze is now eucalyptus-bunny-gauze
  - peter-rabbit is now watercolor-bunny-garden
  - bamboo-garden-panda-cotton is unchanged
- Six pajama listings use the same copied template SKUs (`DLM-VCF-…`), so SKUs could not tell them apart. They were matched by product id and handle instead.

## Found (13)
Confidence "high" means the link is in the listing's own record (matched by product id), not just near it in a file.

| Units 90d | Listing | Where the source was | Shop name | Confidence |
|---|---|---|---|---|
| 6 | vintage-cottage-floral-mommy-and-me-pajama-set | own Tags + listing file | not recorded | high; one maker offer with several prints (shared with other pajama listings) |
| 6 | autumn-woodland-bunny-mommy-and-me-pajamas | own Tags + listing file under the old handle | not recorded | high; multi-print offer shared with polar-adventure, bamboo-garden, eucalyptus |
| 3 | navy-orange-floral-mommy-and-me-dresses | own Tags (old handle matching-family-tropical-floral-…) | not recorded | high |
| 2 | matching-mom-child-one-shoulder-swimsuit | own Vendor field | not recorded | high; the same offer is on the cow-print swimsuit row |
| 2 | black-and-white-stripe-mommy-and-me-sweaters | own Tags (old handle cozy-matching-black-white-striped-…) | not recorded (2024 knit; not proven to be 玺召) | high |
| 2 | polar-adventure-mommy-and-me-pajamas | own Tags + listing file | not recorded | high; multi-print offer |
| 2 | little-sheep-meadow-mommy-and-me-pajamas | own Tags + listing file | not recorded | high |
| 2 | cream-chiffon-mommy-and-me-maxi-dresses | own Tags | not recorded | high |
| 2 | bamboo-garden-panda-cotton-mommy-and-me-pajamas | own Tags + listing file | not recorded | high; multi-print offer |
| 2 | eucalyptus-bunny-gauze-mommy-and-me-pajamas | own Tags + listing file under the old handle | not recorded | high; multi-print offer |
| 2 | vibrant-rainbow-maxi-dress-set-for-mom-and-daughter-colorful-summer-matching-outfits | own Tags | not recorded | high |
| 2 | blue-tie-dye-butterfly-mommy-and-me-dresses | own Tags; the 2026-04-25 sourcing-run card title also says tie-dye butterfly | not recorded | high |
| 1 | watercolor-bunny-garden-mommy-and-me-pajamas | own Tags + listing file under the old handle peter-rabbit (same image names) | not recorded | high |

None of these records names the shop, so every shop name is still unknown. Whether each offer is still live on 1688 was **not** checked: this pass read only the repo.

## Not found (11)
| Units 90d | Listing | What the records show |
|---|---|---|
| 12 | cream-heart-mommy-and-me-cardigans | Vendor was already "dresslikemommy.com" in the March 2026 export, and no tag held a link. Git history: no link near its handle, old handle or SKU (up to the 40 newest commits per term checked). The old SKUs are 13-digit numbers shaped like 1688 SKU ids (unconfirmed lead). |
| 5 | navy-sprig-mommy-and-me-dresses | The listing record says the link was given in chat and left out of the files on purpose. The history has none either. |
| 4 | sunshine-daisy-family-matching-set | Same: "redacted supplier URL from current request". The link was never stored. |
| 3 | blue-paisley-mommy-and-me-swimsuits | 2024 import. No link in the Vendor field or tags, and none in history. The old SKU has the same 13-digit shape. |
| 2 | pink-resort-ruffle-mommy-and-me-dresses | Link redacted at creation and never stored |
| 2 | blue-watercolor-floral-mommy-and-me-dresses | 2024 import, no link. The one history hit belonged to the next row (a swimsuit), so it was rejected. |
| 2 | ocean-bloom-mommy-and-me-dresses | Link redacted at creation and never stored |
| 2 | green-botanical-ruffle-mommy-and-me-dresses | Link redacted at creation and never stored |
| 2 | color-block-mommy-and-me-swimsuits | 2024 import, no link. The old SKU has the same 13-digit shape. |
| 2 | lavender-mommy-and-me-floral-applique-sleeveless-ruffle-dress | 2026-03 import, no link. The old SKU has the same 13-digit shape. |
| 2 | watercolor-stripe-mommy-and-me-maxi-dresses | 2024 import, no link. The one history hit belonged to the next row (a jumpsuit), so it was rejected. |

## Next ways to close the 11 (not done; each needs the CEO's go)
1. **BuckyDrop order lines.** All 11 sold in the last 90 days, so each fulfilled order should hold the 1688 offer it was bought from. This is a read-only check of the order history and the strongest lead. Start with cream-heart (12 units).
2. **1688 SKU lookup.** For the 2024 and March 2026 imports, the old 13-digit SKUs may be 1688 SKU ids. This only helps together with step 1, or with an image search on 1688 from the test profile.
3. **Owner chat links.** The five 2026 dresses (navy-sprig, sunshine-daisy, pink-resort, ocean-bloom, green-botanical) were built from links Frank pasted in chat. He may still have them.

## Clean-up note for group B
Before group B is cleaned, run the same own-record extraction (Vendor and Tags fields, matched by product id) over **all** active listings, not only these 24. That will save every link the frozen exports still hold. The script is in the Couples scratch folder and can be rerun.
