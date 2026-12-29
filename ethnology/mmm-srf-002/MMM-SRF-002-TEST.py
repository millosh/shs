from itertools import combinations
import importlib.util,collections
s=importlib.util.spec_from_file_location('m','MMM-SRF-002-CODE.py');m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
fixed=[0]*8;h=collections.Counter();anyref=0
maps=[lambda x,y:(x,y),lambda x,y:(3-y,x),lambda x,y:(3-x,3-y),lambda x,y:(y,3-x),lambda x,y:(3-x,y),lambda x,y:(3-y,3-x),lambda x,y:(x,3-y),lambda x,y:(y,x)]
for ix in combinations(range(16),8):
 p=set((i//4,i%4) for i in ix);f=[{g(x,y) for x,y in p}==p for g in maps]
 for j,b in enumerate(f):fixed[j]+=b
 h[8//sum(f)]+=1;anyref+=any(f[4:])
r=m.census();assert sum(fixed)//8==r['orbits'] and dict(h)==r['orbit_sizes'] and fixed[4]==r['fixed_one_mirror'] and anyref==r['fixed_any_mirror']
print('PASS independent explicit transformations, orbit-stabilizer and Burnside count')
