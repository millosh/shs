"""Exact expected detection richness and all-category probability, no organism data."""
from fractions import Fraction as F
from itertools import combinations
import json
PROBS={'even':(F(1,4),)*4,'moderate':tuple(map(F,['1/2','1/4','1/8','1/8'])),'uneven':tuple(map(F,['7/10','1/10','1/10','1/10']))}
def metrics(p,n):
    k=len(p)
    e=sum(1-(1-x)**n for x in p)
    # inclusion-exclusion for all labels observed
    all_seen=sum((-1)**r*(1-sum(a))**n for r in range(k+1) for a in combinations(p,r))
    return e,all_seen
def main():
    rows=[]
    for label,p in PROBS.items():
        for n in [3,6,10]:
            e,a=metrics(p,n)
            rows.append({'profile':label,'probabilities':list(map(str,p)),'n':n,'true_richness':len(p),'mean_detected':str(e),'mean_detected_approx':round(float(e),6),'all_seen':str(a),'all_seen_approx':round(float(a),6)})
    return {'classification':'anonymous iid categorical sampling, not microbiome data','rows':rows}
if __name__=='__main__':print(json.dumps(main(),indent=2))
