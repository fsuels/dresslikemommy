#!/usr/bin/env python3
"""Double Heart couples sweatshirts: switch the design line to «embroidered» in EN + 20 locales.
Use only after the 1688 re-read confirms the heart is embroidered. Dry run by default; --apply writes.
Rows: ops/listings/double-heart-couples-sweatshirts-embroidered-rows.json. Each find must occur exactly once
in the live field, else the script stops before any write. Reads back every field after writing."""
from __future__ import annotations
import argparse, json, sys
from pathlib import Path
import requests
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from ops.scripts.shopify_admin_config import load_access_token, resolve_store_domain  # noqa: E402
API = f"https://{resolve_store_domain('', fallback_domain='dresslikemommy-com.myshopify.com')}/admin/api/2025-10/graphql.json"
SPEC = json.loads((ROOT / "ops/listings/double-heart-couples-sweatshirts-embroidered-rows.json").read_text())

def gql(query, variables=None):
    r = requests.post(API, headers={"X-Shopify-Access-Token": load_access_token(""), "Content-Type": "application/json"},
                      json={"query": query, "variables": variables or {}}, timeout=120)
    r.raise_for_status(); d = r.json()
    if d.get("errors"): raise RuntimeError(json.dumps(d["errors"]))
    return d["data"]

def plan():
    pid = SPEC["product_id"]
    p = gql('query($id:ID!){product(id:$id){handle status tags descriptionHtml}}', {"id": pid})["product"]
    assert p["handle"] == SPEC["handle"], p["handle"]
    out = {}
    for loc, rows in SPEC["rows"].items():
        if loc == "en":
            cur, dig = p["descriptionHtml"], None
        else:
            t = gql('query($id:ID!,$l:String!){translatableResource(resourceId:$id){translatableContent{key digest} translations(locale:$l){key value}}}', {"id": pid, "l": loc})["translatableResource"]
            cur = next(x["value"] for x in t["translations"] if x["key"] == "body_html")
            dig = next(c["digest"] for c in t["translatableContent"] if c["key"] == "body_html")
        new = cur
        for r in rows:
            n = new.count(r["find"])
            if n != 1:
                if new.count(r["replace"]) == 1: continue  # already applied
                raise SystemExit(f"{loc}: find occurs {n} times: stop. «{r['find']}»")
            new = new.replace(r["find"], r["replace"])
        out[loc] = (cur, new, dig)
    return p, out

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--apply", action="store_true"); a = ap.parse_args()
    p, out = plan(); changes = {l: v for l, v in out.items() if v[0] != v[1]}
    print(f"{SPEC['handle']} status={p['status']}: {len(changes)} of {len(out)} bodies change; tag {SPEC['tag_add']} present={SPEC['tag_add'] in p['tags']}")
    if not a.apply: print("dry run"); return
    pid = SPEC["product_id"]
    if "en" in changes:
        r = gql('mutation($p:ProductUpdateInput!){productUpdate(product:$p){userErrors{message}}}', {"p": {"id": pid, "descriptionHtml": changes["en"][1]}})
        assert not r["productUpdate"]["userErrors"], r
    # the EN change alters the body digest: re-read digests before translations
    for loc, (cur, new, _) in changes.items():
        if loc == "en": continue
        t = gql('query($id:ID!){translatableResource(resourceId:$id){translatableContent{key digest}}}', {"id": pid})["translatableResource"]
        dig = next(c["digest"] for c in t["translatableContent"] if c["key"] == "body_html")
        r = gql('mutation($id:ID!,$t:[TranslationInput!]!){translationsRegister(resourceId:$id,translations:$t){userErrors{message}}}',
                {"id": pid, "t": [{"locale": loc, "key": "body_html", "value": new, "translatableContentDigest": dig}]})
        assert not r["translationsRegister"]["userErrors"], (loc, r)
    if SPEC["tag_add"] not in p["tags"]:
        gql('mutation($id:ID!,$t:[String!]!){tagsAdd(id:$id,tags:$t){userErrors{message}}}', {"id": pid, "t": [SPEC["tag_add"]]})
    _, after = plan(); bad = [l for l, v in after.items() if v[0] != changes.get(l, v)[1]]
    print("readback", "OK" if not bad else f"MISMATCH {bad}")

if __name__ == "__main__":
    main()
