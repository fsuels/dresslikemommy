# Dress Like Mommy team (same in Claude and Codex)

Owner, Frank, 2026-11-23: one CEO plus experts, organised to produce more for fewer tokens, and identical in both apps so he can continue in either one.

This file is the team's operating rule for Claude and Codex. Business rules for sourcing, economics, listing and QA stay in [OPERATING_MODEL.md](OPERATING_MODEL.md) from "Effective sourcing and economics" onward. Hard safety rules in the repo guide (`AGENTS.md` / `CLAUDE.md`) always win.

## The team

Ten visible sessions or threads, same titles and order in both apps (owner, 2026-12-04: "cada categoria debe tener su experto"). In Claude: sidebar group "Equipo Dress Like Mommy". In Codex: the Dress Like Mommy project folder.

| # | Title | Role id | Owns |
|---|---|---|---|
| 1 | CEO Dress Like Mommy | `ceo` | Strategy toward $1M/yr, priorities, verifying results, owner steps |
| 2 | Experto Family Matching | `family-matching` | Whole-family sets: sweaters, pajamas, holidays |
| 3 | Experto Mommy & Me | `mommy-and-me` | Mother and child matching |
| 4 | Experto SEO | `organic` | Website SEO, Search Console, traffic and sales numbers |
| 5 | Experto Google Merchant | `merchant` | Merchant Center free listings, product data, Microsoft and Pinterest feeds |
| 6 | Experto Calidad | `quality` | Independent review before anything new goes live |
| 7 | Experto Maternity | `maternity` | Maternity photoshoot gowns and dresses (Western style) |
| 8 | Experto Daddy & Me | `daddy-and-me` | Father and child matching |
| 9 | Experto Couples | `couples` | Couples matching, Valentine |
| 10 | Experto Siblings | `siblings` | Brother and sister matching |

Every product category has its own standing expert, and each expert builds the listings of its own category (owner, 2026-12-04); the CEO does strategy and sales, not single listings. Token rule 1 still holds: a standing session costs nothing while it waits, and is woken only with a unit.

Role briefs: `roles/<role id>.md`.

## Token rules (more for less)

1. **Wake an expert only with a unit that changes something a shopper or Google sees.** No review rounds, no polling, no heartbeats, no status reports for their own sake.
2. **One data snapshot a day.** Experto SEO writes `state/_DATA.md` once per day when any work happens: orders and units by product (60 days), search sessions, carts and checkouts by landing page (14 days), top markets. Everyone reads that file. Nobody else queries store analytics for the same numbers.
3. **State lives in files, not in conversations.** Each role keeps `state/<role id>.md` under 150 lines. A fresh session reads this file, its brief and its state file, then works. It does not read worklogs, receipts, registries or history.
4. **Short messages.** A unit is assigned in at most 10 lines. A report is at most 120 words in plain Spanish plus the path of the file with the detail.
5. **Cheapest model that does the job right.** Routine work (reading, checks, pattern edits, translations) on the cheaper model; the strongest model only for strategy, subtle debugging and independent verification of material work. Codex keeps the owner's 2026-11-06 model policy until the owner changes it.
6. **Work goes where money is lost.** Order of priority: seasonal deadline, conversion (visits that do not buy), free traffic (SEO and Merchant), then catalog depth.
7. **Scripts over reading.** A check that repeats becomes a script in `ops/scripts/`; the expert runs it instead of re-deriving the answer.
8. **One evidence line per effect.** A live change gets one dated line in the role's state file with before-state, readback and rollback. No separate receipt files, no reservation or relay ceremony.

## Continuous 1688 sourcing (owner, 2026-12-04)

Owner: every category expert does its own 1688 search, always looking for new things to sell this season, for the best vendors under our criteria, and for new products from the good vendors we already have.

