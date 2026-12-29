"""Artificial cell-state event latencies, no biological data."""
from itertools import product
from fractions import Fraction as F
import json
def run():
    groups={};allc=0;strict=0;na=0;maxgap=F(0)
    for t in product(range(1,6),repeat=4):
        k=tuple((min(x,3),x<=3) for x in t)
        rm=F(sum(min(x,3) for x in t),4);full=F(sum(t),4)
        groups.setdefault(k,[set(),set()]);groups[k][0].add(rm);groups[k][1].add(full)
        e=[x for x in t if x<=3]
        if not e:na+=1
        else:
            g=rm-F(sum(e),len(e));assert g>=0;strict+=g>0;maxgap=max(maxgap,g)
        allc+=1
    return {'latent_fixtures':allc,'observed_patterns':len(groups),'restricted_mean_identified_patterns':sum(len(v[0])==1 for v in groups.values()),'full_mean_nonidentified_patterns':sum(len(v[1])>1 for v in groups.values()),'observed_only_mean_undefined_fixtures':na,'observed_only_below_restricted_fixtures':strict,'largest_gap':str(maxgap),'witness':{'observed_times':[1,3,3,3],'event_flags':[True,False,False,False],'restricted_mean':'5/2','full_mean_range':['13/4','4'],'observed_event_mean':'1'}}
if __name__=='__main__':print(json.dumps(run(),sort_keys=True,indent=2))
