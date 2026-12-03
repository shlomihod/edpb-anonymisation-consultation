import json,glob,numpy as np
from collections import Counter,defaultdict
S='work'
meta={r['id']:r for r in json.load(open(S+'/meta2.json'))}
A={}
for f in sorted(glob.glob(S+'/coded/b[0-9].json')):
    for x in json.load(open(f)): A[x['id']]=x
EX={1722,1753,1691,1692,1693}; B=[k for k in A if k not in EX]
refs={int(k):v for k,v in json.load(open(S+'/refs.json')).items()}
df=Counter(p for k in B if k not in(1539,1713) for p in refs[k]['paras'])
print('top paras',df.most_common(20)); print('never cited',[p for p in range(1,104) if int(df.get(str(p),0))==0], 'cited by >=1',len(df))
print('docs citing',sum(1 for k in B if refs[k]['paras']))
tot=Counter(); 
for k in B:
    d=A[k]['direction']; per=meta[k]['dt']
    tot[('early' if per<'2026-10-01' else 'oct' if per<'2026-10-29' else 'last2', A[k]['org_type'])]+=1
for e in('early','oct','last2'): print(e,{t:c for (x,t),c in tot.items() if x==e})
print('words median by type',{t:(int(np.median([meta[k]['words'] for k in B if A[k]['org_type']==t])),sum(1 for k in B if A[k]['org_type']==t)) for t in set(A[k]['org_type'] for k in B)})
for t in ('Industry association','Company','Individual','Academic / research','Civil society / consumer','Law firm / consultancy'):
    ks=[k for k in B if A[k]['org_type']==t]
    c=Counter(i for k in ks for i in A[k]['issues']); base=Counter(i for k in B for i in A[k]['issues'])
    l=sorted(c,key=lambda i:-(c[i]/len(ks)-base[i]/len(B)))
    print(t,len(ks),[(i,f'{c[i]/len(ks):.0%} vs {base[i]/len(B):.0%}') for i in l[:5]],'least',[(i,f'{c[i]/len(ks):.0%} vs {base[i]/len(B):.0%}') for i in l[-4:]])
print('country dir'); 
cd=defaultdict(list)
for k in B: cd[meta[k]['country']].append(A[k]['direction'])
for c,v in sorted(cd.items(),key=lambda z:-len(z[1]))[:12]: print(c,len(v),round(np.mean(v),2),sum(x<0 for x in v),sum(x==0 for x in v),sum(x>0 for x in v))
print('suggest',sum(A[k]['suggests_text'] for k in B),'promo',sum(A[k]['promotes_own'] for k in B), Counter(A[k]['reception'] for k in B))
print('critical direction',Counter(A[k]['direction'] for k in B if A[k]['reception']=='critical'))
print('issue per doc',np.mean([len(A[k]['issues']) for k in B]))
IS=sorted({i for k in B for i in A[k]['issues']})
# polarisation: issue stance by org type groups
for i in ('adversaries','safeguards','reassess','onward','processor','perspective','threshold','process'):
    for t in('Industry association','Company','Civil society / consumer','Academic / research','Individual'):
        c=Counter(A[k]['issues'][i] for k in B if A[k]['org_type']==t and i in A[k]['issues']); print(i,t,dict(c))