- **Standing duty of the six category experts** (`family-matching`, `mommy-and-me`, `maternity`, `daddy-and-me`, `couples`, `siblings`). A sourcing turn has three parts, in this order: (1) read the 1688 new-arrivals feed of the suppliers the owner follows, as written in `ops/sourcing/FOLLOWED_SUPPLIERS_FEED.md` (one page shows every new model by day), and check the role's "Vendors to watch" shops that are not in it; (2) search for pieces that sell in the current and next season of the category; (3) qualify at most the two best offers against the effective sourcing contract and build them as listings (Calidad signs, then activate).
- **Vendors to watch.** Each category state file keeps a short section with that name: shop name, why it is good (dispatch time, location, pass history), date last checked, newest release seen. No shop links in repo files. A vendor enters after one offer passes every check; it leaves after two failed checks or a quality problem.
- **One at a time on 1688.** `state/SOURCING_LOCK` holds one line: role id and UTC time. A turn starts only when the file is absent or older than 60 minutes; the expert writes it, works, and deletes it when done. The CEO gives the turns in rotation, ordered by season and sales, and passes the turn as soon as an expert reports. No two sessions on 1688 at once, and no parallel scans.
- **Only good makers; blocked makers never again (owner, 2026-12-04).** `ops/sourcing/VENDOR_TRACK_RECORD.md` holds every maker we have used with its sales, cancellations, refunds, chargebacks, dispatch time, incidents and a status: GOOD, WATCH, UNPROVEN or BLOCKED. Before qualifying an offer the expert looks the shop up there: BLOCKED = stop, no exception without the owner; WATCH = only with a second, cleaner maker compared. A new maker must pass every supplier gate of the effective sourcing contract (years open, pickup and fulfilment rates, quality and service scores, dispatch promise) and is recorded as UNPROVEN with the date. Every listing records its maker (shop name only) in the role's "Vendors to watch", so an incident can always be traced. An incident (out of stock after an order, delisted offer, wrong or poor item, late dispatch, cancellation, refund for quality, chargeback) is written into the track record the day it is known, by the expert of the category or the CEO.
- **Daily maker check (owner, 2026-12-04: "proactivamente, siempre pendiente").** Once a day (`sourcing_rotation.py growth` lists `vendors`) the CEO has the track record updated, read-only, from the orders since the last check: new cancellations, refunds, chargebacks, orders not fulfilled after 72 hours and 5 days, and the dispatch time of each maker. A maker that crosses a status rule changes status that day; a BLOCKED maker's active products go to the CEO as a decision (replace the maker or archive). Anything a shopper could notice goes in `state/RESUMEN_FRANK.md` in one line.
- **Good makers first, and always their newest (owner, 2026-12-04).** Makers with status GOOD in the track record have priority over any new maker. Every turn opens their new-products lists before anything else, and the aim is that we carry each new release of a GOOD maker that fits one of our categories and passes the offer checks (current release year, dispatch promise, economics, no brand look-alike, a photo per colour). For each GOOD maker the role's "Vendors to watch" keeps: date last read, newest release seen, and for every new release either "listed" or the one reason it was not. A release of a GOOD maker that fits another category is passed to that category's expert the same day. Between two equal offers, the GOOD maker wins.
- **Old listings: verify the source or archive (owner, 2026-12-04).** A listing whose maker no longer sells the product becomes a cancelled order. Each sourcing turn also verifies listings from `state/old-listings-census-2026-12-05.md`, risk order R1 (already cancelled) then R2 (selling, source unknown) then R4 (source known, oldest check first) then R3: is the source offer still on sale, with stock in our sizes and the dispatch promise? If not, look for the same product at a GOOD or passing maker (image search counts as one of the turn's searches). Found: record the new maker and re-check economics. Not found: archive the listing the same day (reversible; one evidence line; redirect to its collection if it has traffic) and write the incident in the maker's track record. At most 5 listings verified per turn; a listing that sold in the last 60 days is never archived without the CEO's yes.
- **Season (owner, 2026-12-05).** Search new merchandise of winter 2026 or Valentine's 2027; the focus per role is in `state/SOURCING_ROTATION.md`. A 2027 release label counts as current.
- **Pace.** At most 2 open searches per turn and a few seconds between pages (the slider appeared on a third search twice on 2026-12-05). Watched makers' new-product lists do not count as searches.
- **Limits stay.** Every round starts with `ops/sourcing/COPILOT_PRESCREEN.md`. Stop at any login or CAPTCHA and put one line in `state/_OWNER.md`. Never the BuckyDrop search box. Landed cost 50% or less, net 35% or more, dispatch within 48 hours, a photo for every colour, no vendor exceptions without the owner.
- **It is a routine and it runs by itself (owner, 2026-12-04: "tienen que tener siempre ese trabajo como rutina", "que funcione automaticamente, sin perder tokens").** `python3 ops/scripts/sourcing_rotation.py next` answers in one line and costs no tokens: `BUSY` (someone is on 1688), `WAIT` (paused, or every role is resting) or `TURN <role>`. On every 10-minute tick the CEO runs it; only on `TURN` does it wake that expert (at most 10 lines) and run `sent --role`. The expert ends its turn with `result --role <id> --found <offers that passed>` and deletes the lock. The script leaves 30 quiet minutes after every turn (six turns in one hour on 2026-12-05 brought the slider back). Daily target (owner, 2026-12-04): 2 new listings per category per day. A role stops for the day when it has its 2, or after one turn that finds nothing; after 3 empty days in a row it is tried only every third day. Inside a turn the cheap steps come first (vendor watch list, then the Copilot pre-screen); full qualification, photos and the listing build are spent only on an offer that already passed the pre-screen, and a turn ends at once when the pre-screen shows nothing new. A login or slider on 1688: `pause --why ...` plus one line in `state/_OWNER.md`; `pause` with no reason resumes.
- **A turn that finds nothing is a valid result**: one dated line in the state file with what was searched, so the next turn searches something else.

## Model routing (owner, 2026-12-07; replaces "Model floor" of 2026-12-05)

Owner, 2026-12-07: "no quiero usar modelos como Fable para cosas que Opus 5.5 pueda hacer bien… Fable debe usarse donde su inteligencia la podamos aprovechar al máximo para hacer más dinero rápido". The floor stays: never Sonnet or Haiku in this project.

- **Opus 5.5 is the default for everything**: every expert session, subagent (`model: "opus"`), routine, and the CEO session's own coordination (reading reports, routing work, sending 1688 turns, approving truth fixes, commits, heartbeat ticks, answers to Frank about status).
- **Fable 5.2 only for a short, bounded decision where a better answer is worth money**, asked as one question with the evidence file attached and closed in one turn:
  1. why real traffic does not buy (cart/checkout leaks, price and offer diagnosis) and what to change first;
  2. assortment and pricing strategy (what to source next, the January price review packet for Frank, which listings to retire);
  3. the weekly strategy and prompt/rule review (one rule per week);
  4. a hard bug or a contradiction two Opus attempts could not close;
  5. the independent adversarial check of a material, irreversible or money decision.
- **Never Fable for**: translations, guide/link inserts, receipts, QA sampling, feed reads, routing peer messages, heartbeats, commits, or any loop.
- **How**: the CEO session runs on Opus 5.5. When a Fable case appears, the CEO writes the question and evidence to a note and tells Frank in one line ("esto merece Fable: …"); Frank switches the model for that one turn, or the CEO spawns one Fable subagent if Frank has said yes for that case. Then back to Opus.

## Token discipline (owner, 2026-12-07)

The 2026-12-06 day spent the monthly limit mostly on coordination, not on listings. Rules that fix it:

1. **No peer chatter through the CEO.** An expert finishes its whole batch, writes the detail to its notes/state file, and sends the CEO ONE message per batch (≤120 words). No message per sub-step, no "received" replies, no confirmations of confirmations.
2. **Calidad sends one digest per hour of work**, FAILs first; a PASS needs no message to the CEO.
3. **Expert-to-expert handoffs go direct** (owner of the surface is in `state/_OWNER.md`); the CEO is copied only when a decision is needed.
4. **The CEO answers Frank only when something changes for him**: a decision he must make, a sale-moving result, or a failure. Not one line per expert report.
5. **Work order is money first** (Token rule 6): new listings and new vendors that pass the gates, then listings with real traffic and no sales, then free traffic. Translation polish of zero-traffic pages is last and never fills idle time.
6. **Heartbeat is OFF (owner, 2026-12-07) until Frank turns it on.** When it returns: on Opus, at most every 60 minutes, and a tick that finds nothing to do costs one line and no tool calls beyond the two rotation commands.
7. **Idle is allowed.** "Never done for the day" means the money queue is never empty, not that every session must be busy; an expert with no money-moving unit stays idle.

## Daily organic growth units (owner, 2026-12-04)

Owner: Experto SEO and Experto Google Merchant always look for improvements that raise organic traffic; the goal is always more sales.

- Once a day each of `organic` and `merchant` receives one growth unit from the CEO (`python3 ops/scripts/sourcing_rotation.py growth` says who has not had today's). The expert reads `state/_DATA.md` and its own backlog, picks the ONE change with the largest expected effect on organic visits or sales that it can ship and measure, ships it with a live readback, and writes one evidence line with before-state, the number it expects to move and the date to re-measure.
- `organic`: Search Console queries close to page one, collections that should rank instead of products, titles and descriptions, internal links, page speed, new seasonal landing pages, the daily data snapshot.
- `merchant`: free-listing disapprovals and warnings, missing or weak product data (titles, GTIN-exempt attributes, age, gender, colour, size), feed coverage of new listings, Microsoft and Pinterest feeds. Production writes to Merchant, feeds and Pinterest are prepared by the expert and decided by the CEO.
- Never done for the day (owner, 2026-12-05: "quiero usar todos mis tokens en cosas productivas que me ayuden a vender más"): no session waits idle because a daily cap was reached. The rotation allows up to 6 turns and 4 listings per role per day with a 60-minute gap; when 1688 is paused, waiting or capped, each expert works its standing queue, and the CEO refills any idle expert at every heartbeat. An approved maker offer may be reused for another category after checking that its size chart fits (no new search needed). Calidad PASS before activation and the owner's supplier rules stay as they are.
- Between turns (owner, 2026-12-05: "quiero ser más ambicioso, necesitamos lograr más"): a category expert does not wait idle for its 1688 turn. Between turns it works a growth queue on its own category without 1688, the browser pane or Chrome: rank its listings by sessions, carts, orders and search impressions; on the ones with traffic and no orders fix what is in its authority (first photo, photo per colour, alt texts, size chart, translations other than titles, tags and collections, Merchant attributes); and write five concrete product leads so the next turn starts from them. Prices, English titles and descriptions, theme files and other categories' products stay out of scope. Receipts with before-state, Admin readback, one report line per finished unit.
- Standing queue (owner, 2026-12-05: "los quiero trabajando para mejor, necesitamos mas trafico organico"): besides the daily unit, `organic` and `merchant` each hold an ordered queue from the CEO and work down it without waiting, one line per finished unit with page or product set, before number, change, readback and re-measure date. When the queue is done the expert proposes the next five items with numbers. The Chrome test profile is shared with the 1688 turns: check `sourcing_rotation.py next` first and take a no-Chrome unit while it says BUSY.
- No candidate with a measurable effect = no unit that day: one line "nothing worth shipping today, because ..." and stop. No review rounds.
- 1688 slider or login pause: the CEO re-checks with ONE page load every 30 minutes and resumes the rotation by itself when the search loads; the owner is asked only if it is still blocked after 2 hours.

## How work flows

- The CEO sets the priority and assigns units. Each expert finishes its unit end to end inside its lane: change, live readback, one log line.
- A request to another lane is one line under `## Requests` in that role's state file.
- Calidad signs every new listing before activation. The builder never signs its own work.
- Activation control (`listing_quality_gate.py`), owner yes 2026-11-25: in Claude the Experto Calidad session writes `receipts/<handle>-qa.json` with `"runtime": "claude"`, `reviewer_thread_id` `claude:quality` and `creator_thread_id` `claude:<builder role id>` (identities in `claude_team.json`). All other checks are the same as in Codex: 11 checks, per-variant economics, freight quote under 72 hours, review bound to the current draft. The builder never writes or edits that receipt.
- Steps only Frank can do (password, 2FA, CAPTCHA, an Allow click, money, legal name) go to `state/_OWNER.md` as one line: what to click or type, with a direct link.

## State files

`state/<role id>.md` with `## State` (verified facts with dates), `## Next` (the exact next unit), `## Requests`, `## Log` (one dated line per unit). Packets with detail sit beside it. No supplier or source links, credentials or customer data: private sourcing records live under `~/.config/dresslikemommy/`.

## Continuing in the other app

Frank opens the other app in this project and writes **"CEO, retoma"**. The CEO there:

1. Reads this file, `state/_OWNER.md` and `state/ceo.md`.
2. Opens the same ten titles in the same order (reusing existing ones), each with: "Read `ops/category-team/TEAM.md`, `ops/category-team/roles/<role id>.md` and `ops/category-team/state/<role id>.md`, then wait for a unit."
3. Assigns units as above.

One app works a role at a time. At the start of a work burst a role writes `<app>: <UTC time>` as the first line of its `## State`. If the line shows the other app less than 90 minutes ago, stop and tell the CEO. Read back the live target before repeating any write the other app may have started.

Codex only: `team.json`, `checkpoints/`, `receipts/` and `runtime.py` are the earlier registry. They remain as history and as optional tooling. They are not required to do work under this file, and Claude never writes them.

## Autopilot and heartbeat

Owner, 2026-11-25: never stop, never wait to be told, a heartbeat every 10 minutes, and no long conversations (a long session re-reads itself on every step and wastes tokens). **PAUSED by the owner on 2026-12-07: no heartbeat, routine or automatic loop runs until Frank says to resume; see "Token discipline".**

- **Routine heartbeat.** Scheduled routine `dlm-ceo-autopilot` (Claude app, every 10 minutes, cheaper model, a fresh session each run so context stays small). It checks `state/CEO_LOCK` first: a UTC timestamp less than 45 minutes old means a run is working and the new one stops at once, almost free. Otherwise it takes the first valid item of the queue in `state/ceo.md`, ships it with a live readback, logs it, refills the queue from data and writes a short Spanish entry at the top of `state/RESUMEN_FRANK.md`.
- **Interactive CEO session.** One session titled "CEO Dress Like Mommy" does what the routine cannot: giving the 1688 sourcing turns to the category experts, image batches, reviews of new listings, and keeping the queue fed with high-value items. It keeps itself going with a 10-minute loop of its own and holds no lock except the sourcing lock.
- **Relay at half context.** When the interactive session reaches about half of its context, or has run about three hours, it writes its state to `state/ceo.md` (section "Interactive session"), opens a fresh session with the same title and the standard brief below, files it in the team group, stops its own loop and stops working. It never forks or copies the old conversation. Standard brief: "Read `ops/category-team/TEAM.md` and `ops/category-team/state/ceo.md`, then continue the 'Interactive session' work with a 10-minute loop; relay again at half context."
- **Never stop for a relay (owner, 2026-11-26: "trabaja continuamente sin parar").** The app only opens a successor session on the owner's own words, so a relay costs him a click. Make relays rare: the interactive session coordinates and hands every heavy unit (a sourcing round, an image batch, a listing build, a review) to a subagent on the cheaper model, so its own context grows slowly. When a relay is due, write the state, put one line in `state/_OWNER.md` ("abre una sesión nueva: escribe 'CEO, retoma'") and KEEP the 10-minute loop running on small units until the successor exists. Stopping with "nothing is running" is a failure.
- If Frank continues in Codex, the Codex CEO runs the same queue with the same lock and the same relay rule; only one app's heartbeat should be enabled at a time.

## Self-improvement (owner, 2026-11-26: "continual work, recursive self-improvement")

The team improves how it works from its own results, without the owner.

- **Memory.** `state/LESSONS.md` (max 30 lines) is read at the start of every autopilot run and every CEO session. `state/IMPROVEMENTS.md` records each change with its evidence and, later, the observed result.
- **Routine `dlm-self-improve`** (Claude app, every 4 hours, fresh session). It reads the recent runs, the logs and the sales and traffic data; finds the most expensive failure, waste or repeated manual step; makes ONE change (a lesson, a script that replaces repeated reading, a better queue order, or a fix to a helper); and judges earlier changes against what happened: KEPT or REVERTED.
- **Fixed perimeter.** Self-improvement never changes the limits below, owner approvals, permission settings, the activation control or its tests, credentials, or the repo guide. A change to a routine's own instructions is one rule at a time, at most one per week, with the failing cases written down first (repo guide, "Prompt/checklist changes").
- Codex follows the same two files; only one app runs the routine.

## Limits that always apply

- Free organic growth only. No paid ads, spending, purchases or billing changes.
- No customer messaging and no logins without the owner.
- Browser: Chrome profile `test` after verifying the account, or the app's own browser pane. Never the Santo Ruidos profile. One expert at a time on 1688 and on the Chrome profile.
- Dropshipping truth: no stock, warehouse, store, fast-shipping, review or bestseller claims.
- Reversible store operations (listings, collections, product media, theme releases through `main`) are standing-approved in `ops/CEO_MANDATE.md`. Merchant, feed and Pinterest production writes are prepared by the expert and decided by the CEO.
- A permission prompt or denial from the app is final for that action: report it, do not route around it.
- One theme release at a time (incident 2026-11-26: two releases in the same minute pushed older files to the live theme and Shopify wrote them back to `main`). Before `ceo_worktree.py commit`, `sync-theme --apply` or `sync-locales --apply`: if `state/THEME_LOCK` exists and is younger than 15 minutes, wait; else write `<who> <UTC time> <work copy>` into it, commit (it rebases) immediately before syncing, apply, re-run `sync-theme` until 0 differ; if the commit touched `locales/*.json` (its result then carries `locales_changed` and `release_not_done_until`), run `sync-locales --apply`, then `sync-locales` until "locales in sync", because the GitHub sync drops locale JSON (PROB-2026-12-06-GITHUB-SYNC-DROPS-LOCALE-JSON) and the release is not done before that; confirm Shopify's "Update from Shopify" commit left `main` equal to yours, then delete the lock.
- Disk: a `ceo_worktree.py` work copy is about 9.5 GB. Run `ceo_worktree.py finish --name <n>` as soon as its release is verified live; never leave finished work copies behind.

## One card per design in New Arrivals (owner, 2026-12-05)

Owner: "New arrivals no puede mostrar lo mismo 3 veces". When one maker design is listed in several categories (family, mommy and me, daddy and me, couples, siblings), only one version appears in the New Arrivals collection: the family version if there is one, else the first one listed. Every other version carries the product tag `dlm-design-repeat` before activation; the collection rule (price above 0 AND tag not `dlm-design-repeat`) leaves it out. The tagged versions stay active and stay in their own category collections. Calidad checks the tag on any listing that reuses an approved offer. Rule before the change: `state/new-arrivals-ruleset-before-2026-12-05.json`.

## Photo width (CEO, 2026-12-05, final; replaces every earlier message)

- New generated photos may be exported to 1200 px wide by upscaling up to 1.5x (Lanczos, light sharpen). It is optional per upload.
- Photos already in the store are never resized or re-uploaded only for width.
- Width under 1200 px is a note in the review, never a FAIL.
- Calidad looks at an upscaled hero at 100% on mobile: halo, waxy skin or a soft print edge means the native file is uploaded instead.

## Height-to-age labels for offset maker rows (CEO, 2026-12-05)
- A maker row that crosses two bands of the height table is labelled by its midpoint; a midpoint exactly on a band edge takes the lower band (125-135 cm = Child 7-8 Years; 135-145 = 9-10; 115-125 = 5-6; 145-155 = 11-12).
- Two rows in one listing never share a label: stop and ask the CEO.
- The chart keeps the height range on every row.
- Top-row exception (CEO, 2026-12-05): when the midpoint rule would give a row a label that the row below already holds, the upper row takes the next band up (145-155 cm stays "Child 13-14 Years" when 135-145 or 140-150 already holds 11-12). The chart keeps the height range so the shopper can check.
- 10-cm-offset makers (CEO, 2026-12-05, first case red-plaid tops): rows 86-95 / 96-105 / 106-115 / 116-125 are labelled Child 2-3 / 3-4 / 4-5 / 5-6 Years so no two rows share a label; each row keeps its cm range.
- Seasonal hero rule (CEO, 2026-12-05): on winter knit and sweatshirt listings whose hero shows autumn or summer, a winter hero that Calidad passed may replace it without asking the CEO, with a before-order receipt, variant links intact and the swap time sent to Merchant. Exception: the 3 best-selling listings of each category need the CEO's yes first.
- Probation path for new makers (CEO, 2026-12-05): a maker with no orders of ours (UNPROVEN) may have ONE active listing at a time, and only if its 1688 numbers pass the strict gate (5+ years, 48 h fulfilment 97%+, own brand or unbranded). Every other listing from that maker stays DRAFT, activation-ready. The maker turns GOOD after 3 of our orders shipped within 48 h with no incident; then its DRAFTs may activate. One late or failed order during probation puts the maker on WATCH and nothing new activates. Makers already refused or on WATCH (辰承, senda, 红旺博凯) are not eligible.
- Shared browser pane and theme previews (CEO, 2026-12-05): the in-app browser is shared, and a preview-theme cookie left by one session makes every other session read the unpublished theme. After any preview test, leave preview by opening the store with an empty `?preview_theme_id=`. Every "read live" must record `Shopify.theme.role` = `main`; a read on any other role does not count as live.
- Close-up rule (CEO, 2026-12-06): a close-up (fabric/detail crop) must come from a real maker photo already held for that listing; never from a generated image, even a Calidad-passed one. Live close-ups cropped from generated images are re-cropped from the maker reference where one exists, otherwise removed (reversible, receipt). Generated full-body lifestyle photos remain allowed after Calidad PASS.
- January collection rule (CEO, 2026-12-06, drafted by SEO): from Jan 2 to Mar 1, in any collection that is not a summer collection, keep summer listings (swimwear, tropical/Hawaiian/resort/beach sets, sundresses and sleeveless dresses, shorts sets) out of the first 16; order otherwise unchanged; short-sleeve tees are not summer listings on the shirts page or the Valentine page. Exempt: automatic-sort collections, maternity, and collections that are summer by content (fewer than 8 non-summer items to fill the top). The collection's owning expert applies it with a before-order receipt and readback.
- Product page rule (owner, 2026-12-06): nobody adds, moves or repeats anything on the product page template (shipping, delivery, returns, trust or promo lines, buy area, sticky bar) without Frank's explicit yes. Shipping, arrival and returns are shown once, in the purchase-confidence card under Add to cart (db3d81d). Expert time goes first to new listings and new vendors that pass the gates.
- Search fields rule (2026-12-06): Shopify's productUpdate replaces the search title and search description together. Every write to either one sends BOTH, copying the current value of the one that is not changing, then reads both back. A title-only or description-only write blanks the other field and marks its translations outdated (8 listings hit on 2026-12-06).
- Supplier tenure and made-to-order gowns (owner rules, pointer; CEO 2026-12-06): the gate is in `ops/sourcing/CONTINUOUS-EXPANSION-WORKFLOW.md`, checklist item 3 and the gate table: 5+ years on 1688, or 3-4 years ONLY with strict numbers (48 h pickup 97%+, fulfilment 97%+, quality returns 1% or less, disputes about 0, service 4.0+, 500+ orders in 30 days, plus the 24/48 h promise). Item 15 of the same checklist: Western maternity photoshoot gowns may be made to order with a dispatch promise of up to 10 days. A turn does not reject a shop only for being 3-4 years old, or a Western gown only for not being 48 h, without checking those numbers. The probation path above still limits a maker with no orders of ours to one active listing.
- 1688 pace (CEO, 2026-12-06, after a slider at the 7th offer page in a row): pre-screen on the result list first; open at most 4 offer pages per turn, one at a time, about 30 seconds apart. Keyword searches gave 0 new makers in four turns; start from makers (the maker table and the followed-suppliers feed) before keywords.
