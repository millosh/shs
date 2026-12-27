"""Synthetic cross-taxonomy translation fixture; no cultural, biological or personal data."""
from collections import Counter
import json
ROWS=tuple(zip('abcdefgh',('A',)*4+('B',)*4,('X','X','X','Y','X','Y','Y','Y')))
def run():
    counts={a:Counter(y for _,x,y in ROWS if x==a) for a in ('A','B')}
    majority={a:sorted(c,key=lambda y:(-c[y],y))[0] for a,c in counts.items()}
    candidates={a:sorted(c) for a,c in counts.items()}
    return {'classification':'invented taxonomy partitions, not field data','rows':list(ROWS),
      'counts':{a:dict(c) for a,c in counts.items()},'single_label_correct':sum(majority[a]==b for _,a,b in ROWS),
      'set_contains_target':sum(b in candidates[a] for _,a,b in ROWS),
      'ambiguous':sum(len(candidates[a])>1 for _,a,b in ROWS),'total':len(ROWS),
      'policy':'set containment retains possibilities, not exact classification; require independent context or abstain'}
if __name__=='__main__':print(json.dumps(run(),indent=2,sort_keys=True))
