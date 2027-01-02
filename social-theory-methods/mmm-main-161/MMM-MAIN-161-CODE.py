"""Exact synthetic binary signal/appraisal countermodel."""
from fractions import Fraction as F
from itertools import product
import json

def law(reverse=False):
    tab={str((p,a)):F(0) for p,a in product(range(2),repeat=2)}
    for root,flip in product(range(2),repeat=2):
        p,a=(root^flip,root) if reverse else (root,root^flip)
        tab[str((p,a))]+=F(1,2)*(F(1,4) if flip else F(3,4))
    return {k:str(v) for k,v in tab.items()}
def do_p(reverse,p):
    return F(1,2) if reverse else F(1,4)+F(p,2)
def main():
    return {'observational_joint':law(),'reverse_observational_joint':law(True),
        'observed_A_given_P1': '3/4','observed_A_given_P0':'1/4',
        'forward_do_P_A':[str(do_p(False,p)) for p in range(2)],
        'reverse_do_P_A':[str(do_p(True,p)) for p in range(2)],
        'effect_forward':str(do_p(False,1)-do_p(False,0)),
        'effect_reverse':str(do_p(True,1)-do_p(True,0)),
        'scope':'abstract synthetic structural models, no human data or intervention'}
if __name__=='__main__': print(json.dumps(main(),indent=2,sort_keys=True))
