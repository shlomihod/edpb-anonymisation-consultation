import re,json,subprocess
S='work'
t=open(f'{S}/txt/12507-feedback_1713_edpb_guidelines_202602_anonymisation_v1_en_0.txt').read()
t=re.sub(r'\n\s*\d+ \| Adopted\s*','\n',t); lines=t.replace('\f','\n').split('\n')
out={};n=1;cur=None
for l in lines:
    m=re.match(rf'^\s{{0,6}}{n}\s{{1,6}}([A-Z].*)$',l)
    if m and (n==1 or cur is not None):
        out[n]=m.group(1).strip(); cur=n; n+=1; continue
    if cur and len(out[cur])<320:
        s=l.strip()
        if not s or re.match(r'^\d+$',s): continue
        if re.match(r'^(Example \d+:|\d\.\d|See|C-\d)',s): cur2=cur; out[cur]+=' §END§'; continue
        out[cur]+=' '+s
res={}
for k,v in out.items():
    v=v.split('§END§')[0]; v=re.sub(r'\s+',' ',v); v=re.sub(r'(?<=[a-z\)])\s?\d{1,2}(?=[\s\.,])','',v)
    res[k]=(v[:230].rsplit(' ',1)[0]+'…') if len(v)>235 else v
print(len(res),max(res)); 
for k in sorted(res): print(k,res[k][:95])
json.dump(res,open(S+'/paras.json','w'),ensure_ascii=False)
