import os; os.environ['OMP_NUM_THREADS']='2'
import json,glob,re,numpy as np
from collections import Counter
src=open('work/scripts/tfidf.py').read().split("for k in range(4,13)")[0]
exec(src)
N=len(ids); rng=np.random.RandomState(0)
for k in (7,8,9):
    C=np.zeros((N,N));M=np.zeros((N,N))
    for s in range(80):
        sub=rng.choice(N,int(.85*N),replace=False)
        lab=KMeans(k,n_init=3,random_state=s).fit_predict(L[sub])
        same=(lab[:,None]==lab[None,:])
        C[np.ix_(sub,sub)]+=same; M[np.ix_(sub,sub)]+=1
    P=C/np.maximum(M,1)
    ag=AgglomerativeClustering(k,metric='precomputed',linkage='average').fit_predict(1-P)
    print('=== k',k,'sizes',sorted(Counter(ag).values()))
    for c in range(k):
        idx=np.where(ag==c)[0]
        within=P[np.ix_(idx,idx)].mean() if len(idx)>1 else 1
        out=P[np.ix_(idx,np.setdiff1d(np.arange(N),idx))].mean()
        m=np.asarray(X[idx].mean(0)).ravel()-np.asarray(X.mean(0)).ravel()
        print(c,len(idx),f'within {within:.2f} out {out:.2f} |',', '.join(terms[m.argsort()[::-1][:12]])); print('     ',', '.join(A[ids[i]]['org'][:16] for i in idx[:16]))
    np.save(f'{S}/cons{k}.npy',ag); json.dump(ids,open(S+'/cons_ids.json','w'))
