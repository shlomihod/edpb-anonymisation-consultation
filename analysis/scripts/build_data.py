import json,glob,re,csv,numpy as np
from collections import Counter,defaultdict
S='work'; R='.'
meta={r['id']:r for r in json.load(open(S+'/meta2.json'))}
A={}
for f in sorted(glob.glob(S+'/coded/b[0-9].json')):
    for x in json.load(open(f)): A[x['id']]=x
refs={int(k):v for k,v in json.load(open(S+'/refs.json')).items()}
feats={int(k):v for k,v in json.load(open(S+'/feats.json')).items()}
mp=json.load(open(S+'/map.json')); pos={int(k):v for k,v in mp['pos'].items()}
# reviewed corrections
A[1546]['quote']=A[1546]['quote'].replace('objec ve','objective')
A[1731]['org']='Arianna Bertolani (supported by Farmindustria)'
A[1768]['org']='Novo'
A[1753]['org']='European Association of Urology, filed via BioMed Alliance'
A[1724]['org']='European Association of Urology'
A[1722]['org']='EFAMRO and Esomar (second filing)'
A[1748]['org']='Oficina DPD de Salut & University of the Basque Country'
A[1756]['org']='Five German research data centre experts'
A[1713]['org']='PIIT (Polish Chamber of IT and Telecommunications)'
A[1854]['org']='Edel McNamara'
NOTE={1722:'Same text as the Esomar filing (1721); counted once.',1753:'Same text as the European Association of Urology filing (1724); counted once.',
1691:'Pre-existing paper filed as an annex; left out of stance and topic counts.',1692:'Pre-existing handbook excerpt filed as an annex; left out of stance and topic counts.',1693:'Pre-existing note filed as an annex; left out of stance and topic counts.',
1539:'The PDF is the draft itself with one margin note (a typo). Length counts the note only.',1713:'The PDF is the draft itself with 12 margin notes. Length counts the notes only.',
1699:'Two-page note with a 42-page joint report attached; the same report is attached to 1821.',1821:'Cover letter with the same joint report as 1699 attached.',
1715:'Scanned image; text recovered by OCR.',1676:'The published PDF is incomplete (page 2 is blank).',1658:'Spanish and English versions in one file; both are counted in the length.',1680:'English and French versions in one file; both are counted in the length.'}
DUP={1722,1753}; ANNEX={1691,1692,1693}; ANN={1539,1713}
CL={0:('Case law and the definition of personal data','Court rulings, SRB, what “identifiable” means'),1:('Health and clinical research','Trials, genomics, hospitals, secondary use'),2:('Assumptions, evidence and documentation','Recording, reviewing and documenting an assessment'),3:('Legal certainty and proportionality','Banks, insurers and national federations; scenarios, risk and legal certainty'),4:('AI models, synthetic data and attack tests','Membership inference, baselines, empirical testing'),5:('Digital industry and the Digital Omnibus','Tech associations, privacy-enhancing technologies, the Omnibus proposal'),7:('Encryption and tokens','Ciphertext, keys, tokenised data'),8:('Free text and document masking','Redaction tools, prompts, names in documents')}
corder=[0,5,3,1,4,2,8,7]; cidx={c:i for i,c in enumerate(corder)}
CLn=[]
drop={'say','day','does establish','exactly','open','end','rule','fact','keeps','regarding','welcomes','time collection','companies','reality','zero','europe','job','tool','table','answer','window','area','stays','reg','tested','copy','holding'}
for c in corder:
    tt=[t for t in mp['terms'][str(c)] if t not in drop]; keep=[]
    for t in tt:
        if not any(t in k.split() or k in t.split() or t in k or k in t for k in keep): keep.append(t)
    CLn.append(dict(name=CL[c][0],sub=CL[c][1],terms=keep[:8]))
