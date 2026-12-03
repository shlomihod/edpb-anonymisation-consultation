import json,random
S='work'
meta=json.load(open(S+'/meta2.json'))
random.seed(202602)
m=sorted(meta,key=lambda r:-r['words']); 
B=[[] for _ in range(10)]; W=[0]*10
for r in m:
    cand=[i for i in range(10) if len(B[i])<18]
    i=min(cand,key=lambda i:(W[i]+random.random()*300))
    B[i].append(r); W[i]+=min(r['words'],11000)
for i,b in enumerate(B):
    random.shuffle(b)
    json.dump([{k:r[k] for k in('id','type','country','by','words','pages','pdf_title')}|{'text':f"{S}/clean/{r['id']}.txt"} for r in b],open(f'{S}/batches/b{i}.json','w'),indent=1,ensure_ascii=False)
    print(i,len(b),W[i],sum(r['words'] for r in b))
# double coded sample: stratified by type, excluding long
pool=[r for r in meta if 400<r['words']<7000]
d=random.sample(pool,20)
json.dump([{k:r[k] for k in('id','type','country','by','words','pages','pdf_title')}|{'text':f"{S}/clean/{r['id']}.txt"} for r in d],open(f'{S}/batches/dbl.json','w'),indent=1,ensure_ascii=False)
print([r['id'] for r in d],sum(r['words'] for r in d))
