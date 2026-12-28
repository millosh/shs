"""Finite shared-resource score game, no actual governance or allocations."""
import itertools as it,json,collections
STATES=list(it.product(range(3),repeat=3))
def excess(x,r):return max(0,sum(x)-r)
def welfare(x,b,r,c):return sum(v*y for v,y in zip(b,x))-3*c*excess(x,r)
def payoff(i,x,b,r,c,adjusted=False):
    e=excess(x,r);u=b[i]*x[i]-c*e
    return u-2*c*(e-max(0,sum(x)-x[i]-r)) if adjusted else u
def equilibria(b,r,c,adjusted):
    return [x for x in STATES if all(payoff(i,x,b,r,c,adjusted)>=payoff(i,x[:i]+(v,)+x[i+1:],b,r,c,adjusted) for i in range(3) for v in range(3))]
def run():
    counts=collections.Counter();witness={}
    for b,r,c in it.product(it.product(range(1,5),repeat=3),range(1,5),range(1,4)):
        opt=max(welfare(x,b,r,c) for x in STATES)
        vals=[]
        for k in [False,True]:
            eq=equilibria(b,r,c,k);assert eq
            w=[welfare(x,b,r,c) for x in eq];v=(max(w),min(w));vals.append(v)
            label='adjusted' if k else 'private'
            counts[label+'_all_optimal']+=min(w)==opt
            counts[label+'_some_optimal']+=max(w)==opt
            counts[label+'_none_optimal']+=max(w)<opt
            counts[label+'_inefficient_equilibria']+=sum(t<opt for t in w)
            counts[label+'_equilibria']+=len(eq)
            counts[label+'_max_gap']=max(counts[label+'_max_gap'],opt-min(w))
            if min(w)<opt and label not in witness:
                witness[label]={'benefits':b,'r':r,'c':c,'optimum':opt,'equilibria':eq,'welfare':w}
        counts['adjusted_worst_improves']+=vals[1][1]>vals[0][1]
        counts['adjusted_worst_worsens']+=vals[1][1]<vals[0][1]
        counts['cases']+=1
    return {'counts':dict(sorted(counts.items())),'witness':witness}
if __name__=='__main__':print(json.dumps(run(),indent=2))
