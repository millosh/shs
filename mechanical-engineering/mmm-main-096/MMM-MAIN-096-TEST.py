import runpy, itertools, json
m=runpy.run_path('MMM-MAIN-096-CODE.py'); R=m['run'](); V=m['V']
groups=[{},{}]; singular=0
for u,v in itertools.product(V,repeat=2):
 x,y=(u[0]+v[0],u[1]+v[1]); d=(-y)*v[0]-(-v[1])*x
 assert d*d==625-(u[0]*v[0]+u[1]*v[1])**2
 singular+=d==0
 for g,k in zip(groups,[(x,y),(round(x/4),round(y/4))]):g.setdefault(k,set()).add(d)
assert singular==R['singular']
for g,k in zip(groups,['exact','coarse_spacing4']):
 a=R[k]; assert a['groups']==len(g) and a['mixed_sign']==sum(any(i*j<0 for i in v for j in v) for v in g.values())
 assert a['mixed_singularity']==sum(0 in v and len(v)>1 for v in g.values())
 assert a['max_abs_det_gap']==max(abs(abs(i)-abs(j)) for v in g.values() for i in v for j in v)
assert R['exact']['max_abs_det_gap']==0 and R['coarse_spacing4']['mixed_singularity']>0
print('PASS: independent Jacobian columns, dot identity, pairwise group oracle, exact versus coarse.')
