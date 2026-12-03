import os; os.environ['OMP_NUM_THREADS']='2'
import json,glob,re,numpy as np
src=open('work/scripts/tfidf.py').read().split("for k in range(4,13)")[0]
exec(src)
from sklearn.manifold import TSNE
lab=np.load(S+'/cons9.npy').copy(); cid=json.load(open(S+'/cons_ids.json')); assert cid==ids
# fold singleton into nearest cluster
cents=lambda: {c:normalize(L[lab==c].mean(0)[None])[0] for c in set(lab)}
C=cents()
for c in list(set(lab)):
    if (lab==c).sum()==1:
        i=np.where(lab==c)[0][0]; s={k:float(L[i]@v) for k,v in C.items() if k!=c}; lab[i]=max(s,key=s.get); print('singleton',A[ids[i]]['org'],'->',lab[i],{k:round(x,2) for k,x in s.items()})
Y=TSNE(2,perplexity=18,metric='cosine',init='random',random_state=4,max_iter=1500,learning_rate='auto').fit_transform(L)
Y=(Y-Y.min(0))/(Y.max(0)-Y.min(0))
pos={ids[i]:[float(Y[i,0]),float(Y[i,1]),int(lab[i])] for i in range(len(ids))}
# non-English: place by English summary+asks+issue profile
extra=[1811,1760,1714,1636]
def prof(i): x=A[i]; return x['summary']+' '+' '.join(x['asks'])+' '+x['title']+' '+x['sector']
v2=TfidfVectorizer(stop_words='english',sublinear_tf=True); Z=v2.fit_transform([prof(i) for i in ids+extra]).toarray()
IS=sorted({k for x in A.values() for k in x['issues']}); I=np.array([[1.0 if k in A[i]['issues'] else 0 for k in IS]+[1.0 if A[i]['issues'].get(k)=='loosen' else 0 for k in IS] for i in ids+extra]); I=normalize(I)
F=np.hstack([normalize(Z)*1.0,I*0.8]); F=normalize(F)
for j,e in enumerate(extra):
    sim=F[:len(ids)]@F[len(ids)+j]; nn=sim.argsort()[::-1][:7]
    from collections import Counter
    vote=Counter()
    for n in nn: vote[int(lab[n])]+=sim[n]
    c=vote.most_common(1)[0][0]; nn2=[n for n in nn if lab[n]==c][:3]
    p=Y[nn2].mean(0); pos[e]=[float(p[0]),float(p[1]),c]; print(e,A[e]['org'],c,[A[ids[n]]['org'] for n in nn2])
inf={}
for c in sorted(set(lab)):
    idx=np.where(lab==c)[0]; m=np.asarray(X[idx].mean(0)).ravel()-np.asarray(X[np.where(lab!=c)[0]].mean(0)).ravel()
    inf[int(c)]=[str(t) for t in terms[m.argsort()[::-1][:26]]]
    print(c,len(idx),inf[int(c)]); print('   ',Y[idx].mean(0).round(2),[A[ids[i]]['org'][:20] for i in idx])
json.dump({'pos':pos,'terms':inf},open(S+'/map.json','w'))
