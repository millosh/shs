from fractions import Fraction as F
import json
rows=[(23,11,12),(19,4,15),(19,3,16),(20,9,11),(29,8,21),(8,3,5),(35,17,18),(58,18,40),(2,1,1),(22,8,14),(7,3,4),(18,4,14),(2,1,1),(38,15,23),(4,0,4)]
actual=tuple(map(sum,zip(*rows)));displayed=(326,111,216)
t=tuple(map(sum,zip(*(rows[i] for i in (7,9,11)))))
def fmt(x):return {'exact':str(x),'decimal':float(x)}
print(json.dumps({'row_sums':actual,'displayed_totals':displayed,'displayed_minus_row_sum':[a-b for a,b in zip(displayed,actual)],'row_mismatches':sum(a!=b+c for a,b,c in rows),'displayed_total_minus_trenches':displayed[0]-sum(displayed[1:]),'textile_row_counts':t,'share_by_row_sum':[fmt(F(a,b)) for a,b in zip(t,actual)],'share_by_displayed':[fmt(F(a,b)) for a,b in zip(t,displayed)],'conditional_trench_bounds':[[fmt(F(n,m)),fmt(F(n+m-k,m))] for n,k,m in zip(t[1:],actual[1:],displayed[1:])]},indent=2))