subs=[]
for k in sorted(A):
    r,x=meta[k],A[k]
    d=dict(id=k,by=r['by'],org=x['org'],t=r['type'],ot=x['org_type'],s=x['sector'],c=r['country'],dt=r['dt'][:16],url=r['url'],p=r['pages'],w=r['words'],lang=x['lang'],kind=x['kind'],title=x['title'],rec=x['reception'],d=x['direction'],iss=x['issues'],st=x['suggests_text'],pr=x['promotes_own'],sum=x['summary'],asks=x['asks'],q=x['quote'].strip(),cf=x['confidence'],
      par=sorted(int(p) for p in refs[k]['paras']) if k not in ANN else [],ex=refs[k]['ex'] if k not in ANN else [],ci=[n for n,v in feats[k]['cites'].items() if v],te=[n for n,v in feats[k]['terms'].items() if v])
    if k in pos: d['x'],d['y'],d['cl']=round(pos[k][0],4),round(pos[k][1],4),cidx[pos[k][2]]
    if k in DUP: d['fl']='dup'
    if k in ANNEX: d['fl']='annex'
    if k in NOTE: d['note']=NOTE[k]
    subs.append(d)
B=[s for s in subs if 'fl' not in s]
paras=json.load(open(S+'/paras.json'))
paras['1']='Data is put to many uses across a wide range of sectors and purposes… it may be better to use anonymous information. Anonymous data is not subject to regulation under the GDPR.'
paras['2']='Opinion 05/2014 provided three criteria for assessing anonymity. Case law, EU data spaces, AI and technology have raised a need to update that Opinion and refine the criteria.'
paras['3']='The guidelines begin with a legal analysis… then a framework with two approaches: “the contextual approach” and “the simplified approach”.'
paras['4']='Much of the content in these guidelines sits in the space between anonymous and personal data… they adopt some terminology specific for these guidelines.'
paras={k:re.sub(r'\s+([.,;])',r'\1',v) for k,v in paras.items()}
paras['97']='Table: how to read the results when one of the three criteria is violated under the simplified or the contextual approach.'
paras['80']=paras['80'].replace('section.4.2','section 3.4.2')
paras['40']=paras['40'].replace('5(1)(a) and –','5(1)(a) and 12 –').replace('12 – GDPR','12 – 15 GDPR')
SECS=[['1','Introduction',1,5],['2.1','Legal analysis: the core test',6,10],['2.2','Applicable perspectives',11,15],['2.3','“Relates to” a person',16,17],['2.4','Identified or identifiable',18,25],['2.4.2','Means reasonably likely to be used',26,35],['2.5','Mixed data, GDPR duties',36,42],['3.1','Technical analysis: two approaches',43,53],['3.4.1','No Record Isolation',54,58],['3.4.2','No Linkage',59,65],['3.4.3','No Inference',66,82],['3.5','Applying the criteria',83,94],['3.5.3','Compiling the results',95,103]]
EXN={1:'OC v Commission press release',2:'EDPS v SRB information duty',3:'E-commerce retailer and agency',4:'Hospital and research institute',5:'Suit and dog on a street',6:'Adtech fingerprints',7:'Business partner hires a third party',8:'Media company and public authority',13:'“Green is a popular colour”',14:'Bank loan scoring',16:'Engineer salaries',17:'Anonymous staff survey',20:'Salary inference, one success',22:'Research institute, No Linkage',24:'Cinema survey',11:'Board game shop',18:'Rowing club membership',12:'Generalised patient records',19:'Histogram of diagnoses',15:'Location tracks',10:'Patient table',9:'Two-step assessment',25:'Linked second dataset',21:'Internal salary report',23:'Back to the patient table'}
gl=re.sub(r'\s+',' ',open(S+'/gl.txt').read()); 
def gc(p,f=re.I): return len(re.findall(p,gl,f))
vocab=[['Pseudonymisation',gc('pseudonymi'),'Pseudonymisation','te'],['AI models, LLMs, machine learning',gc(r'\bLLMs?\b|language model|AI model|AI system|machine learning'),'AI models / LLMs','te'],['Synthetic data',gc('synthetic data'),'Synthetic data','te'],['Free text, images, video',gc(r'free[- ]text|unstructured|video|image data|\bimages\b'),'Free text / images / video','te'],['Differential privacy',gc('differential(?:ly)? priva'),'Differential privacy','te'],['Digital Omnibus',gc('omnibus'),'Digital Omnibus','ci'],['Agentic AI, AI agents',gc('agentic|AI agents?'),'Agentic AI','te'],['EHDS (health data space)',gc(r'EHDS|European Health Data Space'),'EHDS','ci'],['SMEs',gc(r'\bSMEs?\b|small and medium'),'SMEs','te'],['Secure / trusted environments',gc('trusted research environment|secure processing environment|clean ?room'),'Trusted research / secure environments','te'],['k-anonymity',gc('k[\\-‑–]?anonym'),'k-anonymity','te'],['Genomic or omics data',gc('genom|omics'),'Genomic / omics','te'],['Multi-party computation',gc(r'multi[- ]?party comput|\bS?MPC\b'),'Secure multi-party computation','te'],['Federated learning',gc('federated'),'Federated learning','te']]
for v in vocab:
    v.append(sum(v[2] in s[v[3]] for s in B)); print(v)
