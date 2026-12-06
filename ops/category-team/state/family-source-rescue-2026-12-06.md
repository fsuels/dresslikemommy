# Family source rescue: 9 sold listings with no registered source (siblings expert for Family Matching, 2026-12-06)

Read-only search of ops/listings, old Shopify exports, audit packets and git history. Source ids went only to the private source index, not to this file. together-heart is excluded because Family keeps it.

| listing | found | shop name | confidence | evidence (no ids) |
|---|---|---|---|---|
| tropical-meadow | yes | not stated | high | offer link stored as a product tag in the 2026-04-28 variant export, on the same Shopify product id |
| cable-knit heart pullovers | yes | not stated | high | same: product tag in the 2026-04-28 export |
| striped cardigans (navy/red heart) | yes | not stated | high | same: product tag in the 2026-04-28 export |
| gradient-ombre | yes | not stated | high | same: product tag in the 2026-04-28 export |
| tropical-palm-floral | partial | unknown | low to medium | 2 store images carry one 1688 seller's member id; 3 candidate offers from that seller in an old commit. The exact offer is unconfirmed. |
| blue-tropical-floral | partial | unknown (same seller inferred) | low | created the same day as tropical-palm with the same SKU prefix; its photos are AI-made, so they cannot confirm the design |
| tropical-floral outfit set | partial | unknown (same seller inferred) | low | same as blue-tropical-floral |
| light-blue halter set | no | - | - | only old SKUs and CDN images; no offer link in any export |
| sunshine-daisy | no | - | - | its listing file says the supplier link was redacted; no export carries it |

Notes:
- The three tropical listings share a SKU prefix that first appears on 2019 listings (now archived) from a different offer. The prefix was copied over, so it does not prove the current source.
- Another session's private raw mapping file (rescue-raw-2026-12-06.json) pairs these 4 offers with Mommy and Me handles. The export's own handle and product id columns show they belong to the 4 Family listings above. Trust this table over that file.
- No shop names are stated in the repo for any of the 4. A 1688 turn would give them, one page each.

Next (recommended): on a 1688 turn, image-search the heroes of the halter set, sunshine-daisy and tropical-palm (one page each), then open the 4 known offers to record shop name and status. Give the three tropical listings their own SKUs before the next order, so orders cannot be routed to the 2019 source.
