"""Ideal modular label token volume comparison; no printer control or CAD."""
import itertools as it,json,collections
def volume(B,C,g,h,k):return (k+1)*(B+C),B+g+(k+1)*(C+h)
def first(B,g,h):return None if B<=h else (g+h)//(B-h)+1
def run():
    rows=[];counts=collections.Counter()
    for B,C,g,h in it.product((20,40,80),(10,20),(0,5,10),(0,5,20,40)):
        savings=[]
        for k in range(9):
            m,n=volume(B,C,g,h,k);d=m-n;savings.append(d);counts['positive' if d>0 else 'zero' if d==0 else 'negative']+=1
        rows.append({'B':B,'C':C,'g':g,'h':h,'first_strict_saving':first(B,g,h),'saving_k0_to_8':savings})
    return {'units':'ideal cubic millimetres','parameter_cases':len(rows),'workload_cases':sum(counts.values()),'counts':dict(counts),'ever_strict_saving':sum(r['first_strict_saving'] is not None for r in rows),'within_grid_strict_saving':sum(r['first_strict_saving'] is not None and r['first_strict_saving']<=8 for r in rows),'rows':rows}
if __name__=='__main__':print(json.dumps(run(),indent=2))
