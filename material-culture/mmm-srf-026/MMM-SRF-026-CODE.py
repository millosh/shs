import json,itertools
# Public catalog dates; early/late interpreted conservatively as entire century.
rows=[(10020,1965,1965),(21978,1901,2000),(23807,1901,2000),(24156,1901,2000),(42698,1901,1950),(44664,1801,1900),(45608,1901,1950),(45913,1801,2000),(47036,1958,1958),(51032,1951,2000)]
forced=[];possible=[];excluded=[]
for (a,l,h),(b,j,k) in itertools.combinations(rows,2):
 assert a<b
 if l>k:forced.append([a,b])
 elif h>j:possible.append([a,b])
 else:excluded.append([a,b])
print(json.dumps({'rows':rows,'pairs':45,'forced_inversions':forced,'possible_not_forced':possible,'excluded_inversions':excluded},indent=2))
