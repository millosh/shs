"""Synthetic archive-record compatibility; no music, lyric or real identity."""
import itertools,json,collections
N=4
perms=[sum(1<<(4*i+j) for i,j in enumerate(p)) for p in itertools.permutations(range(N))]
def run():
    groups=collections.defaultdict(dict);hist=collections.Counter();feasible=0;ambiguous=0
    for mask in range(1<<16):
        m=[p for p in perms if mask&p==p]
        if not m:continue
        feasible+=1
        common=m[0];union=0
        for p in m:common&=p;union|=p
        forced=common.bit_count()
        hist[(len(m),forced)]+=1;ambiguous+=len(m)>1
        groups[(mask.bit_count(),len(m))].setdefault(forced,mask)
    multi=[(k,v) for k,v in sorted(groups.items()) if len(v)>1]
    k,v=multi[0]
    return {'graphs':1<<16,'feasible':feasible,'more_than_one_matching':ambiguous,'groups':len(groups),'groups_vary_forced_links':len(multi),'witness':{'edge_count':k[0],'matching_count':k[1],'forced_to_mask':v},'histogram':{f'{a},{b}':n for (a,b),n in sorted(hist.items())}}
if __name__=='__main__':print(json.dumps(run(),indent=2))
