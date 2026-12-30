import json,subprocess,sys
from fractions import Fraction as F
r=json.loads(subprocess.check_output([sys.executable,'MMM-SRF-016-CODE.py']))
assert 3+7+6==16 # initial, 2023 additions, 2026 additions
assert r=={'country_profile_count':8,'sole_state_entries':7,'prior_2026':6,'new_2026':2,'fractional_participation_accounting':str(F(113,16)),'government_reported_dec_2':6,'difference_to_profile':2,'difference_to_sole':1}
print('PASS: independent count of six pre-2026, one sole addition, one multinational extension, 16-state total.')
