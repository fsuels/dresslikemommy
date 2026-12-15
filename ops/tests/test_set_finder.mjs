import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import test from 'node:test';
import finder from '../../assets/dlm-set-finder.js';

const rows = [
  ['Mother 3XL', 'Dress', 'Blue', 3599, 1, 1, 'blue.jpg'],
  ['Father 4XL', 'Shirt', 'Blue', 3399, 2, null],
  ['Child 6-7 Years', 'Dress', 'Blue', 2299, 3, 2],
  ['Child 6-7 Years', 'Shirt', 'Blue', 2399, 4],
  ['Child 12 Years', 'Shirt', 'Red', 2599, 5, 4, 'red.jpg'],
  ['Father 4XL', 'Shirt', 'Red', 3399, 6, null]
];
const styles = finder.stylesFor([{ title: 'Print', image: 'main.jpg', variants: rows }]);
const pick = (size, piece) => ({ size, piece });
const parent = pick('Mother 3XL');
const child = pick('Child 6-7 Years', 'Shirt');
const search = (...people) => finder.matches(styles, people);

test('a whole family needs one print and one colour, across the exact garments', () => {
  assert.equal(styles.length, 2);
  const [result] = search(parent, pick('Father 4XL'), child);
  assert.equal(result.total, 9397);
  assert.equal(result.style.image, 'blue.jpg');
  assert.deepEqual(result.items.map(i => i.id), [1, 2, 4]);
  assert.equal(search(parent, pick('Child 12 Years')).length, 0);
  assert.equal(search(pick('Father 4XL'), pick('Child 12 Years'))[0].style.image, 'red.jpg');
  assert.equal(search(parent, pick('Child 6-7 Years', 'Shorts')).length, 0);
  assert.equal(search(parent, pick('Child 7-8 Years')).length, 0);
});

test('never join two different designs, incomplete groups or corrupt prices', () => {
  const products = [{ variants: [rows[0]] }, { variants: [rows[3], ['Mother 3XL','Dress','Blue',null,9]] }];
  assert.deepEqual(finder.matches(finder.stylesFor(products), [parent, child]), []);
  assert.deepEqual(search(parent), []);
  assert.deepEqual(search(parent, child, pick('')), []);
});

test('twins are two pieces, limited variants respect the available quantity', () => {
  const twin = pick('Child 6-7 Years', 'Dress');
  assert.equal(search(twin, twin)[0].total, 4598);
  assert.equal(search(twin, twin, twin).length, 0);
  assert.equal(search(parent, parent).length, 0);
  assert.equal(search(child, child, child)[0].total, 7197);
});

test('translated option labels stay distinct and a design without a garment axis works', () => {
  const product = { variants: [['Mamá M', '', 'Azul', 3000, 7], ['Niña 4 años', '', 'Azul', 2000, 8]] };
  const [result] = finder.matches(finder.stylesFor([product]), [pick('Mamá M'), pick('Niña 4 años')]);
  assert.equal(result.total, 5000);
  assert.equal(result.style.shade, 'Azul');
});

const read = file => readFileSync(new URL('../../' + file, import.meta.url), 'utf8');
test('all published languages have finder strings and reusable storefront keys', () => {
  const template = read('snippets/dlm-set-finder.liquid');
  const keys = [...template.matchAll(/'([a-z_.]+)' \| t\b/g)].map(match => match[1]);
  assert.ok(keys.length >= 8);
  for (const code of 'ar cs da de el en.default es fi fr he hi it ja ko nl no pl pt-BR ro ru sv'.split(' ')) {
    const locale = JSON.parse(read('locales/' + code + '.json').replace(/^\s*\/\*[\s\S]*?\*\//, ''));
    if (code !== 'en.default') assert.ok(template.includes("when '" + code.split('-')[0] + "'"), code);
    for (const key of keys) {
      const text = key.split('.').reduce((v, k) => v?.[k], locale);
      assert.ok(typeof text === 'string' && text.trim(), code + ' ' + key);
    }
  }
});

test('catalog pages are requested on demand and unavailable options are excluded', () => {
  const source = read('sections/dlm-set-catalog.liquid');
  assert.match(source, /unless choice.available/);
  assert.match(source, /inventory_policy == 'deny'/);
  assert.match(source, /paginate.next.url/);
  assert.match(source, /collection-grid-product-visible/);
  assert.match(read('assets/dlm-set-finder.js'), /finder.addEventListener\('toggle'/);
  assert.doesNotMatch(read('assets/dlm-set-finder.js'), /cart\/add|checkout|innerHTML/);
});

test('the live collection option layouts resolve without English option names', () => {
  const row = (a, b, c) => [[a, b, c, 2699, 111]];
  assert.deepEqual(finder.normalize(row('Shirt', 'Father S', null), '2,16'), row('Father S','Shirt',''));
  assert.deepEqual(finder.normalize(row('Mother M', 'Blue', null), '20,1'), row('Mother M','','Blue'));
  assert.deepEqual(finder.normalize(row('Vest', 'Red', 'Mother M'), '2,2,17'), row('Mother M','Vest','Red'));
  assert.deepEqual(finder.normalize(row('Dress', 'Child 2', 'Pink'), '2,15,2'), row('Child 2','Dress','Pink'));
  assert.deepEqual(finder.normalize(row('Child 2', 'Short', null), '24,3', true), row('Child 2','Short',''));
  assert.deepEqual(finder.normalize(row('Unclear', 'One', null), '2,2'), []);
});

test('the estimated delivery uses the same country and product lead time as the product page', () => {
  const source = read('sections/dlm-set-catalog.liquid');
  assert.match(source, /render 'delivery-estimate-copy', product: product/);
  assert.match(source, /data-delivery="{{ localization.country.name \| escape }}/);
  assert.match(read('assets/dlm-set-finder.js'), /element\('small', style.delivery\)/);
});
