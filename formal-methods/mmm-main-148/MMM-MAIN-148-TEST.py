import runpy
from fractions import Fraction as F
m=runpy.run_path('MMM-MAIN-148-CODE.py')
# Enumerate all complete ordered policies independently; evaluate costs scenario by scenario.
for k,row in enumerate(m['table']()):
    states=[(a,b) for (a,b),n in zip(((0,0),(1,0),(0,1),(1,1)),(k,4-k,4-k,k)) for _ in range(n)]
    policies=[(),(0,),(1,),(0,1),(1,0)]
    def cost(s,p):
        paid=0
        for i in p:
            paid+=1
            if s[i]:return paid+1
        return paid+4
    vals=[F(sum(cost(s,p) for s in states),len(states)) for p in policies]
    assert min(vals)==F(row['optimum_cost'])
    assert F(row['after_first_invalid_cost'])==min(F(4),F(1)+F(4-k,4)+F(k,4)*4)
assert [r['optimum_cost'] for r in m['table']()]==['5/2','23/8','13/4','7/2','7/2']
print('PASS: all five joint distributions, 25 policy costs, conditional branch and exact expected optima.')
