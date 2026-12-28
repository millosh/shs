"""Artificial anonymous three-label community beta dissimilarity audit."""
import itertools as it, fractions as fr, collections,json
F=fr.Fraction
def vectors(n=6):return [(a,b,n-a-b) for a in range(n+1) for b in range(n-a+1)]
def distances(a,b):
    A={i for i,v in enumerate(a) if v};B={i for i,v in enumerate(b) if v}
    return F(len(A|B)-len(A&B),len(A|B)),F(sum(abs(x-y) for x,y in zip(a,b)),sum(a)+sum(b))
def sign(a,b):return (a>b)-(a<b)
def run():
    xs=vectors();c=collections.Counter();examples={};same_support_unequal=0
    for a,b in it.product(xs,repeat=2):
        j,bc=distances(a,b);same_support_unequal+=j==0 and bc>0
    for a,b,d in it.product(xs,repeat=3):
        j1,bc1=distances(a,b);j2,bc2=distances(a,d)
        k=f'{sign(j1,j2)},{sign(bc1,bc2)}';c[k]+=1
        if k not in examples:examples[k]={'reference':a,'sample_b':b,'sample_c':d,'J':[str(j1),str(j2)],'BC':[str(bc1),str(bc2)]}
    return {'vectors':len(xs),'ordered_pair_count':len(xs)**2,'same_support_nonzero_abundance_dissimilarity_pairs':same_support_unequal,'anchored_ordered_comparisons':len(xs)**3,'counts':dict(sorted(c.items())),'strict_reversals':c['1,-1']+c['-1,1'],'examples':examples}
if __name__=='__main__':print(json.dumps(run(),indent=2))
