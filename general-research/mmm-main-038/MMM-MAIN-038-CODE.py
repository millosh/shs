"""Synthetic permission-chain audit; not an ODRL evaluator or legal advice."""
from itertools import product
from collections import Counter
import json
def chain(seq):
    return 'D' if 'D' in seq else 'U' if 'U' in seq else 'G'
def alternatives(paths):
    s=[chain(p) for p in paths]
    return 'G' if 'G' in s else 'U' if 'U' in s else 'D'
def run():
    pairs=list(product('GDU',repeat=3))
    return {'states':len(pairs),'qualified_status':dict(sorted(Counter(map(chain,pairs)).items())),
      'naive_any_grant':sum('G' in p for p in pairs),
      'naive_false_release':sum('G' in p and chain(p)!='G' for p in pairs),
      'cross_path_fixture':{'paths':[['G','D','G'],['D','G','G']], 'qualified':alternatives([['G','D','G'],['D','G','G']]),'naive_stagewise':all(any(p[j]=='G' for p in [['G','D','G'],['D','G','G']]) for j in range(3))},
      'separate_purpose_fixture':{'inspect':chain('GGG'),'redistribute':chain('GUG')}}
if __name__=='__main__':print(json.dumps(run(),indent=2,sort_keys=True))
