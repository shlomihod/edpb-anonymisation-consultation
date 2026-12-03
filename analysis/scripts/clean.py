import json,re,subprocess,glob,os,unicodedata
from collections import Counter
S='work'
P='./edpb-a9104ff2-a51c-409e-9715-09707abc1547'
meta=json.load(open(f'{S}/meta.json'))
import pymupdf
os.makedirs(f'{S}/clean',exist_ok=True)
for r in meta:
    f=f"{P}/{r['file']}"
    t=subprocess.run(['pdftotext','-enc','UTF-8',f,'-'],capture_output=True).stdout.decode('utf8','replace')
    info=subprocess.run(['pdfinfo',f],capture_output=True).stdout.decode('utf8','replace')
    r['pages']=int(re.search(r'Pages:\s+(\d+)',info).group(1))
    ti=re.search(r'^Title:\s*(.*)$',info,re.M); r['pdf_title']=ti.group(1).strip() if ti else ''
    cr=re.search(r'^Creator:\s*(.*)$',info,re.M); r['creator']=cr.group(1).strip() if cr else ''
    pr=re.search(r'^Producer:\s*(.*)$',info,re.M); r['producer']=pr.group(1).strip() if pr else ''
    d=pymupdf.open(f); ann=[]
    for p in d:
        for a in p.annots() or []:
            c=(a.info.get('content') or '').strip()
            if c: ann.append((p.number+1,c.replace('\r','\n')))
    r['n_annots']=len(ann)
    if r['id']==1715: t=open(f'{S}/ocr/1715.txt').read(); r['ocr']=True
    if r['id'] in(1539,1713): t='\n\n'.join(f'[Annotation on p.{p} of the draft Guidelines] {c}' for p,c in ann); r['annot_only']=True
    pages=t.split('\f')
    # remove repeated header/footer lines
    norm=lambda l: re.sub(r'\d+','#',l.strip())
    cnt=Counter()
    for pg in pages:
        ls=[l for l in pg.split('\n') if l.strip()]
        for l in set(norm(x) for x in ls[:4]+ls[-4:]): cnt[l]+=1
    rep={l for l,c in cnt.items() if c>=max(3,0.5*len(pages)) } if len(pages)>3 else set()
    out=[]
    for i,pg in enumerate(pages):
        ls=pg.split('\n'); nz=[k for k,l in enumerate(ls) if l.strip()]
        edge=set(nz[:4]+nz[-4:])
        keep=[l for k,l in enumerate(ls) if not(k in edge and (norm(l) in rep or re.fullmatch(r'\s*(page\s*)?\d+(\s*(/|of|\|)\s*\d+)?\s*',l,re.I)))]
        out.append('\n'.join(keep))
    t='\n'.join(out); t=unicodedata.normalize('NFKC',t).replace('­','')
    t=re.sub(r'(\w)-\n([a-z])',r'\1\2',t); t=re.sub(r'\n{3,}','\n\n',t)
    r['words']=len(re.findall(r"\b[\w’'-]+\b",t))
    open(f"{S}/clean/{r['id']}.txt",'w').write(t)
json.dump(meta,open(f'{S}/meta2.json','w'),indent=1,ensure_ascii=False)
for r in meta:
    if r['n_annots'] or r['words']<150: print(r['id'],r['by'],r['n_annots'],r['words'])
print(sum(r['words'] for r in meta),sum(r['pages'] for r in meta))
