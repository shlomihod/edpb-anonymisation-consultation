import json,glob,re,numpy as np
from collections import Counter
from datetime import datetime
S='work'
meta={r['id']:r for r in json.load(open(S+'/meta2.json'))}
M=list(meta.values())
d=Counter(r['dt'][:10] for r in M); print(sorted(d.items())[-12:])
last=[r for r in M if r['dt'][:10]=='2026-10-30']; print('last day',len(last),'h',sorted(Counter(int(r['dt'][11:13]) for r in last).items()))
print('last 48h',sum(r['dt'][:10]>='2026-10-29' for r in M),'last week',sum(r['dt'][:10]>='2026-10-24' for r in M),'jul-aug',sum(r['dt'][:7]<'2026-09' for r in M),'sept',sum(r['dt'][:7]=='2026-09' for r in M))
EX={1722,1753,1691,1692,1693}
w=[r['words'] for r in M if r['id'] not in EX]; p=[r['pages'] for r in M if r['id'] not in EX and r['id'] not in(1539,1713)]
print('n',len(w),'sum',sum(w),'median',np.median(w),'mean',np.mean(w),np.percentile(w,[10,25,75,90]),'pages med',np.median(p),sum(p))
print('>5000',sum(x>5000 for x in w),'<1000',sum(x<1000 for x in w),'share of words in top 10%',sum(sorted(w)[-17:])/sum(w))
print('reading h at 238wpm',sum(w)/238/60)
print('countries',len({r['country'] for r in M}))
EU="Belgium Germany France Italy Netherlands Sweden Poland Denmark Finland Spain Luxembourg Hungary Portugal Austria Ireland Greece Lithuania Estonia Malta Croatia".split()+['Czech Republic']
print('EU',sum(r['country'] in EU for r in M),'nonEU',Counter(r['country'] for r in M if r['country'] not in EU))
T={k:open(f'{S}/text/{k}.txt').read() for k in meta}
for pat in (r"pseudonymous to anonymous",r"Samman|SAMMAN",r"NFDI",r"Cross-Industry Joint|joint letter",r"(?:support|endorse|align|refer|associate)[a-z]*\s+(?:ourselves\s+with\s+)?(?:fully\s+)?(?:to\s+|with\s+)?(?:the\s+)?(?:response|submission|contribution|comments|position)s?\s+(?:of|by|from|submitted)"):
    print(pat); 
    for k,t in T.items():
        m=list(re.finditer(pat,t))
        if m and len(m)<400: print('  ',k,meta[k]['by'][:30],len(m),'|',t[max(0,m[0].start()-70):m[0].end()+110].replace('\n',' '))
