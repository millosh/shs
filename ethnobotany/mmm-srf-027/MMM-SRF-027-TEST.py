import importlib.util
from pathlib import Path
s=importlib.util.spec_from_file_location('q',Path(__file__).with_name('MMM-SRF-027-CODE.py'));m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
h=m.calc();ref=set()
# Iterate degree histograms; constructive bipartite realization by highest residual degrees.
for d3 in range(27):
    for d2 in range(40):
        d1=78-3*d3-2*d2;d0=78-d3-d2-d1
        if min(d1,d0)<0:continue
        remaining=[42,22,14]
        for degree in [3]*d3+[2]*d2+[1]*d1:
            remaining.sort(reverse=True)
            for i in range(degree):remaining[i]-=1
        if remaining==[0,0,0]:ref.add((d0,d1,d2,d3))
assert set(h)==ref
assert all(n0==n2+2*n3 for n0,n1,n2,n3 in ref)
# Independent constraints: largest column <= n_nonempty, two largest <= total degree minus degree-three rows.
assert ref=={(n2+2*n3,78-2*n2-3*n3,n2,n3) for n3 in range(15) for n2 in range(79) if 78-2*n2-3*n3>=0 and n2+2*n3<=36}
print('PASS: exact profile set by constructive degree assignment and independent conjugate-degree inequalities; identity holds for every profile.')
