import json
d=json.load(open('MMM-MAIN-103-RESULTS.json'));counts=[0,0,0,0]
for a in range(6):
 for b in range(6):
  for c in range(a,6):
   counts[0]+=1;l=max(a,b)-2;u=min(a,b)
   if l>u:continue
   counts[1]+=1
   ll=max(l,c-2);uu=min(u,c)
   counts[2]+=ll>l or uu<u
   counts[3]+=ll>uu
assert counts==[d[k] for k in ('fixtures','typed_feasible','naive_excludes_admissible_origins','naive_empty_despite_typed_feasible')]
print('PASS: independent interval intersection checks for all 126 ordered fixtures')
