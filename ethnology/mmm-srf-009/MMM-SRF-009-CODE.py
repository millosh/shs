from itertools import combinations
import json
def run():
 data={'Kolo':(2012,2017),'Gusle singing':(2012,2018),'Kovacica naive painting':(2012,2024)}
 spans={k:[b-a-1,b-a+1] for k,(a,b) in data.items()}
 pairs=[]
 for a,b in combinations(data,2):
  x,y=spans[a],spans[b];pairs.append({'a':a,'b':b,'all_independent_year_endpoints_ordered':x[1]<y[0]})
 return {'year_pairs':data,'conservative_year_lag_bounds':spans,'comparisons':pairs}
if __name__=='__main__':print(json.dumps(run(),indent=2,sort_keys=True))
