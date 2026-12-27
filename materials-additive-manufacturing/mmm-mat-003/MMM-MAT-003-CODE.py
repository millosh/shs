"""Ideal circular section tessellation; not a printer-resolution model."""
import math,json
def sagitta(r,n):return 2*r*math.sin(math.pi/(2*n))**2
def minimum_n(r,e):return next(n for n in range(3,1001) if sagitta(r,n)<=e)
def result():
 rows=[]
 for r in (1,2.5,5,10):
  for e in (.01,.025,.05):
   n=minimum_n(r,e)
   rows.append({"radius_mm":r,"stipulated_radial_budget_mm":e,"min_sides":n,"actual_sagitta_mm":round(sagitta(r,n),9),"model_binary_STL_bytes":84+50*(4*n-4),"fixed_32_sides_sagitta_mm":round(sagitta(r,32),9),"fixed_32_sides_pass":sagitta(r,32)<=e})
 return {"rows":rows,"assumptions":"regular inscribed polygon, ideal circular section, cap+side triangulation for size estimate; no physical print"}
if __name__=="__main__":print(json.dumps(result(),indent=2,sort_keys=True))
