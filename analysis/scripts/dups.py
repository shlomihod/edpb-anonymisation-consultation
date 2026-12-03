import json,re
from collections import defaultdict,Counter
S='work'
meta={r['id']:r for r in json.load(open(S+'/meta2.json'))}
tok=lambda t: re.findall(r"[a-zà-ÿ0-9]+",t.lower())
def sh(t,n=10):
    w=tok(t); return {' '.join(w[i:i+n]) for i in range(len(w)-n+1)}
gl=sh(open(S+'/gl.txt').read(),10)
D={k:sh(open(f"{S}/clean/{k}.txt").read())-gl for k in meta}
df=Counter(s for v in D.values() for s in v)
# boilerplate: shingles in >=6 docs (legal quotes)
bp={s for s,c in df.items() if c>=6}
D={k:v-bp for k,v in D.items()}
inv=defaultdict(list)
for k,v in D.items():
    for s in v: inv[s].append(k)
pair=Counter()
for s,ks in inv.items():
    for i in range(len(ks)):
        for j in range(i+1,len(ks)): pair[tuple(sorted((ks[i],ks[j])))]+=1
out=[]
for (a,b),c in pair.most_common(60):
    cont=c/max(1,min(len(D[a]),len(D[b])))
    out.append((c,round(cont,3),a,b))
    print(c,f"{cont:.2f}",a,meta[a]['by'][:38],'|',b,meta[b]['by'][:38])
json.dump(out,open(S+'/pairs.json','w'))
