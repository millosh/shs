from fractions import Fraction as F
from itertools import combinations
import json
rows={'fluvisols':(11,'25.6'),'cambisols':(9,'55.0'),'phaeozem':(4,'7.0')}
def run():
    d={k:F(n)/F(s) for k,(n,s) in rows.items()}
    thresholds={}
    for a,b in combinations(rows,2):
        hi,lo=(a,b) if d[a]>d[b] else (b,a)
        n,A=rows[hi];m,B=rows[lo]
        e=F('0.05') # explicit hypothetical half-tenth rounding only
        thresholds[f'{hi}/{lo}']={'tie_detection_ratio':str(d[hi]/d[lo]),'decimal':float(d[hi]/d[lo]),'area_round_interval':[float(F(n,m)*(F(B)-e)/(F(A)+e)),float(F(n,m)*(F(B)+e)/(F(A)-e))]}
    return {'rows':rows,'known_site_density_per_area_percentage_point':{k:float(v) for k,v in d.items()},'tie_relative_detection':thresholds}
if __name__=='__main__':print(json.dumps(run(),indent=2))
