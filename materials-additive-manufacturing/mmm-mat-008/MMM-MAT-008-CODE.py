"""Dimensionless elastic-compliance sensitivity; no physical part specification."""
from fractions import Fraction as F
import itertools as it,json
def ratio(t,delta):return (t/(t+delta))**3
def run():
    rows=[]
    for t,e in it.product([F(1,2),F(1),F(2)],[F(1,20),F(1,10),F(1,5)]):
        lo,hi=ratio(t,e),ratio(t,-e)
        # relative thickness deviation, hypothetical tolerance, not printer capability
        rows.append({'nominal_mm':str(t),'absolute_error_mm':str(e),'relative_error':str(e/t),'min_compliance_ratio':str(lo),'max_compliance_ratio':str(hi),'within_20_percent':lo>=F(4,5) and hi<=F(6,5),'max_exceeds_1_5':hi>F(3,2)})
    return {'cases':len(rows),'within_20_percent':sum(r['within_20_percent'] for r in rows),'max_exceeds_1_5':sum(r['max_exceeds_1_5'] for r in rows),'rows':rows}
if __name__=='__main__':print(json.dumps(run(),indent=2))
