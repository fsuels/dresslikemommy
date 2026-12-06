# usage (repo root): python3.13 apply.py [--apply]
import sys,json,re; sys.path[:0]=["ops/scripts","."]; import organic_engine as oe; a=oe.Admin(); g=lambda q,v:(lambda r:r.get("data",r))(a.gql(q,v))
S="/private/tmp/claude-501/-Users-fsuels-Projects-dresslikemommy/0e19fe3a-a196-427a-8e33-559610f2e719/scratchpad/ptval2/"
H=json.load(open(S+"hits.json"))
FULL=["mommy-and-me-valentines-day-outfits","matching-family-valentines-day-photo-outfits","adorable-matching-valentines-day-looks-for-the-whole-family","family-heart-sweaters-and-sweatshirts-guide"]
LINKONLY=["mommy-and-me-winter-sweatshirts-and-loungewear","matching-couples-sweatshirts-and-hoodies-for-winter","mommy-and-me-sweaters-guide","couples-matching-sweaters-valentines-guide"]
PJ=re.compile(r'(?i)pijama|pyjama|pajama')
VD=r"Valentine[’']s Day"; DN="Dia dos Namorados"; SV="Dia de São Valentim"
Q="query($id:ID!){translatableResource(resourceId:$id){translatableContent{key digest} translations(locale:\"pt-BR\"){key value outdated}}}"
def seg(v): return re.split(r'(?<=[.!?:])(?=\s)|(?=<(?:p|h[1-6]|li)[ >])',v)
def fix_full(k,v):
    if k in("title","meta_title","meta_description","summary_html"):
        w=re.sub(VD+r" \("+SV+r"\)",SV,v); w=re.sub(DN+r" \("+VD+r"\)",SV,w); w=re.sub(VD,SV,w); return w.replace(DN,SV)
    out=[];first=True
    for s in seg(v):
        if PJ.search(s):
            if re.search(VD+"|"+DN,s): first=False
            out.append(s); continue
        # normalise to pattern
        s=re.sub(DN+r" \("+VD+r"\)","\x00",s); s=re.sub(VD+r" \("+SV+r"\)","\x00",s)
        def rep(m):
            nonlocal first
            if first: first=False; return "Valentine's Day ("+SV+")"
            return SV
        s=re.sub("\x00|"+VD+"|"+DN,rep,s); out.append(s)
    return "".join(out)
def fix_link(k,v):
    return re.sub(r'(href="/pt/collections/valentines-day-matching-outfits-1">[^<]*?)'+DN,r'\1'+SV,v)
rec=[];probs=[]
for h in FULL+LINKONLY:
    rid=H[h]["id"]; r=g(Q,{"id":rid})["translatableResource"]; dig={c["key"]:c["digest"] for c in r["translatableContent"]}
    cur={t["key"]:t["value"] for t in r["translations"]}; ch={}
    for k,v in cur.items():
        if not v or not re.search(VD+"|"+DN,v): continue
        w=fix_full(k,v) if h in FULL else fix_link(k,v)
        if h=="mommy-and-me-valentines-day-outfits":
            if k=="body_html":
                o1="Atualizado para o Valentine's Day (Dia de São Valentim) 2027"; o2="mãe e filha para o Dia de São Valentim funcionam"
                assert w.count(o1)==1 and w.count(o2)==1
                w=w.replace(o1,"Atualizado para o Dia de São Valentim 2027").replace(o2,"mãe e filha para o Valentine's Day (Dia de São Valentim) funcionam")
            if k=="meta_title": w="Roupas mãe e filha para São Valentim 2027: tricôs e corações"
        if w!=v:
            if re.findall(r'href="[^"]+"',w)!=re.findall(r'href="[^"]+"',v): probs.append((h,k,"href"))
            if len(PJ.findall(w))!=len(PJ.findall(v)): probs.append((h,k,"pj"))
            if k=="meta_title" and len(w)>60: probs.append((h,k,len(w)))
            if k=="meta_description" and len(w)>160: probs.append((h,k,len(w)))
            ch[k]=w
    for k,w in ch.items():
        print(h[:40],k,"| left VD:",len(re.findall(VD,w)),"DN:",w.count(DN),"| pattern:",w.count("Valentine's Day ("+SV+")"), ("| "+w[:90]) if k!="body_html" else "")
    e={"id":rid,"handle":h,"before":{k:cur[k] for k in ch},"after":ch}
    if "--apply" in sys.argv and ch and not probs:
        x=a.gql(oe.TRANSLATIONS_REGISTER_M,{"id":rid,"t":[{"locale":"pt-BR","key":k,"value":w,"translatableContentDigest":dig[k]} for k,w in ch.items()]})
        got={t["key"]:(t["value"],t["outdated"]) for t in g(Q,{"id":rid})["translatableResource"]["translations"]}
        e["readback_ok"]=all(got[k][0]==w and not got[k][1] for k,w in ch.items()); print("  readback",e["readback_ok"])
    rec.append(e)
print("PROBLEMS",probs)
if "--apply" in sys.argv: json.dump(rec,open(S+"receipt.json","w"),ensure_ascii=False,indent=1)
