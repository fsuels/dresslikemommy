# WebKit / iOS Safari review of today's theme commits (2026-11-27)

Type: static code review only (git diffs on `origin/main`). No storefront, CDN or browser request was made. Nothing in the theme was changed.

Scope: `git log origin/main --since='2026-11-27T00:00:00Z' -- assets sections snippets layout`, minus "Update from Shopify" exports (66 commits). Every diff touching `assets/*.js`, `assets/*.css`, `sections/*.liquid`, `snippets/*.liquid` or `layout/theme.liquid` was read, with the deepest reading on the files named in the brief.

## Verdict

**Found something that could stop add-to-cart on iPhone: NO.**

No commit today touches `assets/global.js` (VariantSelects, `toggleAddButton`, SliderComponent) or `assets/product-form.js`. The last change to either was c9ad7ab on 2026-09-28. Every JS file changed today passes `node --check`:

- media-gallery.js
- cart.js
- cart-sticky-checkout.js
- product-desktop-ux-20260513-ruler-sync.js
- dlm-family-builder.js
- dlm-holiday-order-by.js
- auto-localization.js

None of them uses syntax or APIs that are missing on iOS 15. I checked for regex lookbehind, named groups, `scrollend`, `structuredClone`, `.at()`, `toSorted`, `Object.groupBy`, `checkVisibility`, class static blocks, logical assignment, `replaceAll` and private fields.

The code does use optional chaining and optional call, `?.()`, which work from iOS 13.4. Destructuring assignment and lookahead regexes work on every iOS version in scope.

Two things remain open:

- The gallery change can move the Add to cart button while the shopper swipes photos (finding 1). That can cost taps, but it does not disable the button.
- The zero add-to-cart count since 09:00Z cannot be explained from code. Check the 5 items at the end on a real iPhone, and check the analytics pipeline itself (for example, whether `add_to_cart` events stopped for desktop Chrome sessions too).

## Findings

### 1. Mobile gallery height changes while the shopper swipes, so the size picker and Add to cart move up and down
- **Severity:** visible defect. It does not block purchase.
- **Commits:** 6d69186, 06dfe4d. Live about 09:06Z, which matches the start of the zero-ATC window.
- **Code:** `assets/media-gallery.js:75-86`, `:178-179`, `:189`, `:206-250`. The handler is `slider.addEventListener('scroll', this.fitVisibleSlide, {passive:true})`, debounced at 100 ms, and it then calls `viewer.style.setProperty('--dlm-mobile-gallery-ratio', ratio)`. The ratio is used in `sections/main-product.liquid:143` (`aspect-ratio: var(--dlm-mobile-gallery-ratio, …)`), with `transition: aspect-ratio 0.2s` at `:157-165`.
- **Why it matters on WebKit:** on products whose photos differ in shape (about 50, per the commit message), each swipe can change the gallery height by up to about 300 px. The variant picker and Add to cart below it move by the same amount.
  - iOS momentum scrolling fires `scroll` late, and the scroll-snap container re-snaps after the layout changes. The resize can therefore land just after the finger lifts, when the shopper is reaching for a size button, which risks mis-taps or "nothing happened".
  - Safari may not animate `aspect-ratio`, so the jump can be instant instead of a 0.2 s ease. That is cosmetic.
  - `aspect-ratio` itself needs iOS 15+.
  - Chromium testing on a desktop emulator does not reproduce momentum or re-snap timing.
- **Exceptions checked:** `setActiveMedia()` is called by `global.js:1811` (`updateMedia`) before `toggleAddButton` (`global.js:1850`). Any throw there would leave Add to cart disabled after a colour or size change.
  - The new calls `syncSliderOrder()` → `viewer.resetPages()` and `fitActiveRatio()` are all null-guarded.
  - `resetPages()` → `initPages()` → `update()` returns early for the looping gallery (`global.js:974`).
  - `slideChanged` listeners run inside `dispatchEvent`, which does not pass their errors back to the caller.
  - No new throw path was found.
- **Shoppers affected:** mobile shoppers on mixed-shape products who swipe the photos before choosing a size.
- **Minimal fix (if the iPhone check shows the jump):** only resize on deliberate changes. Drop the `scroll` listener at `:75-86` and keep `fitActiveRatio` inside `setActiveMedia` (colour change). Alternatively, revert 6d69186 and 06dfe4d's JS and keep the Liquid first-paint reserve.

