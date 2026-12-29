import itertools,json,collections
d=json.load(open('MMM-SRL-006-RESULTS.json'));h=collections.Counter()
I=[(i,j) for i in range(3) for j in range(i,3)]
for (a,A),(b,B),(c,C) in itertools.product(I,repeat=3):
    # A feasible date <= B upper -1; then A can be earliest if it can precede C upper.
    au=min(A,B-1)
    if a>au: key='infeasible'
    else: key=('A' if a<=C else '')+('C' if c<=au else '')
    h[key]+=1
assert dict(h)==d['first_possible_histogram'] and sum(h.values())==216
print('PASS: 216 independent interval-bound checks')
