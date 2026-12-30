import json,subprocess,sys
from fractions import Fraction as F
r=json.loads(subprocess.check_output([sys.executable,'MMM-SRL-017-CODE.py']))
assert 8413+6203+1094+282==15992==r['all_tokens']
assert sum(r['all_by_label'].values())==15992
assert r['all_by_label']=={'Fin':10169,'Inf':791,'Part':4751,'Conv':281}
assert r['excluded_labels']=={'Fin':0,'Inf':0,'Part':1095,'Conv':281}
assert 15992-14616==1376==r['excluded_by_VERB_AUX']
assert F(r['excluded_participial_fraction'])==F(1095,4751)
print('PASS: independently transcribed row totals, label totals and query-filter arithmetic.')
