import json,glob
from collections import Counter
S='work'
A={}
for f in sorted(glob.glob(S+'/coded/b[0-9].json')):
    for x in json.load(open(f)): A[x['id']]=x
D={x['id']:x for x in json.load(open(S+'/coded/dbl.json'))}
ids=[i for i in D if i in A]; print(len(A),'coded;',len(ids),'double')
def kappa(a,b):
    n=len(a); po=sum(x==y for x,y in zip(a,b))/n; ca,cb=Counter(a),Counter(b); pe=sum(ca[k]*cb[k] for k in ca)/n/n
    return round(po,3),round((po-pe)/(1-pe),3) if pe<1 else None
for k in('org_type','sector','reception','direction','suggests_text','promotes_own','kind'):
    print(k,kappa([A[i][k] for i in ids],[D[i][k] for i in ids]))
sg=lambda v:(v>0)-(v<0)
print('direction sign',kappa([sg(A[i]['direction']) for i in ids],[sg(D[i]['direction']) for i in ids]),'within1',sum(abs(A[i]['direction']-D[i]['direction'])<=1 for i in ids)/len(ids))
import numpy as np
x=np.array([A[i]['direction'] for i in ids]);y=np.array([D[i]['direction'] for i in ids]);w=lambda a,b:((a-b)**2)
O=w(x,y).mean();E=np.mean([[w(a,b) for b in y] for a in x]);print('quadratic kappa',round(1-O/E,3))
IS="perspective processor onward threshold adversaries safeguards reassess simplified criteria inference singling relates ai synthetic pets pseudonym process mixed aggregate unstructured research omnibus otherlaws practical examples legacy reident_ban".split()
pa=[];pb=[];qa=[];qb=[]
for i in ids:
    for k in IS:
        a,b=A[i]['issues'].get(k),D[i]['issues'].get(k); pa.append(a is not None);pb.append(b is not None)
        if a and b: qa.append(a);qb.append(b)
print('issue presence',kappa(pa,pb),'position given both',kappa(qa,qb),len(qa))
print('mean issues',np.mean([len(v['issues']) for v in A.values()]))
for i in ids: print(i,A[i]['org'],'|',A[i]['direction'],D[i]['direction'],'|',A[i]['reception'],D[i]['reception'],'|',A[i]['org_type'],'/',D[i]['org_type'])
