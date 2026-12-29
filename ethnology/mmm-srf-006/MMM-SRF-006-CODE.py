"""Selection bounds using museum's published aggregate counts; no actual type data."""
import json
def solve():
    total,exhibited=55,32
    rows=[]
    for x in range(exhibited+1):
        possible=[x+y for y in range(total-exhibited+1)]
        rows.append({'exhibited_type_count':x,'min_collection':min(possible),'max_collection':max(possible),'majority_identified':all(2*y>total for y in possible) or all(2*y<total for y in possible)})
    return {'total':total,'exhibited':exhibited,'unseen':total-exhibited,'conditional_rows':rows,'ambiguous_majority_rows':sum(not x['majority_identified'] for x in rows)}
if __name__=='__main__':print(json.dumps(solve(),indent=2))
