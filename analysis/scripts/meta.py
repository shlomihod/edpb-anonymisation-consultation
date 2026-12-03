import re,html,json,glob,os
S='work'
P='./edpb-a9104ff2-a51c-409e-9715-09707abc1547'
rows=[]
for i in range(18):
    h=open(f'{S}/html/p{i}.html').read()
    t=h[h.find('view-consultation-feedback-submitted-feedback-content'):]
    for tr in re.findall(r'<tr>(.*?)</tr>',t,re.S):
        dt=re.search(r'datetime="([^"]+)"',tr)
        if not dt: continue
        cells=re.findall(r'<td[^>]*>(.*?)</td>',tr,re.S)
        c=[html.unescape(re.sub(r'<[^>]+>','',x)).strip() for x in cells]
        u=re.search(r'href="([^"]+)"',cells[-1])
        u=html.unescape(u.group(1)) if u else None
        fid=re.search(r'/consultation_feedback/(\d+)/',u or '')
        rows.append(dict(id=int(fid.group(1)) if fid else None,dt=dt.group(1),type=c[1],country=c[2],by=c[3],url='https://www.edpb.europa.eu'+u if u else None,page=i))
files={}
for f in os.listdir(P):
    m=re.match(r'\d+-feedback_(\d+)_',f)
    if m: files.setdefault(int(m.group(1)),[]).append(f)
print(len(rows),len({r['id'] for r in rows}),len(files), [k for k,v in files.items() if len(v)>1])
ids={r['id'] for r in rows}
print('web not local',ids-set(files)); print('local not web',set(files)-ids)
from collections import Counter
print(Counter(r['type'] for r in rows)); print(Counter(r['country'] for r in rows))
for r in rows: r['file']=files.get(r['id'],[None])[0]
json.dump(rows,open(f'{S}/meta.json','w'),indent=1,ensure_ascii=False)
for r in sorted(rows,key=lambda r:r['id']): print(r['id'],r['dt'][:16],'|',r['type'][:22],'|',r['country'],'|',r['by'][:70])
