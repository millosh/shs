"""Finite-state, offline reference for independent research adoption; no I/O or action executor."""
from dataclasses import dataclass, asdict, replace
from collections import deque
import json
ACTORS=('P','R','C')  # proposed by P; R/C can review; C affected only for shared scope
ACTIONS=('review','pilot','defer','decline','assent','withdraw','test_pass','test_fail','adopt','revert')
@dataclass(frozen=True)
class State:
    phase:str='proposed'
    reviewer:str=''
    assent:tuple=()
    test:str=''
def required(shared):return ('C','P') if shared else ('P',)
def step(s,actor,action,shared,authorized,*,mutant=None):
    if actor not in ACTORS or action not in ACTIONS:return None
    p=s.phase
    if action=='review' and p=='proposed' and (actor!='P' or mutant=='self_review'):
        return replace(s,phase='reviewed',reviewer=actor)
    if action in ('defer','decline') and p in ('proposed','reviewed') and actor=='P':
        return replace(s,phase='deferred' if action=='defer' else 'declined')
    if action=='pilot' and p=='reviewed' and actor=='P' and authorized:
        return replace(s,phase='pilot')
    if action in ('assent','withdraw') and p in ('reviewed','pilot','tested') and actor in required(shared):
        a=set(s.assent)
        if action=='assent' and actor not in a:a.add(actor)
        elif action=='withdraw' and actor in a:a.remove(actor)
        else:return None
        return replace(s,assent=tuple(sorted(a)))
    if action in ('test_pass','test_fail') and p=='pilot' and actor==s.reviewer:
        return replace(s,phase='tested',test='pass' if action=='test_pass' else 'fail')
    if action=='adopt' and p=='tested' and actor=='P' and authorized and (s.test=='pass' or mutant=='failed_test') and (s.assent==required(shared) or mutant=='ignore_consent'):
        return replace(s,phase='adopted')
    if action=='revert' and p in ('pilot','tested','adopted') and actor in required(shared):
        return replace(s,phase='reverted')
    return None
def violations(s,shared,authorized):
    bad=[]
    if s.reviewer=='P':bad.append('self-review')
    if s.phase in ('pilot','tested','adopted') and not authorized:bad.append('authority')
    if s.phase=='adopted' and (s.reviewer not in ('R','C') or s.test!='pass' or s.assent!=required(shared)):bad.append('adoption-gate')
    return bad
def explore(shared,authorized,mutant=None):
    start=State(); seen={start:[]}; todo=deque([start]); arcs=0;bad=[]
    while todo:
        s=todo.popleft()
        for v in violations(s,shared,authorized):bad.append({'invariant':v,'trace':seen[s]})
        for a in ACTORS:
            for op in ACTIONS:
                t=step(s,a,op,shared,authorized,mutant=mutant)
                if t is None:continue
                arcs+=1
                if t not in seen:seen[t]=seen[s]+[[a,op]];todo.append(t)
    return seen,arcs,bad
def run():
    rows=[]
    for shared in (False,True):
        for authorized in (False,True):
            seen,arcs,bad=explore(shared,authorized)
            rows.append({'shared':shared,'preexisting_authority':authorized,'states':len(seen),'arcs':arcs,
                        'adopted':sum(s.phase=='adopted' for s in seen),'violations':bad})
    mutants={}
    for m in ('self_review','failed_test','ignore_consent'):
        _,_,bad=explore(True,True,m)
        mutants[m]={'caught':bool(bad),'shortest_counterexample':min(bad,key=lambda x:len(x['trace'])) if bad else None}
    return {'classification':'synthetic finite-state model, no live workflow or human trial','configurations':rows,'mutants':mutants}
if __name__=='__main__':print(json.dumps(run(),indent=2,sort_keys=True))
