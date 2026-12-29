"""Artificial reference-sensitive rank; no identities or real platform data."""
from itertools import product
from collections import Counter
from fractions import Fraction as F
import json
def rank(peers):return F(2*sum(x<1 for x in peers)+sum(x==1 for x in peers),8)
def run():
    ranks=Counter(rank(t) for t in product((0,1,2),repeat=4))
    different=sum(a!=b for a,b in product([rank(t) for t in product((0,1,2),repeat=4)],repeat=2))
    reverse=sum(n*m for a,n in ranks.items() for b,m in ranks.items() if (a<F(1,2)<b) or (b<F(1,2)<a))
    return {'cohorts':81,'ordered_cohort_pairs':81**2,'rank_histogram':{str(k):v for k,v in sorted(ranks.items())},'pairs_different_rank':different,'pairs_opposite_sides_of_half':reverse,'witness':{'fixed_focal_value':1,'low_peer_cohort':[0,0,0,0],'rank_low_peers':'1','high_peer_cohort':[2,2,2,2],'rank_high_peers':'0'}}
if __name__=='__main__':print(json.dumps(run(),sort_keys=True,indent=2))
