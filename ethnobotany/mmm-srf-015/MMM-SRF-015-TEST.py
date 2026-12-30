import json,subprocess,sys,pathlib,decimal
r=json.loads(subprocess.check_output([sys.executable,str(pathlib.Path(__file__).with_name('MMM-SRF-015-CODE.py'))]))
D=decimal.Decimal
def h(q,n):
 return [k for k in range(n+1) if (D(k)/D(n)).quantize(D('0.01'),rounding=decimal.ROUND_HALF_UP)==D(q)/100]
q=r['abstract_hundredths'];assert all(h(x,34)==r['counts_conditioned_on_34'][str(x)] for x in q)
assert h(30,34)==r['table_alternative_counts_on_34']
assert [n for n in range(1,35) if all(h(x,n) for x in q)]==r['denominators_1_to_34_all_abstract']
assert [n for n in range(1,35) if all(h(x,n) for x in q+[30])]==r['denominators_1_to_34_including_alternative']
print('PASS: independent Decimal rounding enumeration.')
