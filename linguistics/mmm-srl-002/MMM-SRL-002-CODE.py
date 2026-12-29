from fractions import Fraction as F
import json
A=(4384,97673,12079);B=(1747,45681,6580)
def census():
 a,b=F(A[2],A[1]),F(B[2],B[1]);ref=F(132,1000);p=(ref-a)/(b-a)
 return {k:str(v) for k,v in dict(SET_tokens_per_sentence=F(A[1],A[0]),ParCoLab_tokens_per_sentence=F(B[1],B[0]),SET_no_space=a,ParCoLab_no_space=b,pooled_rate=F(A[2]+B[2],A[1]+B[1]),equal_corpus_rate=(a+b)/2,threshold_B_token_share=p,observed_B_token_share=F(B[1],A[1]+B[1]),B_sentence_share=F(B[0],A[0]+B[0])).items()}
if __name__=='__main__':print(json.dumps(census(),sort_keys=True,indent=2))
