from datetime import date
from collections import Counter
import json
# Month/day only, no private grower coordinates or names
rows={'Progoreoci':[(7,23),(7,24)],'Jezdina':[(7,28)]*3+[(8,12),(8,15)]+[(8,19)]*3+[(9,11),(10,5),(10,5)],'Samaila':[(8,6)],'Gornji Milanovac':[(8,20)]}
def span(x):
 d=[date(2000,m,k) for m,k in x]
 return (max(d)-min(d)).days
def run():
 a=[z for x in rows.values() for z in x];full=span(a)
 return {'total_rows':len(a),'locality_counts':{k:len(v) for k,v in rows.items()},'monthly_counts':dict(sorted(Counter(m for m,d in a).items())),'full_span_days':full,'leave_one_locality_out_days':{k:span([z for l,x in rows.items() if l!=k for z in x]) for k in rows}}
if __name__=='__main__':print(json.dumps(run(),indent=2))
