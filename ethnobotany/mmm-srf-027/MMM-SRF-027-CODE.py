"""Three documented nonmedical category margins, aggregate incidence only."""
import json
from collections import Counter
N,A,B,C=78,42,22,14
def calc():
    counts=Counter()
    # t: triple, x/y/z: exactly AB/AC/BC.
    for t in range(C+1):
        for x in range(min(A,B)-t+1):
            for y in range(min(A-t-x,C-t)+1):
                for z in range(min(B-t-x,C-t-y)+1):
                    a,b,c=A-t-x-y,B-t-x-z,C-t-y-z
                    if min(a,b,c)<0:continue
                    n1=a+b+c;n2=x+y+z;n3=t;n0=N-n1-n2-n3
                    if n0>=0:counts[(n0,n1,n2,n3)]+=1
    return counts
if __name__=='__main__':
    h=calc();print(json.dumps({'scope':'anonymous binary use-category incidence with published margins, not actual individual rows','margins':[A,B,C],'frame':N,'feasible_atom_tables':sum(h.values()),'multiplicity_profiles':len(h),'ranges':{f'exactly_{i}':[min(q[i] for q in h),max(q[i] for q in h)] for i in range(4)},'zero_vs_multicategory_identity_all':all(q[0]==q[2]+2*q[3] for q in h),'profiles':[{'n0_n1_n2_n3':q,'atom_tables':v} for q,v in sorted(h.items())]},indent=2))
