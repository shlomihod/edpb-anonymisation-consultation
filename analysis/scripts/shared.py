import re
S='work'
tok=lambda t: re.findall(r"[a-zà-ÿ0-9]+",t.lower())
gl=tok(open(S+'/gl.txt').read()); G={' '.join(gl[i:i+8]) for i in range(len(gl)-7)}
def show(a,b):
    A=tok(open(f'{S}/text/{a}.txt').read()); Bt=tok(open(f'{S}/text/{b}.txt').read())
    B={' '.join(Bt[i:i+10]) for i in range(len(Bt)-9)}
    i=0; out=[]
    while i<len(A)-9:
        if ' '.join(A[i:i+10]) in B:
            j=i+10
            while j<len(A) and ' '.join(A[j-9:j+1]) in B: j+=1
            s=A[i:j]; ing=sum(' '.join(s[k:k+8]) in G for k in range(len(s)-7))/max(1,len(s)-7)
            if ing<.3 and len(s)>=14: out.append(' '.join(s))
            i=j
        else: i+=1
    print('###',a,b,len(out),sum(len(x.split()) for x in out)); 
    for x in sorted(out,key=len,reverse=True)[:4]: print('   -',x[:330])
for p in((1761,1763),(1743,1759),(1671,1754),(1687,1725),(1717,1820),(1754,1791),(1734,1839),(1748,1678)): show(*p)
