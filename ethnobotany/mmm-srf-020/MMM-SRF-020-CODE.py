from fractions import Fraction as F
import json
n=633
data={'fruit':(26,2225),'tea':(49,1609),'stew':(11,1163)}
r={}
for k,(s,c) in data.items():
 lo=(c+s-1)//s;hi=min(n,c)
 r[k]={'species':s,'reports':c,'conditional_participants':[lo,hi],'reports_per_species':str(F(c,s))}
print(json.dumps({'reported_respondents':n,'reported_statements':7212,'categories':r,'three_report_totals':sum(c for s,c in data.values()),'possible_participant_orderings':'all permutations of distinct counts feasible under independent category assignment'},indent=2))
