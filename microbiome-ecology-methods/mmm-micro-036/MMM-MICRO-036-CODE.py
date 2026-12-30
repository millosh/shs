from itertools import product
from collections import defaultdict
from fractions import Fraction as F
from math import prod
import json
def run():
    groups=defaultdict(list)
    for a in product(range(6),repeat=4):
        if sum(a)!=10:continue
        # total matching unordered pairs within four equally sized strata.
        pairs=sum(x*(x-1)//2+(5-x)*(4-x)//2 for x in a)
        hom=F(prod(a)+prod(5-x for x in a),5**4)
        groups[pairs].append((hom,a))
    return {'frame':'four labelled strata of five synthetic units each; pooled 10 A and 10 B; independent uniform one draw per stratum','pooled_iid_homogeneous_probability':'1/8','allocations':sum(map(len,groups.values())),'groups_with_variable_homogeneous_probability':sum(min(a)[0]!=max(a)[0] for a in groups.values()),'groups':[{'within_stratum_matching_pairs':k,'count':len(a),'min':str(min(a)[0]),'max':str(max(a)[0]),'min_witness':min(a)[1],'max_witness':max(a)[1]} for k,a in sorted(groups.items())]}
if __name__=='__main__':print(json.dumps(run(),indent=2))
