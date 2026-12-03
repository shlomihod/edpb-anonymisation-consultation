import json,re
from collections import Counter
S='work'
meta=json.load(open(S+'/meta2.json'))
# presence is tested on the extracted text plus, for the three OCR'd files, the OCR text
T={r['id']:open(f"{S}/clean/{r['id']}.txt").read()+('\n'+open(f"{S}/ocr/{r['id']}.txt").read() if r['id'] in(1546,1747,1550) else '') for r in meta}
pats={
 'EDPS v SRB':r"C[\-‑–]?\s?413/23|\bSRB\b",
 'Breyer':r"C[\-‑–]?\s?582/14|\bBreyer\b",
 'Scania':r"C[\-‑–]?\s?319/22|\bScania\b",
 'IAB Europe':r"C[\-‑–]?\s?604/22|IAB Europe v|IAB Europe (?:ruling|judg|case)",
 'OC v Commission':r"C[\-‑–]?\s?479/22|OC v\.? (?:European )?Commission",
 'Nowak':r"C[\-‑–]?\s?434/16|\bNowak\b",
 'Recital 26':r"(?:Recital|Erwägungsgrund|ErwG\.?|considérant|considerando|præambelbetragtning)\s*\(?26\b",
 'Opinion 05/2014 (WP216)':r"0?5/2014|WP\s?216",
 'Guidelines 01/2025 (pseudonymisation)':r"0?1/2025",
 'Opinion 28/2024 (AI models)':r"28/2024",
 'Digital Omnibus':r"omnibus",
 'EHDS':r"\bEHDS\b|European Health Data Space",
 'Data Act':r"\bData Act\b",
 'AI Act':r"\bAI Act\b|2024/1689",
 'ISO/IEC standards':r"\bISO(?:/IEC)?\s*/?\s*\d{4,5}",
 'Helsinki Statement':r"Helsinki (?:S|s)tatement",
 'Motivated intruder':r"motivated[- ]intruder",
 'UK ICO':r"\bICO\b|Information Commissioner",
}
terms={
 'Differential privacy':r"differential(?:ly)? priva|differenziell|confidentialité différentielle",
 'k-anonymity':r"k[\-‑–]?anonym",
 'Synthetic data':r"synthetic (?:data|record|patient|twin)|synthetische|synthétique|datos sintéticos|syntetisk",
 'AI models / LLMs':r"\bLLMs?\b|language model|AI model|AI system|machine learning|KI-Modell",
 'Agentic AI':r"agentic|AI agents?",
 'Federated learning':r"federated (?:learning|analy)",
 'Secure multi-party computation':r"multi[- ]?party comput|\bS?MPC\b",
 'Homomorphic encryption':r"homomorphic|\bFHE\b",
 'TEE / confidential computing':r"trusted execution|\bTEEs?\b|confidential computing",
 'Zero-knowledge / blockchain':r"zero[- ]knowledge|blockchain|distributed ledger",
 'Pseudonymisation':r"pseudonymi",
 'SMEs':r"\bSMEs?\b|small and medium|\bKMU\b|\bPME\b",
 'Trusted research / secure environments':r"trusted research environment|secure processing environment|data clean ?room|\bTREs?\b|\bSPEs?\b",
 'Genomic / omics':r"genom|omics\b",
 'Location / mobility data':r"mobility data|location data|geolocation|GPS",
 'Free text / images / video':r"free[- ]text|unstructured|video|image data|\bimages\b",
 'Advertising / cookies':r"adtech|advertis|cookie|Werbung",
}
out={}
for k,t in T.items():
    out[k]={'cites':{n:len(re.findall(p,t,re.I if n in('Digital Omnibus','Motivated intruder') else 0)) for n,p in pats.items()},
            'terms':{n:len(re.findall(p,t,re.I if n not in('SMEs','Secure multi-party computation') else 0)) for n,p in terms.items()}}
json.dump(out,open(S+'/feats.json','w'))
EXC={1691,1692,1693,1539,1713}
for key in('cites','terms'):
    c=Counter(); 
    for k,v in out.items():
        if k in EXC: continue
        for n,x in v[key].items(): c[n]+=x>0
    print(key,c.most_common())
