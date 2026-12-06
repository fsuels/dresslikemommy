"""Run from the repo root: python3 dresslikemommy-growth-2026/02_AUDIT_PACKETS/2026-12-05-family-matching-night-queue/dec26_batch_part39.py dry|apply
26 Dec batch (CEO-approved 2026-12-06): covers + collection orders. Usage: dry | apply
apply refuses before 2026-12-26 UTC. Writes plan.json (dry) / receipt.json (apply)."""
import sys, json, time
sys.path.insert(0, 'dresslikemommy-growth-2026/02_AUDIT_PACKETS/2026-09-26-christmas-pajama-line/tools/ai_images')
sys.path.append('/Users/fsuels/Projects/dresslikemommy/dresslikemommy-growth-2026/02_AUDIT_PACKETS/2026-09-26-christmas-pajama-line/tools/ai_images')
import attach_images as A
D = 'dresslikemommy-growth-2026/02_AUDIT_PACKETS/2026-12-05-family-matching-night-queue/dec26_out_'
P28_PATH = 'dresslikemommy-growth-2026/02_AUDIT_PACKETS/2026-12-05-family-matching-night-queue/dec26_collection_orders_part28.json'
MODE = sys.argv[1]
if MODE == 'apply' and time.gmtime()[:3] < (2026, 12, 26):
    sys.exit('refused: apply only on/after 2026-12-26 UTC')

def gql(q, v=None):
    for i in range(12):
        try: return A.gql(q, v)
        except Exception as e:
            if 'THROTTLED' in str(e): time.sleep(4 + 3 * i); continue
            raise

P28 = json.load(open(P28_PATH))
APPROVED12 = {  # part 38, CEO approved 2026-12-06
 'family-sweaters': ['nordic-yoke-family-matching-sweaters','sky-blue-stripe-family-matching-sweatshirts','red-heart-family-matching-sweaters','nordic-half-zip-family-matching-sweaters','little-heart-family-matching-sweatshirts','christmas-reindeer-family-matching-sweaters','reindeer-row-family-matching-sweaters','family-matching-red-cable-knit-cardigans-elegant-heart-button-design','together-heart-family-matching-sweaters','vintage-argyle-family-matching-sweaters','nordic-reindeer-family-matching-sweaters','cable-horse-family-matching-tops'],
 'matching-outfits': ['nordic-yoke-family-matching-sweaters','little-heart-family-matching-sweatshirts','scribble-heart-family-matching-sweatshirts','red-heart-family-matching-sweaters','sky-blue-stripe-family-matching-sweatshirts','together-heart-family-matching-sweaters','double-heart-family-matching-sweatshirts','christmas-reindeer-family-matching-sweaters','cream-heart-mommy-and-me-cardigans','nordic-half-zip-family-matching-sweaters','reindeer-row-family-matching-sweaters','vintage-argyle-family-matching-sweaters'],
}
COVERS = ['christmas-reindeer-family-matching-sweaters','nordic-reindeer-family-matching-sweaters','jingle-bells-santa-family-matching-sweaters','santa-and-friends-family-matching-sweatshirts','doodle-christmas-tree-family-matching-sweatshirts','santa-tree-delivery-family-matching-sweaters','nordic-half-zip-family-matching-sweaters']
RELINK_OK = {'santa-tree-delivery-family-matching-sweaters','nordic-half-zip-family-matching-sweaters'}

def read_coll(h):
    out, cur = [], None
    while True:
        r = gql('query($h:String!,$c:String){collectionByHandle(handle:$h){id sortOrder products(first:250,after:$c,sortKey:COLLECTION_DEFAULT){pageInfo{hasNextPage endCursor} nodes{id handle status totalInventory variants(first:100){nodes{availableForSale}}}}}}', {'h': h, 'c': cur})['collectionByHandle']
        out += r['products']['nodes']
        if not r['products']['pageInfo']['hasNextPage']: return r['id'], r['sortOrder'], out
        cur = r['products']['pageInfo']['endCursor']

def sellable(n): return n['status'] == 'ACTIVE' and any(v['availableForSale'] for v in n['variants']['nodes'])

