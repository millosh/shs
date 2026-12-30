import json,subprocess,sys,pathlib
r=json.loads(subprocess.check_output([sys.executable,str(pathlib.Path(__file__).with_name('MMM-SRL-015-CODE.py'))]))
d=r['case_counts'];N=r['case_annotated'];s=r['singular_among_case_annotated'];g=d['Gen'];n=d['Nom'];o=N-g-n
# Allocate to ascending/descending linear objective coefficients (-1,0,+1).
def greedy(order):
 rem=s;z={}
 for k,c in order:z[k]=min(c,rem);rem-=z[k]
 assert rem==0
 return z['Gen']-z['Nom']
assert r['difference_bounds']==[greedy([('Nom',n),('Other',o),('Gen',g)]),greedy([('Gen',g),('Other',o),('Nom',n)])]
for z,b in zip(r['endpoint_singular_allocations'],r['difference_bounds']):
 assert sum(z.values())==s and set(z)==set(d) and all(0<=v<=d[k] for k,v in z.items()) and z['Gen']-z['Nom']==b
print('PASS: independent linear allocation bound and endpoint feasibility.')
