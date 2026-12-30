from fractions import Fraction as F
import json
d=json.load(open('MMM-SRS-008-RESULTS.json'));a=d['years']['2011'];b=d['years']['2022'];n0,n1=a['total'],b['total'];i0,i1=a['illiterate'],b['illiterate']
assert a['literate']+i0==n0 and b['literate']+i1==n1
# Alternate sequential substitutions, average two orders.
q01=F(n0*i1,n1);q10=F(n1*i0,n0)
size=((q10-i0)+(i1-q01))/2;rate=((q01-i0)+(i1-q10))/2
assert size==F(d['symmetric_size_component']['exact']) and rate==F(d['symmetric_rate_component']['exact']) and size+rate==i1-i0
assert F(d['size_share_percent_of_count_decline']['exact'])+F(d['rate_share_percent_of_count_decline']['exact'])==100
assert round(100*i0/n0,2)==1.96 and round(100*i1/n1,2)==0.63
print('PASS two-path substitution oracle and exact source count/percentage cross-check.')
