import json,pathlib
result=json.loads(pathlib.Path("MMM-SRL-012-RESULTS.json").read_text())
from collections import defaultdict
g=defaultdict(set)
for b in range(256):
 if b.bit_count()!=4:continue
 s=[(b>>k)&1 for k in range(8)]
 bgs=[sum((2*s[i]+s[i+1])==x for i in range(7)) for x in range(4)]
 k=("AB"[s[0]],"AB"[s[-1]],*bgs)
 flags=sum(1<<j for j in range(8) if any(4*s[i]+2*s[i+1]+s[i+2]==j for i in range(6)))
 g[k].add(flags.bit_count())
amb={k:v for k,v in g.items() if len(v)>1}
assert len(g)==result["summary_classes"] and len(amb)==result["ambiguous_classes"]
assert list(min(amb))==result["example_summary"] and sorted(amb[min(amb)])==result["trigram_richness"]
for w in result["witnesses"]:
 s=w["sequence"];k=(s[0],s[-1],*(sum(s[i:i+2]==x for i in range(7)) for x in ("AA","AB","BA","BB")))
 assert k==min(amb) and len(set(s[i:i+3] for i in range(6)))==w["richness"]

print("PASS: distinct deterministic oracle agrees with all reported values")
