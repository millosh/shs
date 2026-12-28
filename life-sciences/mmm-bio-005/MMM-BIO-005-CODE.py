"""Exact arithmetic/geometric ranking of artificial positive marker triplets."""
import itertools as it,json,math,collections
def sign(x):return (x>0)-(x<0)
def run():
    xs=list(it.combinations_with_replacement(range(1,5),3)); counts=collections.Counter();examples={}
    for a,b in it.product(xs,repeat=2):
        s,p=sign(sum(a)-sum(b)),sign(math.prod(a)-math.prod(b))
        k=f'{s},{p}';counts[k]+=1
        if k not in examples:examples[k]={'a':a,'b':b,'sums':[sum(a),sum(b)],'products':[math.prod(a),math.prod(b)]}
    return {'triplets':len(xs),'ordered_pairs':len(xs)**2,'counts':dict(sorted(counts.items())),'strict_reversals':counts['-1,1']+counts['1,-1'],'arithmetic_only_ties':counts['0,-1']+counts['0,1'],'geometric_only_ties':counts['-1,0']+counts['1,0'],'examples':examples}
if __name__=='__main__':print(json.dumps(run(),indent=2))
