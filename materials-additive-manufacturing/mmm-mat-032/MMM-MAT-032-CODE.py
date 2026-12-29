import itertools as it,collections as co,json
def main():
 groups=co.defaultdict(dict);control=co.defaultdict(set)
 for p in it.combinations_with_replacement(range(5),4):
  q=[k for k in p if k<4];s=(p.count(4),sum(q));w=sum(k*(k+1)//2 for k in q)
  groups[s][w]=p;control[s].add(sum(q))
 gap=max(max(g)-min(g) for g in groups.values());k=next(k for k,g in sorted(groups.items()) if max(g)-min(g)==gap);g=groups[k]
 return dict(total_profiles=sum(1 for _ in it.combinations_with_replacement(range(5),4)),summary_classes=len(groups),ambiguous=sum(len(g)>1 for g in groups.values()),max_gap=gap,uniform_control_ambiguous=sum(len(x)>1 for x in control.values()),witness=dict(summary=k,low_profile=g[min(g)],high_profile=g[max(g)],low_waste=min(g),high_waste=max(g)),classes=[dict(summary=k,waste=sorted(g)) for k,g in sorted(groups.items())])
if __name__=='__main__':print(json.dumps(main(),indent=2))
