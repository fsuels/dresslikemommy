# Owner packet: add two GA4 funnel events (view_cart, add_shipping_info)

Status: PROPOSED, needs owner yes (GA4/Shopify customer-events production write is gated in AGENTS.md).
Prepared 2026-12-05 by Experto SEO (read-only work only; nothing written).

## Why
- US, last 30 days (ShopifyQL sessions): 252 cart sessions, 91 reached checkout, 40 orders.
  Mobile 180 carts -> 51 checkouts (28%); desktop 69 -> 35 (51%).
  Mobile Google-search visitors landing on a product page: 91 carts -> 13 checkouts -> 4 orders;
  mobile direct product landers: 31 -> 14 -> 10. The leak is Google-search mobile shoppers before checkout.
- Inside checkout: 51 lost, only 11 left an email and address (abandoned-checkout records), so about 40 leave the first checkout screen.
- We cannot see the cart step or the shipping step, so we cannot tell low intent from friction.

## What GA4 receives today (property 330266838, last 30 days, read 2026-12-05)
add_to_cart 2,012 · begin_checkout 188 · add_payment_info 61 (33 users) · purchase 66 (64 users).
Missing: view_cart, add_shipping_info. add_payment_info fires for fewer users than purchase, so express wallets skip it and it cannot split the checkout steps on its own.

## Exact change
One new, separate Shopify Customer Events custom pixel (Settings > Customer events > Add custom pixel), named "DLM funnel steps (view_cart, add_shipping_info)".
- `cart_viewed` -> GA4 `view_cart` (currency, value, items)
- `checkout_shipping_info_submitted` -> GA4 `add_shipping_info` (currency, value, items)
Same Measurement Protocol beacon transport, consent gate and client/session-ID handling as the existing GA4 template (pixels/ga4-custom-pixel.js), copied rather than edited.
It adds events only. It does not touch page_view, add_to_cart, begin_checkout, purchase, refunds, the Google & YouTube app, or any Google Ads conversion. No key event is marked; no spend.

## Verification
GA4 Realtime shows view_cart after opening /cart and add_shipping_info after a shipping step on a test checkout (no order placed); purchase counts are unchanged the next day.

## Rollback
Disconnect or delete that one custom pixel. Nothing else changes.

## Recommendation
Yes. It is free, adds two events and is fully reversible. With 14 days of data (by 2026-12-19) we can say whether mobile Google shoppers leave at the cart or the shipping step, and pick one fix with evidence.
