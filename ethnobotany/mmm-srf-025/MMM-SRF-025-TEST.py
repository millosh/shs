from runpy import run_path
from pathlib import Path
m=run_path(str(Path(__file__).with_name('MMM-SRF-025-CODE.py')));a=m['run']()
# DP over positive integer compositions, using extra mass above one.
n,k=392,66;extra=n-k
lo=[0]+[10**12]*extra;hi=[0]+[-10**12]*extra
for _ in range(k):
 lo=[min(lo[s-x]+(x+1)**2 for x in range(s+1)) for s in range(extra+1)]
 hi=[max(hi[s-x]+(x+1)**2 for x in range(s+1)) for s in range(extra+1)]
assert a['sum_squares_bounds']==[lo[-1],hi[-1]]
print('PASS extrema via bounded composition dynamic programming')
