"""Artificial chronology of recorded oral witness and later derivatives."""
from itertools import product
import json
def run():
 n=valid=exclude=empty=0;w=None
 for a,b,c in product(range(6),repeat=3):
    if c<a:continue # derivative publication not before its direct witness
    n+=1
    typed=set(range(a-2,a+1))&set(range(b-2,b+1))
    naive=typed&set(range(c-2,c+1))
    if not typed:continue
    valid+=1
    if naive!=typed:
        exclude+=1
        if w is None:w={'a':a,'b':b,'c':c,'typed':sorted(typed),'naive':sorted(naive)}
    if not naive:empty+=1
 return {'fixtures':n,'typed_feasible':valid,'naive_excludes_admissible_origins':exclude,'naive_empty_despite_typed_feasible':empty,'witness':w}
if __name__=='__main__':print(json.dumps(run(),indent=2))
