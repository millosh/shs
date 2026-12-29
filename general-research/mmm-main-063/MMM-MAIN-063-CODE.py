from collections import defaultdict
import json
def run():
    c=defaultdict(set);w={}
    for e in range(16):
        for f in range(16):
            fixed=(e&f).bit_count();remaining=(e&~f).bit_count()
            key=(f.bit_count(),remaining);c[key].add(fixed);w.setdefault((key,fixed),(e,f))
    amb={k:v for k,v in c.items() if len(v)>1}
    k=max(amb,key=lambda k:max(amb[k])-min(amb[k]));v=amb[k]
    return dict(configurations=256,summary_cells=len(c),ambiguous_cells=len(amb),maximum_fixed_count_gap=max(v)-min(v),witness_flag_count=k[0],witness_unresolved_count=k[1],witness_low=w[k,min(v)],witness_high=w[k,max(v)],cells={str(k):sorted(v) for k,v in sorted(c.items())})
if __name__=='__main__':print(json.dumps(run(),indent=2))
