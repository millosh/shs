import itertools,json,collections
r=json.load(open('MMM-MAIN-117-RESULTS.json'));d=collections.Counter()
# Column-first rather than row-first construction.
for cols in itertools.product(list(itertools.combinations(range(4),2)),repeat=4):
 rows=[{j for j,c in enumerate(cols) if i in c} for i in range(4)]
 if any(len(x)!=2 for x in rows):continue
 a=sum(not(set(req)-have) for req,have in zip(r['requirements'],rows));d[str(a)]+=1
assert sum(d.values())==r['assignments'] and dict(d)==r['autonomous_counts']
print('PASS: independent column-first exact incidence enumeration')
