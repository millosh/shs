from fractions import Fraction as F
import json
d=json.load(open('MMM-SRS-009-RESULTS.json'));rat=[F(2*j,3*i) for i in range(1,5) for j in range(1,5)]
assert d['direction_counts']=={'reverse':sum(x>1 for x in rat),'tie':sum(x==1 for x in rat),'same':sum(x<1 for x in rat)}
assert d['latent_ratio_bounds']==[str(min(rat)),str(max(rat))] and len(rat)==d['scenario_count']
print('PASS independent ratio identity; synthetic expected counts only.')
