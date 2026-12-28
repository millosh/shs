"""Report dependence sensitivity: exact copy vs conditionally independent draw."""
from fractions import Fraction as F
import json
def likelihood(p,q):
    if not 0<p<1 or not 0<=q<=1: raise ValueError("out of range")
    return p*(q+(1-q)*p)
def row(q,p1=F(4,5),p0=F(1,5)):
    lr=likelihood(p1,q)/likelihood(p0,q)
    return {"copy_probability":str(q),"likelihood_ratio":str(lr),
            "posterior_equal_prior":str(lr/(1+lr))}
def main():
    return {"scope":"synthetic likelihood only; unrelated to Pirot survey probabilities",
            "given_hypothesis_positive_probability":"4/5",
            "given_alternative_positive_probability":"1/5",
            "rows":[row(F(i,4)) for i in range(5)],
            "public_record_crosswalk":[
                 {"report":"Pavlovic et al., conference abstract, 2023","locality":"Pirot District","wild_fruit_respondents":633,"unit":"survey report","independence":"unresolved"},
                 {"report":"Markovic et al., Ethnobotanika 3, 2023","locality":"four Pirot District municipalities","wild_fruit_respondents":633,"unit":"survey report","independence":"unresolved"}],
            "admissible_crosswalk_conclusion":"possible shared sampling frame; no pooled respondent count, no inferred prehistoric origin"}
if __name__=="__main__":print(json.dumps(main(),indent=2,sort_keys=True))
