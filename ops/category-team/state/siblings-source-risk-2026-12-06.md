# Siblings source risk check (Experto Siblings, 2026-12-06, read-only except the private index)

Scope: the 9 ACTIVE siblings listings (product type Siblings, Admin 2026-12-06). No URLs, offer ids, order numbers or customer data here; ids were written only to the private source index (~/.config/dresslikemommy/source-index.tsv).

Finding: before this check, 0 of 9 had a row in the private source index. Every one had a trail elsewhere (build script, private recipe or private sourcing notes), so all 9 now have a row (9 rows added; index 309 -> 318 lines).

| listing | maker (shop name only) | source trail | confidence | 90 d landing sessions | 90 d units |
|---|---|---|---|---|---|
| teddy-bear-siblings-christmas-sweaters | 深圳市宝安区腾云鸽服装商行 | build script + TRUSTED-SUPPLIERS + offer re-read 2026-12-06 | high | 92 | 0 |
| nordic-hearts-siblings-christmas-sweaters | 腾云鸽 (inferred) | build script; offer not re-read since 2026-09 | medium | 50 | 0 |
| red-truck-siblings-christmas-sweaters | 腾云鸽 (inferred) | build script; offer not re-read since 2026-09 | medium | 39 | 0 |
| cozy-fleece-siblings-matching-pajamas | 台州市椒江梦婕服装厂 | private recipe + saved offer page | high | 11 | 0 |
| pumpkin-patch-siblings-matching-sweaters | 台州市亦晗贸易有限公司 | private recipe + saved offer page | high | 3 | 0 |
| cable-knit-siblings-matching-sweaters | 东莞市牧绒服饰 | private recipe + sourcing notes | high | 1 | 0 |
| navy-raglan-siblings-matching-sweatshirts | 东莞市四喜服饰 | private recipe + sourcing notes | high | 0 | 0 |
| burgundy-heart-knit-siblings-matching-sweaters | 东莞市四喜服饰 | private sourcing notes (same design as the burgundy-heart mommy-and-me listing) | high | 0 | 0 |
| red-diamond-knit-siblings-matching-sweaters | 东莞市四喜服饰 (inferred) | recipe points to the family packet; matched to the mommy-and-me listing file of the same design and maker | medium | 0 | 0 |

Sessions = landing-page sessions, all languages, last 90 days. Units = net items sold, last 90 days: 0 for every siblings listing (the siblings sales so far come through the family listings in the collection).

Shared SKUs: none. Every siblings listing uses its own SKU prefix (DLM-SB..), store-wide check of all variant SKUs, 2026-12-06. The three DRAFTs (nordic-yoke, scribble-heart, love-you-heart) are also unique.

Risk ranking (what breaks if the source disappears):
1. nordic-hearts and red-truck: the most visited after teddy, shop match inferred, offers not re-read since September. A delisted offer would leave a live listing with nothing behind it.
2. red-diamond: source inferred from the sister listing; confirm on the next 1688 read.
3. The four 四喜 listings share one maker (UNPROVEN): one maker problem hits navy-raglan, burgundy-heart and red-diamond together (and the family/couples/daddy versions).

Recommendation: on my next 1688 turn, spend the first page on the 腾云鸽 shop list to confirm the nordic-hearts and red-truck offers (and that they are still listed) before the new-maker search; then mark red-diamond confirmed or fix it. No listing change needed now.
Observation, not changed: some tracked repo files outside this lane already carry offer ids (the supplier table and older vendor-image folders under ops/sourcing); flag for the CEO.
