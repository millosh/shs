from collections import Counter
import json
DATA={'01270':{'nomination':['en','fr'],'consent':['sr','en'],'inventory':['sr','en']},'01466':{'nomination':['en','fr'],'consent':['sr','en'],'inventory':['sr','en']},'02104':{'nomination':['en','fr'],'consent':['sr','sk','en'],'inventory':['sr','en']}}
def run():
 c=Counter(l for entry in DATA.values() for langs in entry.values() for l in langs)
 return {'document_role_rows':9,'labels':DATA,'language_row_counts':dict(c),'all_roles_all_entries':sorted(set.intersection(*(set(langs) for entry in DATA.values() for langs in entry.values())))}
if __name__=='__main__':print(json.dumps(run(),sort_keys=True,indent=2))
