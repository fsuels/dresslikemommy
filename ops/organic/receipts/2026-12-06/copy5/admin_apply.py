# usage (repo root): python3.13 admin_apply.py [--apply]
import sys,json; sys.path[:0]=["ops/scripts","."]; import organic_engine as oe; a=oe.Admin(); g=lambda q,v:(lambda r:r.get("data",r))(a.gql(q,v))
S="/private/tmp/claude-501/-Users-fsuels-Projects-dresslikemommy/0e19fe3a-a196-427a-8e33-559610f2e719/scratchpad/copy5/"
B=json.load(open(S+"before.json"))
Q="query($id:ID!,$l:String!){translatableResource(resourceId:$id){translatableContent{key digest} translations(locale:$l){key value outdated}}}"
MAT="gid://shopify/Collection/57600442465"
D="Vestidos de embarazada para fotos de embarazo: tul, volantes y hombros descubiertos, además de conjuntos de dos piezas. Consulta las tallas en cada producto."
nlb=[t["value"] for t in B["couples_nl"]["translations"] if t["key"]=="body_html"][0]
O="Met bijpassende koppeloutfits stem je"; assert nlb.count(O)==1
jobs=[(MAT,"es",{"meta_title":"Vestidos de embarazada para fotos de embarazo | Dress Like Mommy","meta_description":D,"body_html":"<p>"+D+"</p>","title":"Ropa de embarazada"}),
      (B["couples_id"],"nl",{"body_html":nlb.replace(O,"Met matchende koppeloutfits stem je")}),
      ("gid://shopify/Link/264000536673","es",{"title":"EMBARAZADA"}),
      ("gid://shopify/Link/660951877","es",{"title":"Embarazada"})]
rec=[]
for rid,l,vals in jobs:
    r=g(Q,{"id":rid,"l":l})["translatableResource"]; dig={c["key"]:c["digest"] for c in r["translatableContent"]}; bef={t["key"]:t["value"] for t in r["translations"]}
    if "--apply" in sys.argv:
        x=a.gql(oe.TRANSLATIONS_REGISTER_M,{"id":rid,"t":[{"locale":l,"key":k,"value":v,"translatableContentDigest":dig[k]} for k,v in vals.items()]})
        aft={t["key"]:(t["value"],t["outdated"]) for t in g(Q,{"id":rid,"l":l})["translatableResource"]["translations"]}
    for k,v in vals.items():
        ok=(aft[k][0]==v and not aft[k][1]) if "--apply" in sys.argv else "dry"
        rec.append({"id":rid,"locale":l,"key":k,"before":bef.get(k),"after":v,"ok":ok}); print(rid.split("/")[-1],l,k,len(v),ok)
if "--apply" in sys.argv: json.dump(rec,open(S+"admin-receipt.json","w"),ensure_ascii=False,indent=1)
