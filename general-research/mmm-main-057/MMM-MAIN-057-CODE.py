"""Source-level editorial metadata; no audio or score."""
import json
FIELDS=('instrument_families','coordination','meter_qualitative','meter_numeric','tuning_rules','transmission_channels','settings','participant_roles')
RECORDS={
 'gamelan':{
  'source':'https://ich.unesco.org/en/RL/gamelan-01607','nomination':'01607','inscribed':2021,
  'metadata':{
  'instrument_families':'Metal idiophones and other percussion; strings and bamboo flutes are also described.',
  'coordination':'Several instruments may combine interlocking parts.',
  'meter_qualitative':'The description mentions rules for rhythm and meter.',
  'meter_numeric':None,
  'tuning_rules':'Rules for tuning and specialist tuners are mentioned; no numeric tuning specification.',
  'transmission_channels':'Formal and informal learning, including school and extracurricular activities.',
  'settings':'Ceremonial, ritual, theatre, festival and concert contexts.',
  'participant_roles':'Instrumentalists, singers, makers and tuners.'}},
 'iraqi_maqam':{
  'source':'https://ich.unesco.org/en/RL/iraqi-maqam-00076','nomination':'00076','inscribed':2008,
  'metadata':{
  'instrument_families':'Cither, bowed string instrument, hand drum and tambourine examples.',
  'coordination':'Lead singer improvisation interacts with accompanying ensemble.',
  'meter_qualitative':'Some improvised vocal sections have metrical accompaniment.',
  'meter_numeric':None,
  'tuning_rules':None,
  'transmission_channels':None,
  'settings':'Gatherings, coffeehouses and theatres.',
  'participant_roles':'Lead singer and accompaniment ensemble.'}}}
def run():
 a,b=(RECORDS[k]['metadata'] for k in ('gamelan','iraqi_maqam'))
 cells={k:('both-described' if a[k] is not None and b[k] is not None else 'one-described' if (a[k] is None)!=(b[k] is None) else 'neither-described') for k in FIELDS}
 return dict(schema='source-scope-comparison-v1',records=RECORDS,fields=list(FIELDS),comparison=cells,counts={c:sum(v==c for v in cells.values()) for c in ('both-described','one-described','neither-described')},scope='Editorial source coding; unknown means not established by chosen description, not absent in practice. Shared field presence is not musical similarity.')
if __name__=='__main__':print(json.dumps(run(),ensure_ascii=False,indent=2))
