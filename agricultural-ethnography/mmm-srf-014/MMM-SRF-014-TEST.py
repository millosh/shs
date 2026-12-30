from fractions import Fraction as F
import json
r=json.load(open('MMM-SRF-014-RESULTS.json'));lo,hi=map(F,r['conditional_q_range'])
for case in r['hypothetical_selection_ratio_cases']:
 k=case['r']
 # Independent odds identity, q odds = r * population odds
 for p,q in zip(map(F,case['range']),[lo,hi]):assert k*p/(1-p)==q/(1-q)
 assert k*F(case['center'])/(1-F(case['center']))==F(86,14)
print('PASS: exact odds-ratio inversion; no empirical selection ratio assumed')
