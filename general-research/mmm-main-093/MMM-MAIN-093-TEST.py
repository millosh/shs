import importlib.util,itertools
s=importlib.util.spec_from_file_location('m','MMM-MAIN-093-CODE.py');m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
def feasible(y,menus):
 edges={(a,b) for a,mask in zip(y,menus) for b in range(3) if a!=b and mask>>b&1}
 if any(not(mask>>a&1) for a,mask in zip(y,menus)):return False
 remaining=set(range(3))
 while remaining:
  roots={b for b in remaining if not any(v==b and u in remaining for u,v in edges)}
  if not roots:return False
  remaining-=roots
 return True
h={y:sum(feasible(y,ms) for ms in itertools.product(range(1,8),repeat=3)) for y in itertools.product(range(3),repeat=3)}
r=m.census();assert (len(h),sum(k>1 for k in h.values()),max(h.values()),h[0,0,0])==(r['traces'],r['ambiguous'],r['max_compatible'],r['constant_trace_menus'])
print('PASS independent revealed preference graph acyclicity')
