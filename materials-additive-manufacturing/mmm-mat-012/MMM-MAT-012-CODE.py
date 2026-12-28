"""Ideal 2D digital triangle vertex snapping; no physical printing."""
from itertools import product
import json
FACETS=[((0,0),(4,0),(0,4)),((0,0),(5,1),(4,1)),((0,0),(4,3),(5,4)),((0,0),(5,2),(7,3)),((0,0),(6,1),(1,2)),((0,0),(4,4),(1,2))]
def snap(v):return (v+2)//4*4
def area(t):
    (x,y),(a,b),(c,d)=t
    return (a-x)*(d-y)-(b-y)*(c-x)
def facet(t,s,px,py):return tuple((x*s+px,y*s+py) for x,y in t)
def quant(t):return tuple((snap(x),snap(y)) for x,y in t)
def run():
    rows=[]; total={"degenerate":0,"flipped":0,"positive":0}
    for i,s in product(range(len(FACETS)),range(1,5)):
        c={"degenerate":0,"flipped":0,"positive":0};max_error=0;orig=area(facet(FACETS[i],s,0,0))
        assert orig>0
        for x,y in product(range(4),repeat=2):
            a=area(quant(facet(FACETS[i],s,x,y)));k="degenerate" if a==0 else "flipped" if a<0 else "positive"
            c[k]+=1;total[k]+=1;max_error=max(max_error,abs(a-orig))
        rows.append({"facet":i,"scale":s,"area2_original_units2":orig,"max_abs_area2_error_units2":max_error,"counts":c})
    return {"grid_pitch_units":4,"cases":sum(total.values()),"counts":total,"rows":rows}
if __name__=="__main__":print(json.dumps(run(),indent=2,sort_keys=True))
