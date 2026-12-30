"""Finite anonymous category composition: exact all-category detection at depth four."""
import itertools,json,math
def solve():
    classes={}
    count=0
    for x in itertools.combinations_with_replacement(range(1,10),4):
        if sum(x)!=12: continue
        count+=1
        s=sum(v*v for v in x)
        classes.setdefault(s,{}).setdefault(math.prod(x),x)
    return {'denominator':math.comb(12,4),'spectra':count,'classes':{str(k):{'successful_subsets':sorted(v),'min_witness':v[min(v)],'max_witness':v[max(v)]} for k,v in sorted(classes.items())},'ambiguous_classes':sum(len(v)>1 for v in classes.values())}
if __name__=='__main__':print(json.dumps(solve(),sort_keys=True,indent=2))
