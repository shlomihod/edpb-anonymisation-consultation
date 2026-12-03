import json,sys,re,unicodedata
b=json.load(open(sys.argv[1])); o=json.load(open(sys.argv[2]))
OT={"Company","Industry association","Law firm / consultancy","Academic / research","Civil society / consumer","Professional body","Public body","Individual"}
SE={"Technology & software","Privacy tech (PETs, anonymisation, synthetic data)","Advertising & marketing","Health & life sciences","Finance & insurance","Telecoms","Retail & consumer goods","Media, gaming & audience measurement","Market research","Industry & mobility","Legal & compliance advice","Research & higher education","Rights & consumer advocacy","Public administration & statistics","Cross-industry business","Blockchain & web3","Other"}
KI={"Position paper / general comments","Paragraph-by-paragraph comments","Letter","Academic-style paper","Annex / pre-existing publication","Annotated copy of the draft","Short note"}
IS="perspective processor onward threshold adversaries safeguards reassess simplified criteria inference singling relates ai synthetic pets pseudonym process mixed aggregate unstructured research omnibus otherlaws practical examples legacy reident_ban".split()
KEYS={"id","org","org_type","sector","title","lang","kind","reception","direction","issues","suggests_text","promotes_own","summary","asks","quote","confidence"}
n=lambda s:re.sub(r'[^\w]+','',unicodedata.normalize('NFKC',s).lower())
err=0
def e(*a):
    global err; err+=1; print(*a)
bi={x['id']:x for x in b}; oi={x['id']:x for x in o}
if set(bi)-set(oi): e('missing ids',set(bi)-set(oi))
if set(oi)-set(bi): e('extra ids',set(oi)-set(bi))
if len(o)!=len(oi): e('duplicate ids')
for k,x in oi.items():
    if set(x)!=KEYS: e(k,'keys',KEYS^set(x)); continue
    if x['org_type'] not in OT: e(k,'org_type',x['org_type'])
    if x['sector'] not in SE: e(k,'sector',x['sector'])
    if x['kind'] not in KI: e(k,'kind',x['kind'])
    if x['reception'] not in('welcoming','mixed','critical'): e(k,'reception')
    if x['direction'] not in(-2,-1,0,1,2): e(k,'direction')
    if x['confidence'] not in('high','medium','low'): e(k,'confidence')
    for i,p in x['issues'].items():
        if i not in IS: e(k,'issue key',i)
        if p not in('loosen','tighten','clarify','endorse'): e(k,'issue pos',i,p)
    if not 1<=len(x['asks'])<=3: e(k,'asks count')
    if len(x['summary'].split())>50: e(k,'summary too long',len(x['summary'].split()))
    for a in x['asks']:
        if len(a.split())>20: e(k,'ask too long',len(a.split()))
    q=len(x['quote'].split())
    if not 8<=q<=45: e(k,'quote length',q)
    t=n(open(bi[k]['text']).read()) if k in bi else ''
    if n(x['quote']) not in t: e(k,'QUOTE NOT VERBATIM:',x['quote'][:90])
print('OK' if not err else f'{err} problems',len(o),'records')
