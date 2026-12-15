// All selections must exist in the SAME design and shade. Keep Shopify labels
// intact. A child age band is not interchangeable with an overlapping band.
(function () {
  'use strict';

  // The four current layouts use a single size axis with 13+ choices. Prefer
  // all labels (including unavailable sizes) when identifying that axis.
  function normalize(rows, axes, legacyPieces) {
    const counts = axes.split(',').map(Number);
    if (counts.length < 2 || counts.length > 3) return [];
    const sizes = counts.map((n, i) => Math.max(n || 0, new Set(rows.map(row => row[i])).size));
    const sizeAt = sizes.findIndex(n => n >= 8);
    if (sizeAt < 0 || sizes.filter(n => n >= 8).length !== 1) return [];
    if (sizeAt === 0 && counts.length !== 2) return [];
    return rows.map(row => {
      const piece = sizeAt ? row[0] : (legacyPieces ? row[1] : '');
      const shade = sizeAt ? (counts.length === 3 ? row[3 - sizeAt] : '') : (legacyPieces ? '' : row[1]);
      return [row[sizeAt], piece, shade, ...row.slice(3)];
    });
  }

  function stylesFor(products) {
    const styles = [];
    for (const product of products) {
      const shades = new Map();
      for (const [size, piece, shade, price, id, limit, image] of product.variants) {
        if (!size || !Number.isSafeInteger(price) || price <= 0 || !Number.isSafeInteger(id)) continue;
        if (!shades.has(shade)) shades.set(shade, []);
        shades.get(shade).push({ size, piece, price, id, limit, image });
      }
      for (const [shade, variants] of shades) {
        const image = variants.find(v => v.image)?.image || product.image;
        styles.push({ ...product, shade, variants, image });
      }
    }
    return styles;
  }

  function matches(styles, people) {
    if (people.length < 2 || people.some(person => !person.size)) return [];
    const results = [];
    for (const style of styles) {
      const items = people.map(person => style.variants.find(v =>
        v.size === person.size && (!person.piece || v.piece === person.piece)));
      const quantities = new Map();
      if (items.every(item => {
        if (!item) return false;
        const count = (quantities.get(item.id) || 0) + 1;
        quantities.set(item.id, count);
        return item.limit == null || count <= item.limit;
      })) {
        results.push({ style, items, total: items.reduce((sum, v) => sum + v.price, 0) });
      }
    }
    return results;
  }

  if (typeof module !== 'undefined' && module.exports) module.exports = { normalize, stylesFor, matches };
  if (typeof document === 'undefined') return;

  const finder = document.getElementById('family-size-finder');
  if (!finder) return;
  const labels = finder.dataset;
  const status = finder.querySelector('[role=status]');
  const rows = finder.querySelector('[data-rows]');
  const results = finder.querySelector('[data-results]');
  const add = finder.querySelector('[data-add]');
  const more = finder.querySelector('[data-more]');
  const reset = finder.querySelector('[data-reset]');
  const loading = status.textContent;
  const batch = 6;
  let state = 'idle';

  function element(tag, text) {
    const node = document.createElement(tag);
    if (text) node.textContent = text;
    return node;
  }

  function mount(styles, currency) {
    const locale = document.documentElement.lang || 'en';
    const money = new Intl.NumberFormat(locale, { style: 'currency', currency, currencyDisplay: 'code' });
    const compare = new Intl.Collator(locale, { numeric: true }).compare;
    const pieces = new Map();
    for (const style of styles) {
      for (const v of style.variants) {
        if (!pieces.has(v.size)) pieces.set(v.size, new Set());
        if (v.piece) pieces.get(v.size).add(v.piece);
      }
    }
    const sizes = [...pieces.keys()].sort(compare);
    let found = [];

    function showNext() {
      const index = results.children.length;
      for (const { style, items, total } of found.slice(index, index + batch)) {
        const link = element('a');
        const url = new URL(style.href, location.origin);
        url.searchParams.set('variant', items[0].id);
        link.href = url.href;
        const photo = element('img');
        photo.loading = 'lazy';
        photo.src = style.image;
        photo.alt = '';
        const body = element('div');
        body.append(element('strong', [style.title, style.shade].filter(Boolean).join(' · ')));
        for (const item of items) {
          body.append(element('span', [item.size, item.piece].filter(Boolean).join(' · ')));
        }
        body.append(element('b', money.format(total / 100)), element('small', labels.total));
        if (style.delivery) body.append(element('small', style.delivery));
        body.append(element('u', labels.link));
        link.append(photo, body);
        results.append(link);
      }
      more.hidden = results.children.length >= found.length;
    }

    function update() {
      const people = Array.from(rows.children, (row, i) => {
        const [size, piece] = row.querySelectorAll('select');
        size.setAttribute('aria-label', labels.size + ' ' + (i + 1));
        piece.setAttribute('aria-label', labels.piece + ' ' + (i + 1));
        const remove = row.querySelector('button');
        remove.hidden = rows.children.length <= 2;
        remove.setAttribute('aria-label', labels.remove.replace('[size]', size.value || String(i + 1)));
        return { size: size.value, piece: piece.value };
      });
      // Narrow only empty rows. Never change a selection on the shopper's behalf.
      const chosen = people.filter(person => person.size);
      const compatible = new Set();
      if (chosen.length && chosen.length < people.length) {
        for (const style of styles) {
          if (chosen.every(person => style.variants.some(v =>
            v.size === person.size && (!person.piece || v.piece === person.piece)))) {
            for (const v of style.variants) compatible.add(v.size);
          }
        }
      }
      for (const row of rows.children) {
        const size = row.querySelector('select');
        for (const option of size.options) {
          option.hidden = Boolean(!size.value && option.value && compatible.size && !compatible.has(option.value));
        }
      }
      add.disabled = people.some(person => !person.size);
      add.hidden = people.length >= 20;
      found = matches(styles, people);
      results.replaceChildren();
      status.textContent = add.disabled ? '' : (found.length ? labels.styles + ' (' + found.length + ')' : labels.empty);
      showNext();
    }

    function newRow() {
      const row = element('div');
      const size = element('select');
      const piece = element('select');
      const remove = element('button', '×');
      remove.type = 'button';
      size.add(new Option(labels.size, ''));
      for (const label of sizes) size.add(new Option(label, label));
      piece.hidden = true;
      size.addEventListener('change', () => {
        piece.replaceChildren(new Option(labels.piece + ' —', ''));
        for (const label of pieces.get(size.value) || []) piece.add(new Option(label, label));
        piece.hidden = piece.length <= 1;
        update();
      });
      piece.addEventListener('change', update);
      remove.addEventListener('click', () => {
        row.remove();
        update();
        rows.lastElementChild.querySelector('select').focus();
      });
      row.append(size, piece, remove);
      rows.append(row);
      return size;
    }

    function start() {
      rows.replaceChildren();
      const first = newRow();
      newRow();
      update();
      return first;
    }

    add.addEventListener('click', () => {
      const size = newRow();
      update();
      size.focus();
    });
    more.addEventListener('click', () => {
      const index = results.children.length;
      showNext();
      results.children[index]?.focus();
    });
    reset.addEventListener('click', () => start().focus());
    start();
    add.parentElement.hidden = false;
  }

  finder.addEventListener('toggle', async () => {
    if (!finder.open || state !== 'idle') return;
    state = 'loading';
    status.textContent = loading;
    try {
      const products = [];
      const pages = new Set();
      let url = new URL(labels.source, location.origin);
      let currency;
      while (url) {
        url.searchParams.set('section_id', 'dlm-set-catalog');
        if (pages.has(url.href) || url.origin !== location.origin) throw new Error();
        pages.add(url.href);
        const options = typeof AbortSignal !== 'undefined' && AbortSignal.timeout
          ? { signal: AbortSignal.timeout(12000) } : {};
        const response = await fetch(url.href, options);
        if (!response.ok) throw new Error();
        const parsed = new DOMParser().parseFromString(await response.text(), 'text/html');
        const catalog = parsed.querySelector('template[data-set-catalog]');
        if (!catalog || (currency && currency !== catalog.dataset.currency)) throw new Error();
        currency = catalog.dataset.currency;
        for (const a of catalog.content.querySelectorAll('a')) {
          products.push({
            href: a.getAttribute('href'), title: a.textContent, image: a.dataset.image, delivery: a.dataset.delivery,
            variants: normalize(JSON.parse(a.dataset.variants), a.dataset.axes, a.hasAttribute('data-legacy-pieces'))
          });
        }
        url = catalog.dataset.next ? new URL(catalog.dataset.next, url) : null;
      }
      const styles = stylesFor(products);
      if (!styles.length) throw new Error();
      mount(styles, currency);
      state = 'ready';
    } catch {
      state = 'idle';
      status.textContent = labels.error;
    }
  });
  finder.hidden = false;
  if (location.hash === '#' + finder.id) {
    finder.open = true;
    finder.scrollIntoView({ block: 'start' });
  }
})();
