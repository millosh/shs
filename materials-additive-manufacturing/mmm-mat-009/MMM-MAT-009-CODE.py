"""Ideal open decorative cuboid geometry; no manufacturing instructions."""
from fractions import Fraction as F
import itertools as it,json
def volumes(L,t):
    return L**3,(L-2*t)**2*(L-t)
def run():
    rows=[]
    for L,t in it.product((F(4),F(6),F(8),F(12)),(F(1,2),F(1),F(3,2))):
        solid,void=volumes(L,t);shell=solid-void
        rows.append({'outer_mm':str(L),'assumed_wall_mm':str(t),'outer_mm3':str(solid),'void_mm3':str(void),'shell_mm3':str(shell),'shell_fraction':str(shell/solid),'over_half_solid':2*shell>solid})
    return {'cases':len(rows),'over_half_solid':sum(r['over_half_solid'] for r in rows),'rows':rows}
if __name__=='__main__':print(json.dumps(run(),indent=2))
