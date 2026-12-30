"""Anonymous voluntary follow-through after a collective declaration."""
from itertools import product
from collections import Counter
import json
def counts():
    hist=Counter()
    for omissions in product(range(3),repeat=3):
        follow=[sum(o!=j for o in omissions) for j in range(3)]
        hist[(sum(n==3 for n in follow),sum(n>=2 for n in follow),sum(n>=1 for n in follow))]+=1
    return hist
if __name__=='__main__':
    print(json.dumps({'scope':'constructed three members, three unanimously declared measures, each member follows through on two','assignments':27,'exact_histogram':[{'all_three_members':a,'at_least_two':b,'at_least_one':c,'assignments':n} for (a,b,c),n in sorted(counts().items())]},indent=2))
