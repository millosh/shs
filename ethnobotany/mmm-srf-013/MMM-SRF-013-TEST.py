"""Independent integer rounding bounds, no reconstruction of individual records."""
import json
r=json.load(open('MMM-SRF-013-RESULTS.json'));n=r['reported_total'];p=r['reported_percent_tenths'];c=r['category_counts']
# Round one-decimal percentages using integer half-up arithmetic.
def round10(x,d):return (2000*x+d)//(2*d)
ds=[[d for d in range(x,n+1) if round10(x,d)==y] for x,y in zip(c,p)]
assert ds==r['possible_denominators_by_count']
assert not set(ds[0])&set(ds[1])
assert [list((a,n-a)) for a in range(n+1) if [round10(a,n),round10(n-a,n)]==p]==r['compatible_binary_counts_if_total_113']
assert sum(r['age_bins'])==n and n-sum(c)==2
print('PASS: separate integer rounding and aggregate sums')