fact={}
F=fact
F['n']=len(subs);F['nb']=len(B);F['countries']=len({s['c'] for s in subs})
EU="Belgium Germany France Italy Netherlands Sweden Poland Denmark Finland Spain Luxembourg Hungary Portugal Austria Ireland Greece Lithuania Estonia Malta Croatia".split()+['Czech Republic']
F['eu']=sum(s['c'] in EU for s in subs)
F['last']=sum(s['dt'][:10]=='2026-10-30' for s in subs);F['lastpct']=round(100*F['last']/174)
F['last2']=sum(s['dt'][:10]>='2026-10-29' for s in subs)
F['loosen']=sum(s['d']<0 for s in B);F['tight']=sum(s['d']>0 for s in B);F['neutral']=sum(s['d']==0 for s in B)
for a in('loosen','tight','neutral'): F[a+'p']=round(100*F[a]/len(B))
F['words']=sum(s['w'] for s in B);F['median']=int(np.median([s['w'] for s in B]))
F['examples']=sum('examples' in s['iss'] for s in B);F['examplesp']=round(100*F['examples']/len(B))
F['st']=sum(s['st'] for s in B);F['citing']=sum(bool(s['par']) for s in B)
F['ia']=sum(s['ot']=='Industry association' for s in B);F['ialoosen']=sum(s['ot']=='Industry association' and s['d']<0 for s in B)
F['cs']=sum(s['ot']=='Civil society / consumer' for s in B);F['cstight']=sum(s['ot']=='Civil society / consumer' and s['d']>0 for s in B)
moved=sum(1 for s in subs if not ((s['t'],s['ot']) in {('Company/business organisation','Company'),('Company/business organisation','Law firm / consultancy'),('Business association','Industry association'),('Individual','Individual'),('Academic/research institution','Academic / research'),('Non-governmental organisation (NGO)','Civil society / consumer'),('DPO/Professional Association','Professional body'),('Public authority','Public body'),('Consumer organisation','Civil society / consumer')}))
F['moved']=moved
F['preoct']=sum(s['dt']<'2026-10' for s in subs);F['d29']=sum(s['dt'][:10]=='2026-10-29' for s in subs);F['oct']=len(subs)-F['preoct']-F['d29']-F['last'];F['avgiss']=f"{np.mean([len(s['iss']) for s in B]):.1f}"
F['over5k']=sum(s['w']>5000 for s in B)
print(json.dumps(F,indent=0))
data=dict(subs=subs,paras=paras,secs=SECS,exn=EXN,clusters=CLn,vocab=[[v[0],v[1],v[4],v[2]] for v in vocab],geo=json.load(open(S+'/geo.json')))
json.dump(data,open(S+'/data.json','w'),ensure_ascii=False,separators=(',',':')); json.dump(F,open(S+'/facts.json','w'))
for c in CLn: print(c)