### 2. `?variant=` links: the preloaded photo is not the photo shown first
- **Severity:** not an issue for purchase. Performance only.
- **Code:** `layout/theme.liquid:120-136` (preload uses `product.featured_media`) versus `sections/main-product.liquid:42-45` (06dfe4d reserves and shows the variant's featured photo first).
- **Why:** on Google or Pinterest colour links, the phone preloads the default photo and then downloads the variant photo, which slows LCP.
  - Older Safari versions may ignore `imagesrcset` on `<link rel=preload>` and fetch the 1946 px `href`. That is not verified here, so treat it as a test item.
  - ccb0547 (sizes `100vw`) is correct for one mobile column.
- **Minimal fix:** in theme.liquid, use `product.selected_variant.featured_media` for the preload when it is present.

### 3. Cart page sticky "Check out" bar (0b7841e)
- **Severity:** not an issue, but worth a test.
- **Code:** `assets/component-cart.css:637-705`, `assets/cart-sticky-checkout.js:1-37`, `sections/main-cart-footer.liquid:292-303`.
- **On WebKit:**
  - The bar is now visible from first paint without JS. If the script fails, shoppers get an extra working Check out button. It submits `form="cart"` with `name="checkout"`, which Safari supports.
  - The bottom padding uses `body:has(...)`, which needs iOS 15.4+. On iOS 15.0-15.3 the padding is missing and the bar overlaps the bottom of the page footer. That is cosmetic: the IntersectionObserver hides the bar while the main `#checkout` is in view, so the main button is never covered.
  - `env(safe-area-inset-bottom, 0px)` has a correct fallback.
  - The bar sits inside `.cart__footer.isolate` (`position:relative; z-index:0`). Positioned page elements later in the DOM, such as the site footer, a chat widget or a cookie banner, can paint over it near the bottom of the page. This is the same in Chromium.
- **Fix:** none needed for purchase. Check on an iPhone that the bar is tappable at the very bottom of /cart.

### 4. Cart error and undo text (c4f346e, 72c00d7)
- **Severity:** not an issue.
- **Code:** `assets/cart.js:15-23`, `:249-287`, `:363-370`, `:265-271`; `layout/theme.liquid` `window.cartStrings` (`itemRemoved`/`undo` use `| json`, which is valid JS).
- **Details:**
  - The regexes `/translation missing/i` and `/^en\b/i` work on all iOS versions.
  - 72c00d7 removes an existing throw on the /cart page when the last item is removed.
  - The new top-level `const cartString` and `cartIsEnglish` names collide with nothing else in `assets/`, `layout/`, `sections/` or `snippets/`.
  - cart.js is included twice: by `sections/main-cart-items.liquid:24` and by `snippets/cart-drawer.liquid:108`. That was already true before today. The first copy runs; behaviour is unchanged by today's edit.
- **Shoppers affected:** non-English storefronts now see Shopify's localized error text. English is unchanged.

### 5. Money formatting in the PDP family builder (300f13d)
- **Severity:** not an issue for purchase.
- **Code:** `assets/product-desktop-ux-20260513-ruler-sync.js:345-385` (`parseMoneyFormat` and `formatMoney`), `:2394-2400`, `:3913`, `:3955`.
- **Details:**
  - It uses only ES5 code, `String.match` and lookahead `\B(?=(\d{3})+(?!\d))`, all safe on old WebKit and Android WebView.
  - It returns `null` when parsing fails, and the caller then falls back to Intl. Only display labels use it ("ready" chip, sticky total); the cart line price and the form data do not.
  - `price_text` comes from `snippets/product-desktop-ux.liquid:210` with `| json`, which is valid JSON for any title or price.
  - The desktop sticky price (`product-desktop-ux.liquid:228-232`) uses `dlm_currency_code_flag`, captured in that same snippet at `:187`.
- **Risk:** for US shoppers in USD the format becomes `$55.00`, the same as before.

### 6. Product-card prices (8b42c61, 24c6f2f, 6ce188c)
- **Severity:** cosmetic, collection cards only.
- **Code:** `snippets/dlm-card-price.liquid:29-91`, `snippets/dlm-price-groups.liquid:56-70`, `assets/component-card.css:811-818`, `snippets/dlm-show-currency-code.liquid:29-33`.
- **Details:**
  - The output is valid HTML. The amounts path echoes `cents|cents`, and nothing changes unless `.size == 2`.
  - Not on the product form, and the PDP price markup is untouched.
  - On narrow cards, the struck price with currency code (CA, GB, AU) can wrap to a second line. That is cosmetic.
  - `overflow-wrap: anywhere` (9aa0b7d, 0b7841e) needs iOS 15.4+. Before that it is ignored, so a long word could overflow. That is also cosmetic.

### 7. Homepage and featured collection (833b49b, 892d6ee, 95bb776, 4b938a8)
- **Severity:** not an issue for US shoppers.
- **Code:** `sections/featured-collection.liquid` (new `unless row_hidden` wrapper), `sections/category-icons.liquid` (tile passes), `sections/hero-banner.liquid`, `sections/curated-product-grid.liquid`, `snippets/dlm-southern-summer.liquid`, `snippets/dlm-mega-panel.liquid`, `snippets/header-drawer.liquid`.
- **Details:**
  - These are Liquid-only. There is no inline JS, and the tags balance.
  - The southern-summer branches render only for AU or NZ shoppers.
  - The `all_products[handle]` lookups are guarded with `!= blank` or `.available`.
  - The mom-and-daughter row heading is `| t` text.

### 8. `layout/theme.liquid` (ccb0547, 8e279a8, d7b78fd/meta-tags, fcdcedd, 3760ced, 0464623)
- **Severity:** not an issue.
- **Details:**
  - The title and og:title use `| t` inside `<title>` and `content="…"`, which `meta-tags.liquid` escapes as before.
  - `dir="rtl"` and `dlm-rtl.css` apply only to ar and he.
  - The canonical change applies only to the `dresses` collection.
  - Nothing touches scripts, the product form or the cart form.

## What I checked and found clean
- JS syntax for every changed JS file (`node --check`).
- A scan for post-iOS-15 APIs and syntax in those files: none found.
- Load order: media-gallery.js loads after global.js (both `defer`; global.js is in `<head>` at `theme.liquid:349`), so `debounce` and the `slider-component` methods exist when used.
- Null paths for:
  - a product with one photo (`hasMixedRatios` returns false, so nothing new runs)
  - no media
  - a video slide
  - a variant without its own photo (`setActiveMedia` is not called)
  - an empty cart
  - the /cart page without the drawer
- Inline JSON and JS emitted from Liquid: every new value goes through `| json` or `| escape`.
- The product form, the variant picker, the Add to cart disabled state and the PDP price markup: no diff touches them.

## 5 manual checks with an iPhone (about 2 minutes, Safari, US)
1. Open a product whose photos differ in shape, swipe through 3 photos, then tap a size and **Add to cart**. Check that the cart drawer opens or the count increases, and that the page does not jump under your finger.
2. On the same product, change **colour**, then size. Check that the Add to cart button becomes active again (not greyed out) and that the price next to it updates.
3. Open a product from a colour link (any product URL with `?variant=` from Google Shopping or Pinterest). Check that the photo shown matches the colour, then add to cart.
4. Go to **/cart** and scroll to the very bottom. Check that the sticky **Check out** bar is visible and tappable, and that it opens checkout.
5. In the cart, change a quantity and remove an item. Check that the total updates, that "Item removed / Undo" appears, and that Undo restores the line.

## Follow-up applied (2026-11-27 ~13:24Z), commit 41912f7
- **Finding 3 (cart bar on iOS 15.0-15.3):** `sections/main-cart-footer.liquid` now prints, next to the bar, `@supports not selector(:has(*)) { @media (max-width: 749px) { body { padding-bottom: calc(8rem + env(safe-area-inset-bottom, 0px)); } .cart-undo-toast { bottom: calc(9rem + env(safe-area-inset-bottom, 0px)); } } }`. Same values as the `body:has(...)` rules; browsers with `:has()` are unchanged (Chrome copy test: body padding 80px from the :has rule, fallback inactive; the CSSOM shows the @supports rule parsed as written). The bar's own `env(safe-area-inset-bottom, 0px)` padding was already in place.
- **Finding 2 (?variant= preload):** `layout/theme.liquid` preload uses `product.selected_variant.featured_media` when set, the same photo `product-media-gallery` puts first. Copy and live, nordic-yoke Gray, 375 px: preload = gallery first photo = `...-gray.jpg`, one large download (width 823); the product's first photo is no longer fetched large.
- Gallery height logic untouched. Tested on the copy "gallery-test 2026-11-27" (equalised first), 6 loads 15 s apart; left preview (`role main`), cart emptied. Release: commit, 90 s, list (2), apply (2), re-check 0; export fbf60b1 keeps both files.
- Not verifiable here: a real iOS 15.0-15.3 device.
