"""Four positive capacities; compare hypothetical local redundancy and shared capacity."""
import itertools,json
def scores(u,a,b,c):
    # C is either a new local route, or absent (capacity zero).
    def profile(up,lanes):
        return [min(up,sum(lanes)), min(up,sum(lanes)-max(lanes)),0]
    return profile(u,(a,b,0)),profile(u,(a,b,c)),profile(u+c,(a,b,0))
def run():
    counts={k:0 for k in ('normal_route_wins','normal_upstream_wins','normal_tie','branch_route_wins','branch_upstream_wins','branch_tie','route_improves_branch','route_no_branch_gain','route_no_normal_gain','normal_upstream_branch_route')}
    witnesses={}
    for u,a,b,c in itertools.product(range(1,5),repeat=4):
        base,r,s=scores(u,a,b,c)
        row={'capacities':[u,a,b,c],'baseline':base,'added_route':r,'upstream_capacity':s}
        for i,k in enumerate(('normal','branch')):
            name=k+('_route_wins' if r[i]>s[i] else '_upstream_wins' if s[i]>r[i] else '_tie')
            counts[name]+=1; witnesses.setdefault(name,row)
        for key,cond in [('route_improves_branch',r[1]>base[1]),('route_no_branch_gain',r[1]==base[1]),('route_no_normal_gain',r[0]==base[0]),('normal_upstream_branch_route',s[0]>r[0] and r[1]>s[1])]:
            if cond:counts[key]+=1;witnesses.setdefault(key,row)
        assert base[2]==r[2]==s[2]==0
    return {'fixture_count':256,'profile_order':['normal','worst_single_branch_outage','shared_upstream_outage'],'counts':counts,'witnesses':witnesses}
if __name__=='__main__': print(json.dumps(run(),indent=2,sort_keys=True))
