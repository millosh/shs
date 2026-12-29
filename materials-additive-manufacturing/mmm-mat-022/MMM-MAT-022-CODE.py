import itertools,json,collections
def mask(w,g):
 return {(x,y) for x in list(range(5))+list(range(5+g,10+g)) for y in range(5)}|{(x,y) for x in range(5,5+g) for y in range((5-w)//2,(5-w)//2+w)}
def erode(s,r):
 return {(x,y) for x,y in s if all((x+i,y+j) in s for i,j in itertools.product(range(-r,r+1),repeat=2))}
def connected(s,a,b):
 if a not in s or b not in s:return False
 q=[a];seen={a}
 for x,y in q:
  for p in ((x+1,y),(x-1,y),(x,y+1),(x,y-1)):
   if p in s and p not in seen:seen.add(p);q.append(p)
 return b in seen
def run():
 rows=[]
 for w,g,r in itertools.product(range(1,6),range(1,6),range(3)):
  s=mask(w,g);e=erode(s,r);rows.append({'width_cells':w,'gap_cells':g,'erosion_cells':r,'nominal_connected':connected(s,(2,2),(7+g,2)),'eroded_connected':connected(e,(2,2),(7+g,2)),'remaining_cells':len(e)})
 return {'fixtures':len(rows),'nominal_connected':sum(x['nominal_connected'] for x in rows),'eroded_connected':sum(x['eroded_connected'] for x in rows),'connected_by_radius':{r:sum(x['eroded_connected'] for x in rows if x['erosion_cells']==r) for r in range(3)},'rows':rows}
if __name__=='__main__':print(json.dumps(run(),indent=2,sort_keys=True))
