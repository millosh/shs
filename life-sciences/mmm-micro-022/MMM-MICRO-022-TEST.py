import importlib.util,itertools,math,collections
s=importlib.util.spec_from_file_location('m','MMM-MICRO-022-CODE.py');m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
# Independently enumerate compositions by cut points and check spectrum from binomial transform.
N=18
ps={tuple(sorted(b-a for a,b in zip((0,)+c,c+(N,)))) for k in range(N) for c in itertools.combinations(range(1,N),k)}
assert ps==set(m.parts(N))
for p in ps:
    z=m.miss(p,N); assert m.inverse(N,z)==p
    # polynomial coefficients from product (1+x)^(N-a), repeated multiplication
    coeff=[0]*(N+1)
    for a in p:
        v=[1]
        for _ in range(N-a):v=[x+y for x,y in zip(v+[0],[0]+v)]
        for j,x in enumerate(v):coeff[j]+=x
    assert z==coeff
for d,row in enumerate(m.census()['prefix'],1):
    c=collections.Counter((len(p),tuple(m.miss(p,N)[:d+1])) for p in ps)
    assert (len(c),sum(v>1 for v in c.values()),max(c.values()))==(row['classes'],row['ambiguous'],row['largest'])
print('PASS: independent cut-point enumeration, polynomial-coefficient oracle and prefix class census.')
