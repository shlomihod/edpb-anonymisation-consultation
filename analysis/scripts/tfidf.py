import json,glob,re,numpy as np
from collections import Counter
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.decomposition import TruncatedSVD
from sklearn.preprocessing import normalize
from sklearn.cluster import KMeans, AgglomerativeClustering
from sklearn.metrics import silhouette_score
S='work'
meta=json.load(open(S+'/meta2.json'))
A={}
for f in sorted(glob.glob(S+'/coded/b[0-9].json')):
    for x in json.load(open(f)): A[x['id']]=x
EXC={1691,1692,1693,1539,1713,1722,1753,1811,1760,1714,1636}
ids=[r['id'] for r in meta if r['id'] not in EXC]
T=[re.sub(r'https?://\S+',' ',open(f"{S}/text/{i}.txt").read().lower()) for i in ids]
from sklearn.feature_extraction.text import ENGLISH_STOP_WORDS
stop=list(ENGLISH_STOP_WORDS|set("edpb guidelines draft paragraph paragraphs para paras anonymisation anonymization anonymous anonymised data personal gdpr example section 2026 02 https www eu european board protection shall article case person individual individuals use used information likely reasonably means entity entities controller page october identification identifiable org com also therefore whether however".split()))
v=TfidfVectorizer(stop_words=stop,ngram_range=(1,2),min_df=4,max_df=.5,sublinear_tf=True,token_pattern=r"[a-z][a-z\-]{2,}")
X=v.fit_transform(T); terms=np.array(v.get_feature_names_out())
L=normalize(TruncatedSVD(40,random_state=0).fit_transform(X))
for k in range(4,13):
    km=KMeans(k,n_init=20,random_state=1).fit(L); print(k,round(silhouette_score(L,km.labels_),3),sorted(Counter(km.labels_).values()))
for k in (7,8):
    km=KMeans(k,n_init=50,random_state=1).fit(L)
    print('=====',k)
    for c in range(k):
        idx=np.where(km.labels_==c)[0]
        m=np.asarray(X[idx].mean(0)).ravel()-np.asarray(X.mean(0)).ravel()
        print(c,len(idx),'|',', '.join(terms[m.argsort()[::-1][:14]])); print('    ',', '.join(A[ids[i]]['org'][:18] for i in idx[:14]))
