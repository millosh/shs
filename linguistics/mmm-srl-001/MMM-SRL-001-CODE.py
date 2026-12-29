"""Exact lowercase Serbian digraph segmentation; model, not corpus estimation."""
from itertools import product
from collections import Counter
import json
CYR = "абвгдђежзијклљмнњопрстћуфхцчџш"
LAT = "a b v g d đ e ž z i j k l lj m n nj o p r s t ć u f h c č dž š".split()
FWD = dict(zip(CYR, LAT))
REV = {v:k for k,v in FWD.items()}
DIGRAPHS = {"lj", "nj", "dž"}
def encode(word):
    return "".join(FWD[c] for c in word)
def decodings(text):
    if not text:
        return [""]
    out=[]
    for i in (1, 2):
        token=text[:i]
        if len(token)==i and token in REV:
            out.extend(REV[token]+s for s in decodings(text[i:]))
    return out
def ambiguous_positions(text):
    return [i for i in range(len(text)-1) if text[i:i+2] in DIGRAPHS]
def result():
    counts=Counter()
    total=0
    for length in range(7):
        for tokens in product("džlnj", repeat=length):
            text="".join(tokens)
            k=len(ambiguous_positions(text))
            answers=decodings(text)
            assert len(answers)==2**k and len(set(answers))==len(answers)
            assert all(encode(x)==text for x in answers)
            counts[k]+=1
            total+=1
    examples=["nadživeti","injekcija","konjugacija","ljudi","džep","njiva","ljnjdž"]
    return {"scope":"lowercase NFC plain text, synthetic alphabet/strings; not corpus frequency",
            "synthetic_strings_checked":total,"counts_by_ambiguous_positions":dict(sorted(counts.items())),
            "maximum_preimages":max(2**k for k in counts),
            "examples":{w:decodings(w) for w in examples}}
if __name__=="__main__":
    print(json.dumps(result(),ensure_ascii=False,sort_keys=True,indent=2))
