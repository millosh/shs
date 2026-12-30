import json,re,itertools
# Constructed text; not an historical quotation.
texts=['The council promised every citizen a voice. The council purchased silence.','The council promised every citizen a voice. The clerk purchased ink.']
# Token-level repeated subject exact match; interpretive codes explicitly authored.
def repeated_subject(text):
    clauses=[c.strip().lower().split()[:2] for c in text.split('.') if c.strip()]
    return clauses[0]==clauses[1]
# Synthetic temporal hypotheses, dates unitless: publication/critique windows, source identity unknown
dates={'A':(1,3),'B':(2,4),'comment':(2,3)}
out=[]
for a,b,c in itertools.product(*[range(lo,hi+1) for lo,hi in dates.values()]):
    out.append((a,b,c,a<c,b<c))
from collections import Counter
h=Counter((x[-2],x[-1]) for x in out)
print(json.dumps({'formal_repeated_subject':[repeated_subject(t) for t in texts],'assignments':len(out),'strict_prior_eligibility':{f'{int(a)}{int(b)}':h[a,b] for a,b in itertools.product([False,True],repeat=2)},'no_causal_attribution':True},indent=2))
