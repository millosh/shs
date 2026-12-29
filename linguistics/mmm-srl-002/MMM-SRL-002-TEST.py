from fractions import Fraction as F
import importlib.util
s=importlib.util.spec_from_file_location('m','MMM-SRL-002-CODE.py');m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
r={k:F(v) for k,v in m.census().items()};p=r['threshold_B_token_share'];a=r['SET_no_space'];b=r['ParCoLab_no_space']
assert 0<p<1 and (1-p)*a+p*b==F(132,1000)
q=r['observed_B_token_share'];assert (1-q)*a+q*b==r['pooled_rate']
assert q<p and r['pooled_rate']<F(132,1000)<r['equal_corpus_rate']
assert r['B_sentence_share']<q
for k,n,d in [('SET_tokens_per_sentence',97673,4384),('ParCoLab_tokens_per_sentence',45681,1747),('SET_no_space',12079,97673),('ParCoLab_no_space',6580,45681)]:assert r[k]*d==n
print('PASS exact cross-product and mixture threshold checks')
