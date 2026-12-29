import importlib.util,pathlib,itertools,collections
p=pathlib.Path(__file__).parent;s=importlib.util.spec_from_file_location('study',p/'MMM-MICRO-017-CODE.py');m=importlib.util.module_from_spec(s);s.loader.exec_module(m);r=m.run()
# Cross multiplication gives affine numerator; use integer doubled counts
h=collections.Counter();ed=er=0
for a,b in itertools.combinations([(x,y) for x in range(7) for y in range(7) if x+y],2):
 vals=[(2*a[0]+c)*(2*b[1]+c)-(2*b[0]+c)*(2*a[1]+c) for c in (1,2,4)]
 k=tuple((v>0)-(v<0) for v in vals);h[k]+=1
 if sum(a)==sum(b):ed+=1;er+=(-1 in k and 1 in k)
assert h=={tuple(x['signs']):x['count'] for x in r['sign_histogram']}
assert ed==r['equal_depth_comparisons'] and er==r['equal_depth_reversals']==0
assert r['strict_reversals']>0 and r['equal_raw_ratio_reversals']==0
print('PASS: integer cross-product oracle; exact equal-depth boundary; strict reversal witness')
