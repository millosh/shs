import json
from collections import defaultdict
def width(l,a):return (a+l)//4-a//4
def run():
    counts=defaultdict(lambda:dict(total=0,independent_reversals=0,shared_reversals=0,independent_zero=0))
    witness=None
    for l in range(4,17):
        for d in range(1,6):
            for a in range(4):
                for b in range(4):
                    gap=width(l+d,b)-width(l,a);r=counts[d];r['total']+=1;r['independent_reversals']+=gap<0;r['independent_zero']+=gap==0
                    if a==b:r['shared_reversals']+=gap<0
                    if gap<0 and witness is None:witness=dict(length_quarter_grid=l,gap_quarter_grid=d,phase_token=a,phase_slot=b,digital_token=width(l,a),digital_slot=width(l+d,b))
    return dict(cases=sum(v['total'] for v in counts.values()),by_nominal_gap_quarter_grid=dict(counts),first_reversal=witness)
if __name__=='__main__':print(json.dumps(run(),indent=2))
