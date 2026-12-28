"""Bounded nonanticipatory setup scheduling fixture; synthetic units only."""
import itertools,json
# (work at stage one, work at stage two, family)
JOBS={'A':(1,7,'X'),'B':(2,6,'Y'),'C':(3,5,'X'),'D':(6,2,'Y'),'E':(7,1,'X')}
def johnson():
    a=sorted((k for k,v in JOBS.items() if v[0]<=v[1]),key=lambda k:(JOBS[k][0],k))
    b=sorted((k for k,v in JOBS.items() if v[0]>v[1]),key=lambda k:(-JOBS[k][1],k))
    return tuple(a+b)
def makespan(order,s):
    t1=t2=0; prev=None;changes=0
    for k in order:
        a,b,f=JOBS[k];t1+=a
        change=prev is not None and prev!=f;changes+=change
        t2=max(t1,t2)+b+s*change
        prev=f
    return t2,changes
def main():
    orders=list(itertools.permutations(JOBS)); base=johnson(); rows=[]
    for s in range(7):
        scores=[(makespan(o,s)[0],o) for o in orders]; best,order=min(scores)
        j,c=makespan(base,s);_,optc=makespan(order,s)
        rows.append({'setup':s,'baseline_order':''.join(base),'baseline_makespan':j,'baseline_changes':c,'optimal_order':''.join(order),'optimal_makespan':best,'optimal_changes':optc,'gap':j-best,'optimal_order_count':sum(t==best for t,o in scores)})
    return {'jobs':JOBS,'classification':'deterministic finite permutation-flow-shop model, no measured operation','orders_per_case':len(orders),'rows':rows}
if __name__=='__main__':print(json.dumps(main(),indent=2))
