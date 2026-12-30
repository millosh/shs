import json
rates=(56,53,41,29,26,24,21)
def hits(q,n):
 return [k for k in range(n+1) if (2*q-1)*n<=200*k<(2*q+1)*n]
print(json.dumps({'reported_respondents':34,'abstract_hundredths':rates,'counts_conditioned_on_34':{q:hits(q,34) for q in rates},'table_alternative_hundredths':30,'table_alternative_counts_on_34':hits(30,34),'denominators_1_to_34_all_abstract':[n for n in range(1,35) if all(hits(q,n) for q in rates)],'denominators_1_to_34_including_alternative':[n for n in range(1,35) if all(hits(q,n) for q in rates+(30,))]},indent=2))
