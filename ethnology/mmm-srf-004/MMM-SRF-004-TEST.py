import runpy
m=runpy.run_path('MMM-SRF-004-CODE.py');R=m['run']();n=0
# The coefficient of each two-slot sum is 1,2,3,4,3,2,1.
for t in range(7,11):
 w={a:(4-abs(a-5))*(4-abs(t-a-5)) for a in range(2,9) if 2<=t-a<=8}; k=R['by_elapsed'][t]
 assert k['allocations']==sum(w.values()) and k['active_range']==[min(w),max(w)];n+=sum(w.values())
assert n==R['eligible']
print('PASS: independent triangular-coefficient convolution for four elapsed totals.')
