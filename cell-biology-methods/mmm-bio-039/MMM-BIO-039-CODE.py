import itertools,json
from collections import defaultdict,Counter
def census():
    groups=defaultdict(list)
    for ones in itertools.combinations(range(8),4):
        a=tuple(int(i in ones) for i in range(8))
        counts=tuple(sum((x,y)==(i,j) for x,y in zip(a,a[1:])) for i,j in itertools.product((0,1),repeat=2))
        lag2=sum(a[i]==a[i+2] for i in range(6))
        longest=max(len(list(g)) for x,g in itertools.groupby(a) if x)
        groups[(a[0],a[-1],*counts)].append((''.join(map(str,a)),lag2,longest))
    out=[]
    for k,v in sorted(groups.items()):
        out.append({'key':k,'count':len(v),'lag2_counts':dict(sorted(Counter(x[1] for x in v).items())),'max_run_counts':dict(sorted(Counter(x[2] for x in v).items())),'min_lag2_witness':min(v,key=lambda x:x[1]),'max_lag2_witness':max(v,key=lambda x:x[1])})
    return out
if __name__=='__main__':print(json.dumps(census(),indent=2))
