import json,re
from collections import Counter,defaultdict
S='work'
meta=json.load(open(S+'/meta2.json'))
W=r"(?:paragraphs?|paragraphe?s?|paras?|pars?|parágrafos?|paragrafi?|párrafos?|apartados?|punkte?|§§?|Rn|Rdnr|Randnummern?|Randziffern?|Ziffern?|Tz|Abs(?:atz|ätze)|afsnit|pkt|points?|punto|punti|margin(?:al)? numbers?)"
NUM=r"\(?\d{1,3}\)?(?:\s*(?:\([a-z]\)|[a-e]\b))?"
SEP=r"\s*(?:,|;|and|&|et|und|og|y|e|to|until|bis|through|–|-|—|/|\s+or|or|as well as|,\s*and)\s*(?:paras?\.?|paragraphs?|§)?\s*"
rx=re.compile(rf"(?<![\w]){W}\.?\s*(?:n[°o]s?\.?|nos?\.?|Nr\.?)?\s*({NUM}(?:{SEP}{NUM})*)",re.I)
BAD=re.compile(r"(C-\s?\d+/\d+|T-\s?\d+/\d+|SRB\b|Breyer|Scania|Nowak|IAB Europe|OC v|judg[e]?ment|Urteil|arrêt|ruling|Recital|Opinion|Guidelines?\s+0?[134-9]/|Guidelines 01/2025|07/2020|1/2024|1/2026|1/2025|28/2024|5/2014|05/2014|4/2007|WP\s?216|WP29|Joint Guidelines|Article\s+\d+|Art\.\s*\d+|GDPR,?$|ibid|AG Spielmann|Advocate General|EU:C:|ECLI|CJEU[^.]{0,30}$|BDSG|ICO|Regulation|Directive)",re.I)
GOOD=re.compile(r"(draft|guidelines? 0?2/2026|these guidelines|the guidelines)",re.I)
AFTER=re.compile(r"^\s*(?:,|\)|;)?\s*(?:of|in|der|du|de la|des)\s+(?:the\s+)?(?:(?:SRB|Breyer|Scania|IAB|CJEU|judg|court|ruling|EDPS|Urteil|arrêt|C-\d|OC\b|Nowak|AG\b|Opinion|ICO|Article|Art|Directive|Regulation|Preamble|same judg))",re.I)
def nums(s):
    out=[]
    s=re.sub(r'\([a-z]\)','',s)
    toks=re.findall(r'\d{1,3}|to|until|bis|through|–|-|—',s)
    i=0
    while i<len(toks):
        if toks[i].isdigit():
            a=int(toks[i])
            if i+2<len(toks) and not toks[i+1].isdigit() and toks[i+2].isdigit():
                b=int(toks[i+2])
                if a<b<=a+40: out+=range(a,b+1); i+=3; continue
            out.append(a)
        i+=1
    return [n for n in out if 1<=n<=103]
res={}; samp=[]
for r in meta:
    t=open(f"{S}/clean/{r['id']}.txt").read()
    c=Counter(); rej=0
    for m in rx.finditer(t):
        pre=t[max(0,m.start()-70):m.start()]
        # restrict 'pre' to the same clause
        pre2=re.split(r'(?<=[.;])\s+(?=[A-Z])',pre)[-1]
        post=t[m.end():m.end()+40]
        w=m.group(0).lower()
        if re.match(r'(points?|punkte?|punto|punti|pkt|ziffer|abs)',w) and not GOOD.search(t[max(0,m.start()-150):m.end()+80]): rej+=1; continue
        if BAD.search(pre2) and not re.search(r'(guidelines? 0?2/2026|draft guidelines)',pre2,re.I) or AFTER.search(post): rej+=1; continue
        win=t[max(0,m.start()-140):m.end()+110]
        near=t[max(0,m.start()-60):m.end()+60]
        case=re.search(r"(C[\-‑–]\s?\d+/\d+|T-\d+/\d+|\bSRB\b|Breyer|Scania|Nowak|IAB Europe|CJEU|the Court\b|judg[e]?ment|Urteil|EuGH|arrêt|Cour de justice|Commission v|OC v|Schwarz|Opinion|WP\s?216)",win)
        guide=re.search(r"(guideline|leitlini|lignes directrices|retningslinj|\bdraft\b|EDPB)",near,re.I)
        for n in nums(m.group(1)):
            if n>=50 and case and not guide: rej+=1; continue
            if n<50 and re.search(r"(C[\-‑–]\s?\d+/\d+|\bv\.? |judg[e]?ment|Urteil|arrêt)",pre2): rej+=1; continue
            c[n]+=1
    ex=set(int(x) for m in re.finditer(r"\b(?:examples?|exemples?|beispiele?|eksempel|ejemplos?)\s+(?:no\.?\s*)?(\d{1,2}(?:\s*(?:,|and|&|to|–|-|und|et|or)\s*\d{1,2})*)",t,re.I) for x in re.findall(r'\d{1,2}',m.group(1)) if 1<=int(x)<=25)
    sec=set(m.group(1).rstrip('.') for m in re.finditer(r"\b(?:sub-?)?(?:sections?|chapters?|abschnitte?|kapitel|afsnit|sezione|sección)\s+((?:[1-4])(?:\.\d){0,2})\b",t,re.I))
    res[r['id']]=dict(paras={k:v for k,v in sorted(c.items())},ex=sorted(ex),sec=sorted(sec),rej=rej)
json.dump(res,open(S+'/refs.json','w'))
EXC={1691,1692,1693,1713,1539}
df=Counter(); 
for k,v in res.items():
    if k in EXC: continue
    for p in v['paras']: df[p]+=1
print('docs with para refs',sum(1 for v in res.values() if v['paras']))
print(sorted(df.items(),key=lambda x:-x[1])[:45])
de=Counter(e for v in res.values() for e in v['ex']); print(de.most_common())
ds=Counter(e for v in res.values() for e in v['sec']); print(ds.most_common())
print([(k,len(v['paras'])) for k,v in res.items() if len(v['paras'])>30])
