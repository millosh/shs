"""Synthetic set-valued evidence-code projection audit, no actual utterances."""
from itertools import combinations,product,permutations
from fractions import Fraction as F
import json
LABELS=('S','A','P')
def sets():
    return [frozenset(s) for k in range(4) for s in combinations(LABELS,k)]
def project(s,order):
    return next((k for k in order if k in s),'U')
def main():
    allsets=sets();pairs=list(product(allsets,repeat=2));rows=[]
    for o in permutations(LABELS):
        equal=[(a,b) for a,b in pairs if project(a,o)==project(b,o)]
        hidden=[(a,b) for a,b in equal if a!=b]
        rows.append({'priority':''.join(o),'pairs':len(pairs),'exact_set_matches':sum(a==b for a,b in pairs),'projected_matches':len(equal),'hidden_set_disagreement':len(hidden),'hidden_among_projected_matches':str(F(len(hidden),len(equal)))})
    return {'classification':'all equally enumerated ordered abstract code-set pairs; not observed annotators','labels':LABELS,'unknown':'U means no candidate tag in the stipulated sets, not a negative claim about a person','rows':rows}
if __name__=='__main__':print(json.dumps(main(),indent=2))
