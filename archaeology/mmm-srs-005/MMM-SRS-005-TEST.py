import runpy,itertools
m=runpy.run_path('MMM-SRS-005-CODE.py');r=m['run']();g={}
for a,b in itertools.product(range(1,13),repeat=2):
 # n vessels can account for s fragments iff n <= s <= 3n, with 1..4 vessels.
 ranks={(i>j)-(i<j) for i,j in itertools.product(range(1,5),repeat=2) if i<=a<=3*i and j<=b<=3*j}
 assert ranks;g[a,b]=ranks
assert len(g)==r['shard_count_pairs'] and sum(len(v)>1 for v in g.values())==r['ambiguous_rank_pairs'] and sum(-1 in v and 1 in v for v in g.values())==r['opposite_rank_pairs'] and sorted(g[6,4])==r['example_possible_ranks']
print('PASS: independent integer interval oracle for all 144 observed fragment-count pairs.')
