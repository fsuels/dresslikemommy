# Collection intro on mobile (2026-11-29), commit c00a278

## Why it was hidden
On phones (`max-width: 767px`) two CSS files hide every child of `.collection-hero__text-wrapper` except the H1, with `display: none !important`:
- `assets/theme-inline-head-static-03.css:162-165` (`#MainContent ... > :not(.collection-hero__title)`)
- `assets/theme-inline-body-static-07.css:8-11`

The intro is one of those children. History:
- Feb 27 (7812709): the whole mobile hero was hidden ("the active pill already shows the name").
- Sep 15 (72e6bc4): the H1 came back, with the comment "Show the existing heading; keep the compact mobile banner". The intro stayed hidden. The worklog for that change (TA06-MOBILE-H1-CRITICAL-PLACEMENT, CLS/first-paint work) is about the heading only.

No owner request to hide the intro was found in the commits, comments, worklog, DECISIONES_FRANK.md, _OWNER.md, VISION.md or TEAM.md. So I treated it as a side effect, not a decision.

## Change
- `sections/main-collection-banner.liquid`:
  - The intro div gets an id.
  - After it comes `<button type="button" class="dlm-intro-toggle" aria-controls aria-expanded>` with the existing keys `products.facets.show_more` / `show_less`. Both exist in all 35 locale files, so no new keys were needed.
  - The button is rendered only when the intro has 80 or more characters. A 12-line inline script hides it when the text fits or on desktop, and toggles `.is-expanded`, `aria-expanded` and the label.
- `assets/component-collection-hero.css`, mobile only (`max-width: 767px`):
  - The intro shows with `display: -webkit-box !important`, `-webkit-line-clamp: 2` and `overflow: hidden`, at 1.35rem / 1.45. The full text and links stay in the HTML.
  - Expanded: `display: block`.
  - The button is a small underlined text link.
  - Specificity (1,2,1) plus `!important` beats the two hide rules for these two elements only. Every other hero child stays hidden as before.
  - Desktop: the button has `display: none`, and the intro is untouched.
- Not touched: `collection-seo-fallback` (another agent's lane) and the order-by line.

## Copy test ("gallery-test 2026-11-27", synced first, then only these 2 files differed; id and role UNPUBLISHED)
9 loads, 15 s apart, plus 2 section-only HTML requests, no stray photo requests.
- Mobile 375:
  - /collections/sweaters (167 chars, 1 link): intro 2 lines, 39 px. Button "Show more" 22 px; H1-to-button block **69 px**. Tapping it gives 78 px of text, "Show less" and aria-expanded=true. First product card at y 507 (was about 450 with the intro hidden). 0 layout shifts.
  - /es: "Mostrar más", 69 px.
  - /ar: rtl, centred, "عرض المزيد", 69 px.
  - /collections/couples (1,031 chars, 3 links, 2 paragraphs): clamped to 2 lines, 69 px.
  - /collections/all: 151 chars, clamped.
  - No horizontal overflow anywhere.
- Desktop 1024, /ar/collections/couples: the copy and the live main theme measure the same (intro 700x439 at y 250, first card y 992, 18 px font), and the button is hidden. Desktop is unchanged.
- No real "short" or "no intro" collection was found. The theme fallback gives every collection an intro, even a non-existent handle ("Browse  with …", a separate pre-existing issue). The blank-intro path renders nothing (Liquid `if != blank`). Intros under 80 characters get no button.

Left preview with `/?preview_theme_id=`; role main confirmed.

## Release
- Lock 08:20Z; commit c00a278 (rebased; no upstream change to these files).
- Wait 90 s, then read-only list: 2 differ. Applied 2, re-check 0.
- Export 04da204 keeps both files. Lock released 08:24Z.
- Live check, /es/collections/sweaters on mobile: "Mostrar más", 69 px block.

Rollback: `git revert c00a278` via ceo_worktree, then sync-theme.

# Follow-up, Quality V147/V148 (V149 notes): c119192 (2026-11-29 ~09:04Z)
1. **Ellipsis and button when the intro fits in 2 lines.** The script now measures real overflow: the clamped height first, then the natural height with the new `.is-fit` state (no clamp, display block). If the natural height is no more than the clamped height + 2 px, `.is-fit` stays and the button stays hidden. Otherwise the clamp and the button return. The check reruns on load, on `document.fonts.ready`, on width change (debounced 150 ms) and on the media-query change. Desktop removes `.is-fit` and hides the button, as before.
2. **Clipped ellipsis (EN christmas outfits, "kids..").** On mobile the clamp now adds standard `line-clamp: 2` beside `-webkit-line-clamp`, `text-wrap: wrap` (the desktop `pretty` wrapping pushed the ellipsis out) and `padding-inline: 0.6rem`, so centred lines leave room for the ellipsis. There is no fixed height: the clamp still cuts by lines.
- "…." after a sentence-ending full stop now shows only when more text really follows (e.g. /ar sweaters: scrollHeight 65 against 39).
- Copy test, 5 loads 15 s apart:
  - /cs matching-family-christmas-outfits: `is-fit`, no clamp, no ellipsis, button hidden, 39 px.
  - / matching-family-christmas-outfits: "…matching sweaters, pajamas and sweatshirts for…" with a clean ellipsis and "Show more"; block 69 px.
  - /ar sweaters: rtl, clamped, "عرض المزيد", block 69 px.
  - No overflow. Left preview; role main.
- Release: commit, 90 s, list (2 differ), apply (2), re-check 0. Export 451f53f keeps both files. Live /cs: `is-fit`, button hidden.
