"""Virtual decorative 4x4 grid; not a physical print model."""
import itertools,json
def solve():
    classes={};n=0
    for t in itertools.combinations(range(16),6):
        s={divmod(i,4) for i in t};seen={min(s)}
        while True:
            seen2=seen|{b for a in seen for b in s if abs(a[0]-b[0])+abs(a[1]-b[1])==1}
            if seen2==seen:break
            seen=seen2
        if seen!=s:continue
        n+=1
        edges=sum((a+1,b) in s for a,b in s)+sum((a,b+1) in s for a,b in s)
        spans=[max(q)-min(q)+1 for q in zip(*s)]
        key=','.join(map(str,[24-2*edges,*spans]))
        blocks=sum({(a,b),(a+1,b),(a,b+1),(a+1,b+1)}<=s for a in range(3) for b in range(3))
        classes.setdefault(key,{}).setdefault(blocks,t)
    return {'connected_masks':n,'classes':{k:{'complete_2x2_counts':sorted(v),'min_witness':v[min(v)],'max_witness':v[max(v)]} for k,v in sorted(classes.items())},'ambiguous_classes':sum(len(v)>1 for v in classes.values())}
if __name__=='__main__':print(json.dumps(solve(),sort_keys=True,indent=2))
