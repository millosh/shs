"""Site-weight sensitivity of bounded aggregate scores; no genomic data."""
import json,math
from fractions import Fraction
def extrema(total,sites,known):
    """DP over unknown positive site counts; scaled total variation numerator."""
    assert sites>1 and total-known>=sites-1
    remaining=total-known; u=sites-1
    dp={0:(0,[],0,[])}
    for step in range(u):
        nxt={}
        for used,(mn,mnw,mx,mxw) in dp.items():
            for n in range(1,remaining-used-(u-step-1)+1):
                score=abs(sites*n-total); key=used+n
                cand=(mn+score,mnw+[n],mx+score,mxw+[n])
                if key not in nxt:nxt[key]=cand
                else:
                    a,b,c,d=nxt[key]
                    nxt[key]=(cand[0],cand[1],c,d) if cand[0]<a else (a,b,c,d)
                    a,b,c,d=nxt[key]
                    if cand[2]>c:nxt[key]=(a,b,cand[2],cand[3])
        dp=nxt
    a,b,c,d=dp[remaining]
    base=abs(sites*known-total)
    return Fraction(a+base,2*total*sites),[known]+b,Fraction(c+base,2*total*sites),[known]+d
def results():
    total,sites,known=136,20,57
    lo,lw,hi,hw=extrema(total,sites,known)
    return {"source_aggregates":{"new_genome_wide_individuals":total,"sites":sites,"Viminacium":known,"Viminacium_necropolises":6},
            "sample_weight_Viminacium":str(Fraction(known,total)),"equal_site_weight":str(Fraction(1,sites)),
            "difference":str(Fraction(known,total)-Fraction(1,sites)),
            "possible_ordered_positive_allocations_of_other_sites":math.comb(total-known-1,sites-2),
            "tv_lower":str(lo),"tv_upper":str(hi),"lower_witness_counts":lw,"upper_witness_counts":hw,
            "scope":"hypothetical site-level scores in [0,1]; bounds across unknown positive allocations; not inference about the study's actual estimates, no individual data"}
if __name__=="__main__": print(json.dumps(results(),sort_keys=True,indent=2))
