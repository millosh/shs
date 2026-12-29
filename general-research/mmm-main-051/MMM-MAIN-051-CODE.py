"""Synthetic outcomes only; no model invocation or policy."""
from itertools import product
from collections import defaultdict
import json
def calculate():
    g=defaultdict(list)
    for r in product('CWA',repeat=4):
     for u in product('UA',repeat=2):
      # C correct supported, W incorrect, A abstain, U unsupported response.
      ans=sum(x!='A' for x in r+u);correct=r.count('C')
      g[(ans,correct)].append(u.count('U'))
    rows=[dict(answered=k[0],correct=k[1],profiles=len(v),unsupported_min=min(v),unsupported_max=max(v)) for k,v in sorted(g.items())]
    return dict(profiles=324,pooled_count_cells=len(rows),ambiguous_cells=sum(x['unsupported_min']!=x['unsupported_max'] for x in rows),profiles_in_ambiguous_cells=sum(x['profiles'] for x in rows if x['unsupported_min']!=x['unsupported_max']),max_unsupported_spread=max(x['unsupported_max']-x['unsupported_min'] for x in rows),rows=rows)
if __name__=='__main__':print(json.dumps(calculate(),indent=2,sort_keys=True))
