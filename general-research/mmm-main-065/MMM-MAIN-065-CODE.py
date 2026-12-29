import itertools as it,collections as co,json
def main():
 table=co.Counter();witness={}
 for scopes in it.product(range(4),repeat=3):
  union=0
  for s in scopes:union|=s
  n=scopes.count(3);table[(union,n)]+=1
  if union==3 and n not in witness:witness[n]=scopes
 return dict(total=sum(table.values()),global_both=sum(v for (u,n),v in table.items() if u==3),global_both_no_local=table[(3,0)],by_global_and_local={str(k):v for k,v in sorted(table.items())},witness=witness)
if __name__=='__main__':print(json.dumps(main(),indent=2))
