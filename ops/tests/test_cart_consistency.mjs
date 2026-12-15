import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import test from 'node:test';
import vm from 'node:vm';

const read = (file) => readFileSync(new URL('../../' + file, import.meta.url), 'utf8');
const footer = read('sections/main-cart-footer.liquid');

test('the header keeps its native link on /cart and opens the drawer elsewhere', () => {
  for (const fullCart of [true, false]) {
    const listeners = {};
    const attributes = { href: '/it/cart' };
    const link = {
      setAttribute: (key, value) => { attributes[key] = value; },
      addEventListener: (key, listener) => { listeners[key] = listener; },
    };
    const Drawer = vm.runInNewContext(read('assets/cart-drawer.js') + '\nCartDrawer', {
      HTMLElement: class {}, CartItems: class {}, customElements: { define() {} },
      document: {
        querySelector: (selector) => selector === '#cart-icon-bubble' && link,
        getElementById: (id) => id === 'main-cart-items' && fullCart,
      },
    });
    let opened;
    Drawer.prototype.setHeaderCartIconAccessibility.call({ open: (trigger) => { opened = trigger; } });
    if (fullCart) {
      assert.deepEqual(attributes, { href: '/it/cart' });
      assert.deepEqual(listeners, {});
    } else {
      assert.equal(attributes['aria-haspopup'], 'dialog');
      listeners.click({ preventDefault() {} });
      assert.equal(opened, link);
    }
  }
});

test('both cart estimates use the longest production time once instead of the underlying page product', () => {
  for (const source of [footer, read('snippets/cart-drawer.liquid')]) {
    assert.match(source, /assign cob_cart_extra = 0\s+for cob_item in cart.items[\s\S]*?if cob_item_extra > cob_cart_extra\s+assign cob_cart_extra = cob_item_extra\s+endif\s+endfor\s+-%}\s+<p[^>]*>{% render 'delivery-estimate-copy', extra_days: cob_cart_extra %}/);
  }
  const delivery = read('snippets/delivery-estimate-copy.liquid');
  assert.match(delivery, /assign dec_mto_days = extra_days \| default: product\.metafields\.custom\.made_to_order_days\.value \| default: 0/);
  assert.equal(delivery.match(/render 'made-to-order-window', window: dec_window, extra: dec_mto_days/g)?.length, 1);
});

async function applyDiscount(root, failure) {
  const source = footer.match(/class="cart-page__discount-apply[^"]*"[\s\S]*?onclick="([^"]+)"/);
  assert.match(source[0], /data-root="{{ routes\.root_url \| escape }}"/);
  assert.match(source[0], /data-error="{{ 'sections\.cart\.cart_error' \| t \| escape }}"/);
  const input = { value: 'A+B', style: {} };
  const urls = [];
  let error, reloaded = false;
  const button = {
    dataset: { root, label: 'Apply', applied: '[code] OK', invalid: 'Invalid', error: 'Retry' },
    closest: () => ({ querySelector: (selector) => selector === 'span' ? {} : null }),
    parentNode: { after: (element) => { error = element.textContent; } },
  };
  vm.runInNewContext('(function() {' + source[1] + '}).call(button)', {
    button,
    document: { getElementById: () => input, createElement: () => ({ setAttribute() {} }) },
    location: { reload: () => { reloaded = true; } },
    fetch: async (url) => {
      urls.push(url);
      if (failure === 'network') throw new Error('offline');
      return {
        ok: urls.length !== failure,
        json: async () => ({ discount_codes: [{ code: 'a+b', applicable: failure !== 'invalid' }] }),
      };
    },
  });
  await new Promise(setImmediate);
  assert.equal(button.disabled, false);
  assert.equal(button.textContent, button.dataset.label);
  return { urls, error, reloaded };
}

test('discount requests preserve the active storefront root and reload only for an applicable code', async () => {
  for (const root of ['/', '/it', '/ro/', '/ro-ro']) {
    const prefix = root.replace(/\/$/, '');
    assert.deepEqual(await applyDiscount(root), {
      urls: [prefix + '/discount/A%2BB', prefix + '/cart.js'], error: undefined, reloaded: true,
    });
  }
  assert.equal((await applyDiscount('/it', 'invalid')).error, 'Invalid');
});

test('discount request failures show the retry message instead of rejecting the code', async () => {
  for (const failure of ['network', 1, 2]) {
    const result = await applyDiscount('/ro', failure);
    assert.equal(result.error, 'Retry');
    assert.equal(result.reloaded, false);
  }
});
