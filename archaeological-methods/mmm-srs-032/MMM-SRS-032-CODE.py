"""Anonymous hypothetical chronological gap and duration margins."""
from itertools import permutations
from collections import Counter
import json
gaps=[5,10,15,20,25];durs=[3,6,9,12,15]
h=Counter();w={}
for d in permutations(durs):
    k=sum(g>t for g,t in zip(gaps,d))
    h[k]+=1;w.setdefault(k,d)
print(json.dumps({'hypothetical_gaps':gaps,'hypothetical_durations':durs,'histogram':[{'strictly_after_count':k,'couplings':h[k],'witness':w[k]} for k in sorted(h)],'minimum_fraction':min(h)/5,'maximum_fraction':max(h)/5},indent=2))
