import itertools,json,collections
r=json.load(open('MMM-MAIN-116-RESULTS.json'));ws=set()
for cuts in itertools.combinations(range(1,15),4):ws.add(tuple(sorted(b-a for a,b in zip((0,)+cuts,cuts+(15,)))))
d=collections.defaultdict(set)
for w in ws:
 totals=[0]*6;s=[0]*5
 for k in range(6):
  for c in itertools.combinations(range(5),k):
   total=sum(w[i] for i in c)
   if total>=8:totals[k]+=1
   else:
    for i in set(range(5))-set(c):s[i]+=total+w[i]>=8
 d[','.join(map(str,totals))].add(tuple(s))
assert len(ws)==r['games'] and d=={k:{tuple(p['swing_counts']) for p in v['profiles']} for k,v in r['classes'].items()}
print('PASS: independent positive composition and subset-extension oracle')
