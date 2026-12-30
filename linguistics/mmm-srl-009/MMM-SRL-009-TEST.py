from math import comb
from fractions import Fraction as F
import json
d=json.load(open('MMM-SRL-009-RESULTS.json'));n=8
for k in range(5):
 assert d['overlap_histogram'][str(k)]==comb(8,4)*comb(4,k)*comb(4,4-k)
 assert d['metrics'][str(k)]=={'fully_identified':k,'mean_candidate_count':str(F(k+2*(8-2*k)+4*k,8)),'uniform_guess_expected_accuracy':str(F(k,8)+F(8-2*k,16)+F(k,32))}
assert sum(d['overlap_histogram'].values())==d['assignments']
print('PASS independent binomial overlap and expectation identities.')
