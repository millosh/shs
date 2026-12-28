"""Ideal quantized ramp, not printing or measured roughness."""
from fractions import Fraction as F
from math import floor,ceil
from itertools import product
import json
def metrics(n,rise,phase,method):
    centers=[1+phase+F(rise*(2*i+1),2*n) for i in range(n)]
    quant={'floor':floor,'ceil':ceil,'nearest':lambda x:floor(x+F(1,2))}[method]
    residual=[F(quant(h))-h for h in centers]
    return sum(residual)/n,max(abs(x) for x in residual)+F(rise,2*n)
def run():
    counts={k:0 for k in ('fixtures','nearest_zero_signed_mean','nearest_zero_mean_nonzero_peak','nearest_zero_mean_peak_above_half','nearest_peak_strictly_lower_both','nearest_smaller_absmean_both','nearest_peak_above_half')}
    witnesses={};maxpeak=F(0)
    for n,r,p in product(range(2,9),range(1,9),(F(0),F(1,4),F(1,2),F(3,4))):
        vals={k:metrics(n,r,p,k) for k in ('floor','ceil','nearest')}
        q,pk=vals['nearest'];counts['fixtures']+=1
        row={'columns':n,'rise_layer_units':r,'phase':str(p),'metrics':{k:[str(x) for x in v] for k,v in vals.items()}}
        tests={'nearest_zero_signed_mean':q==0,'nearest_zero_mean_nonzero_peak':q==0 and pk>0,'nearest_zero_mean_peak_above_half':q==0 and pk>F(1,2),'nearest_peak_strictly_lower_both':all(pk<vals[k][1] for k in ('floor','ceil')),'nearest_smaller_absmean_both':all(abs(q)<abs(vals[k][0]) for k in ('floor','ceil')),'nearest_peak_above_half':pk>F(1,2)}
        for key,value in tests.items():
            if value:counts[key]+=1;witnesses.setdefault(key,row)
        if pk>maxpeak:maxpeak=pk
    return {'counts':counts,'max_nearest_peak_layer_units':str(maxpeak),'witnesses':witnesses}
if __name__=='__main__':print(json.dumps(run(),indent=2,sort_keys=True))
