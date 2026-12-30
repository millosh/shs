import json
from pathlib import Path
r=json.loads(Path(__file__.replace('TEST.py','RESULTS.json')).read_text())
# Manually transcribed role-by-language counts from three listing pages.
expected={'en':9,'fr':3,'sr':6,'sk':1}
assert r['language_row_counts']==expected and r['all_roles_all_entries']==['en'] and r['document_role_rows']==9
assert all(r['labels'][k]['nomination']==['en','fr'] for k in ('01270','01466','02104'))
assert r['labels']['02104']['consent']==['sr','sk','en']
print('PASS: manual role-language tabulation and intersection; page labels only.')
