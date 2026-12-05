# 1688 followed-suppliers feed (first step of every sourcing turn)

Owner, 2026-12-04: he follows sellers on 1688 and the site shows their new releases; use it to work efficiently. Studied in the app's browser pane on 2026-12-05 (owner account, logged in).

## What 1688 gives for free

1. **New-arrivals feed** (home page box "Suppliers New Arrivals" -> View; page title 供应商上新, path `air.1688.com/kapp/1688-pc/new-close-products/`). One page with every new product of the suppliers the account follows or bought from, grouped by day ("New today: N suppliers, M new models"), each card with title, price, season attribute and shop name. One read replaces opening each shop.
2. **My suppliers** (home left menu Me -> Followed; page title 我的供应商, path `air.1688.com/kapp/1688-pc/favorites/shop?tab=attention&version=new`). Tabs All / Follow / Bought. Each shop row shows a badge such as "5 new models in the past 7 days" or "2 new models were released yesterday", the five newest products with their release date, and a link to the shop's own new-products list. No badge = nothing new: skip the shop.
3. Per shop: "Set as special attention" (pins it to a short list) and "Set up groups". Both change the owner's account: only with the owner's yes.

Counts on 2026-12-05: All 53, Follow 20, Bought 33.

## How a turn uses it (cheap first)

1. Open the new-arrivals feed once. Read with `get_page_text`, not screenshots. Keep only cards of the role's category whose shop is on the role's "Vendors to watch" list or the followed list below.
2. If the feed shows nothing for the category since the role's last turn, open My suppliers only to confirm badges, then go to the open search (Copilot pre-screen). If it shows something, qualify that first: a followed shop already passed the supplier checks once, so only the offer checks remain (release-year attribute, dispatch, economics, photo per colour).
2b. A badge on a shop that is on the scorecard's "Always watch" list or on the role's "Vendors to watch" is never skipped: open that shop's own new-products list (the badge links to it) and read the new titles, even when the feed shows no titles for it. Other shops with a badge: open at most two per turn.
3. Write in the role's state file: date read, shops with new models, what was qualified. That date is the "since" of the next turn.
4. A good new maker found in open search: add it to "Vendors to watch" and put one line in `state/_OWNER.md` asking the owner to follow it (or approve the CEO following it). Never follow, unfollow, group or mark shops without that yes.

## Followed shops on 2026-12-05 (names as 1688 shows them in English; no links)

With new models in the last 7 days: Dongguan xinshengsheng clothing (5 in 7 days), Dongguan humen tianming garment factory (1), Huangchuan laimengde clothing technology (1 yesterday), Shenzhen stiqi e-commerce (2 yesterday), Beijing hongwang bokai trading (1 yesterday), Dongguan humen yiyabeibei clothing store (1), Yiwu die rou apparel (2 yesterday), Dongguan sixi clothing (1 yesterday), Huzhou zhixi clothing (6 today), Shantou nuoyan clothing (1).
With new models in the last 30 days: Guangzhou saimeiren garment (2), Shishi yubeier clothing trading (1).
Nothing new: Huizhou tiansui clothing, Foshan malala clothing, Foshan chenyang clothing, Foshan hongsheng clothing, Shenzhen hanyisu e-commerce, Lianjiang chengbei yiman clothing store, Foshan huihui jiazhu clothing, Huzhou toma top clothing factory (no products now).

Each category expert maps these shops to its category in its own "Vendors to watch" on its first read. The 33 "Bought" shops are not listed here yet.

## Which makers earn (read before choosing what to qualify)

`ops/category-team/state/vendor-scorecard-2026-12-05.md`: sales, refunds, hours to fulfilment and margin per maker from real orders (2026-10-06 to 2026-12-04). Start with its "Always watch" list. The best seller, 东莞市森大服饰 (senda: Nordic Yoke and the father-and-child sweaters), is not among the 20 followed shops; it is the first follow to ask the owner for. 58% of recent revenue comes from 56 products whose maker is not recorded in the repo: each category expert records the maker of its own sellers (shop name only) the next time it touches them.

## Open searches: filter before reading (added 2026-12-05)

Ten turns on 2026-12-04/05 read hundreds of offers and passed none; almost every fail was a supplier gate (48 h pickup under 95%, fulfilment under 97%, shop under 3 years, dispatch promise of 3 to 15 days), not the product. So do not read unfiltered results:
- On the results page switch on 1688's own filters first: dispatch within 48 hours (48小时发货), and where offered the trusted-factory or years-open filters (实力商家 / 深度验厂 / 诚信通 years); try the Guangdong location filter first and remove it only if fewer than 10 results remain.
- Sort by sales or by repeat-buyer rate, read the first screen only, and open at most 3 shops per search. Check the shop's gates before the product details.
- The app browser pane has no Copilot extension; the pre-screen there is these filters plus the shop's own score panel.
- Candidates seen but not opened go in the private notes and are opened first on the next turn, before any new search.
