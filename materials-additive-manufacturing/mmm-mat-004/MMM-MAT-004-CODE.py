"""Idealized discrete layer-count bound; no slicing, printing, calibration."""
from fractions import Fraction as F
import json
H=(F(1,10),F(1,8),F(1,5),F(1,4)) # mm; hypothetical available heights
def evaluate(normals,epsilon):
    # Each planar band is 1 mm high. Allowed layers exactly tile each band.
    eligible=[[h for h in H if h*n<=epsilon and (1/h).denominator==1] for n in normals]
    if any(not a for a in eligible): return {"feasible":False}
    adaptive=[max(a) for a in eligible]; common=max(set.intersection(*map(set,eligible)))
    na=sum(int(1/h) for h in adaptive); nu=len(normals)*int(1/common)
    return {"feasible":True,"normal_cosines":[str(n) for n in normals],"epsilon_mm":str(epsilon),
            "adaptive_layer_heights_mm":list(map(str,adaptive)),"adaptive_count":na,
            "uniform_height_mm":str(common),"uniform_count":nu,"layer_count_saved":nu-na,
            "layer_count_fraction_saved":str(F(nu-na,nu)),
            "max_adaptive_cusp_mm":str(max(h*n for h,n in zip(adaptive,normals)))}
def main():
    return {"scope":"ideal planar-band model with no layer crossing, no physical measured result",
            "layer_heights_mm":list(map(str,H)),"band_height_mm":1,
            "cases":[evaluate(ns,e) for ns,e in [
                ((F(1,5),F(3,5),F(4,5)),F(1,10)),
                ((F(4,5),)*3,F(1,10)),
                ((F(1,5),F(3,5),F(4,5)),F(1,20))]]}
if __name__=="__main__":print(json.dumps(main(),indent=2,sort_keys=True))