plan = {'mode': MODE, 'read_at': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), 'collections': {}, 'covers': {}}
ok = True
for h in ['family-sweaters', 'matching-outfits', 'family-tops', 'fall-winter', 'matching-family-sweatshirts']:
    cid, so, nodes = read_coll(h)
    hs = [n['handle'] for n in nodes]; by = {n['handle']: n for n in nodes}
    if h in APPROVED12:
        seq = [x for x in APPROVED12[h] if x in by]
        rest = [x for x in (P28[h]['proposed'] if h in P28 else hs[:24]) if x in by and x not in seq]
        want = seq + rest
    else:
        want = [x for x in P28[h]['proposed'] if x in by]
    # stock rule (part 49): unsellable-on-the-day listings are not placed at all; they keep their
    # current slot (sold-out rows were moved to last on 2026-12-06 and must stay there)
    held = [x for x in want if not sellable(by[x])]
    want = [x for x in want if x not in held]
    slots = sorted(hs.index(x) for x in want)
    final = list(hs)
    for s, x in zip(slots, want): final[s] = x
    moves = [{'id': by[x]['id'], 'newPosition': str(i)} for i, x in enumerate(final) if hs[i] != x]
    plan['collections'][h] = {'id': cid, 'sortOrder': so, 'size': len(hs), 'block_slots': [slots[0], slots[-1]] if slots else None,
        'moves': len(moves), 'held_unsellable': held, 'top12_after': final[:12], 'before_top24': hs[:24], 'move_list': moves}
    if so != 'MANUAL': ok = False; plan['collections'][h]['error'] = 'not MANUAL'
    if sorted(final) != sorted(hs): ok = False; plan['collections'][h]['error'] = 'set changed'
    print(f"{h}: {so} size={len(hs)} moves={len(moves)} held={held}")
    for i, x in enumerate(final[:12], 1): print(f"   {i:2} {'*' if hs.index(x)!=i-1 else ' '} {x}")

for h in COVERS:
    p = gql('query($h:String!){productByHandle(handle:$h){id status featuredMedia{id} media(first:20){nodes{id alt}} variants(first:100){nodes{id title media(first:3){nodes{id}}}}}}', {'h': h})['productByHandle']
    m = p['media']['nodes']; old, new = m[0]['id'], m[1]['id']
    linked_old = [v['id'] for v in p['variants']['nodes'] if old in [x['id'] for x in v['media']['nodes']]]
    linked_new = [v['id'] for v in p['variants']['nodes'] if new in [x['id'] for x in v['media']['nodes']]]
    c = {'product': p['id'], 'old_cover': old, 'new_cover': new, 'new_alt': m[1]['alt'], 'variants_on_old': len(linked_old), 'variants_on_new': len(linked_new),
         'needs_relink': bool(linked_old), 'relink_allowed': h in RELINK_OK, 'variant_ids_on_old': linked_old}
    if linked_old and h not in RELINK_OK: ok = False; c['error'] = 'variants on old cover but relink not approved'
    plan['covers'][h] = c
    print(f"cover {h}: #2->#1 alt='{m[1]['alt'][:60]}' variants_on_old={len(linked_old)} relink={'yes' if linked_old else 'no'}")
plan['ok'] = ok
json.dump(plan, open(D + ('plan.json' if MODE == 'dry' else 'before_apply.json'), 'w'), ensure_ascii=False, indent=1)
print('DRY OK' if ok else 'DRY HAS ERRORS')
if MODE != 'apply' or not ok: sys.exit(0 if ok else 1)

# ---- APPLY (26 Dec only; tell Merchant before and after) ----
rec = {'applied_at': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), 'collections': {}, 'covers': {}}
for h, c in plan['covers'].items():
    r = gql('mutation($id:ID!,$m:[MoveInput!]!){productReorderMedia(id:$id,moves:$m){mediaUserErrors{message}}}', {'id': c['product'], 'm': [{'id': c['new_cover'], 'newPosition': '0'}]})['productReorderMedia']
    assert not r['mediaUserErrors'], r
    if c['needs_relink']:
        r = gql('mutation($p:ID!,$v:[ProductVariantsBulkInput!]!){productVariantsBulkUpdate(productId:$p,variants:$v){userErrors{message}}}', {'p': c['product'], 'v': [{'id': v, 'mediaId': c['new_cover']} for v in c['variant_ids_on_old']]})['productVariantsBulkUpdate']
        assert not r['userErrors'], r
time.sleep(5)
for h, c in plan['collections'].items():
    for i in range(0, len(c['move_list']), 250):
        r = gql('mutation($id:ID!,$m:[MoveInput!]!){collectionReorderProducts(id:$id,moves:$m){userErrors{message}}}', {'id': c['id'], 'm': c['move_list'][i:i+250]})['collectionReorderProducts']
        assert not r['userErrors'], r
time.sleep(8)
for h, c in plan['collections'].items():
    _, _, nodes = read_coll(h); got = [n['handle'] for n in nodes][:12]
    rec['collections'][h] = {'top12': got, 'match': got == c['top12_after']}
for h, c in plan['covers'].items():
    p = gql('query($h:String!){productByHandle(handle:$h){featuredMedia{id} variants(first:100){nodes{media(first:1){nodes{id}}}}}}', {'h': h})['productByHandle']
    rec['covers'][h] = {'featured_is_new': p['featuredMedia']['id'] == c['new_cover'], 'variants_on_new': sum(1 for v in p['variants']['nodes'] if v['media']['nodes'] and v['media']['nodes'][0]['id'] == c['new_cover'])}
json.dump(rec, open(D + 'receipt.json', 'w'), ensure_ascii=False, indent=1); print(json.dumps(rec, indent=1))
