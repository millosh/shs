"""Ideal 1D cross-section digital sampling; no physical dimensions or print instructions."""
from itertools import product
import json
P=8
def counts(a,b,c,phase):
    ends=(0,a,a+b,a+b+c)
    grid=range(phase,ends[-1],P)
    return [sum(lo<=x<hi for x in grid) for lo,hi in zip(ends,ends[1:])]
def run():
    c={"all_three_visible":0,"not_all_visible":0,"triplets_some_phase":0,"triplets_no_phase":0,"triplets_all_phases":0};hist={};w=None
    for a,b,d in product(range(1,9),repeat=3):
        ok=sum(all(counts(a,b,d,p)) for p in range(8))
        c["all_three_visible"]+=ok;c["not_all_visible"]+=8-ok
        c["triplets_some_phase" if ok else "triplets_no_phase"]+=1;c["triplets_all_phases"]+=ok==8
        hist[str(ok)]=hist.get(str(ok),0)+1
        if ok==0 and w is None:w={"widths":[a,b,d],"counts_by_phase":[counts(a,b,d,p) for p in range(8)]}
    return {"pitch_units":P,"triplets":512,"phase_cases":4096,"counts":c,"visible_phase_histogram":hist,"no_common_phase_witness":w}
if __name__=="__main__":print(json.dumps(run(),indent=2,sort_keys=True))
