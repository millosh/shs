"""Factual aggregate UD documentation inventory only, no text."""
import json
from fractions import Fraction as F
# UD 2.19 official metadata, 2026-12-29 readback.
SET='acl advcl advmod amod appos aux case cc ccomp compound conj cop csubj dep det det:numgov discourse expl fixed flat iobj list mark nmod nsubj nummod nummod:gov obj obl orphan parataxis punct root vocative xcomp'.split()
PAR='acl acl:relcl advcl advcl:relcl advmod advmod:emph amod appos aux case cc ccomp conj cop csubj dep det det:numgov discourse dislocated expl fixed flat iobj list mark nmod nsubj nummod nummod:gov obj obl obl:arg orphan parataxis punct reparandum root vocative xcomp'.split()
def metric(a,b):
 a,b=set(a),set(b)
 return {'set_count':len(a),'parcolab_count':len(b),'common':len(a&b),'union':len(a|b),'set_only':sorted(a-b),'parcolab_only':sorted(b-a),'jaccard':str(F(len(a&b),len(a|b)))}
def solve():return {'exact':metric(SET,PAR),'base':metric([x.split(':')[0] for x in SET],[x.split(':')[0] for x in PAR]),'inventory':[SET,PAR]}
if __name__=='__main__':print(json.dumps(solve(),indent=2,sort_keys=True))
