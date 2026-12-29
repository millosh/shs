import importlib.util,pathlib
p=pathlib.Path(__file__).parent;s=importlib.util.spec_from_file_location('study',p/'MMM-MAT-036-CODE.py');m=importlib.util.module_from_spec(s);s.loader.exec_module(m);r=m.run()
# Independent integer quotient/remainder nearest-even algorithm.
def Q(n,d):
 a,b=divmod(n,d);return a+int(2*b>d or (2*b==d and a%2==1))
def f(n):return Q(3*Q(2*n,3),4)
def g(n):return Q(n,2)
for row in r['rows']:
 x,w=row['x'],row['w'];a,b=f(x+w)-f(x),g(x+w)-g(x)
 assert a==row['sequential']>=0 and b==row['direct']>=0 and a-b==row['delta']
 assert abs(a-b)<=2 # each endpoint differs by at most 1
assert len(r['rows'])==512 and r['seq_collapsed_direct_nonzero']>0 and r['direct_collapsed_seq_nonzero']>0
print('PASS: integer nearest-even oracle; bounded interval disagreement; both collapse witnesses')
