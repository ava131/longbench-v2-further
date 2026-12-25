#!/usr/bin/env python3
import json, os
from collections import Counter
from tokenizers import Tokenizer
BASE=os.path.dirname(os.path.abspath(__file__))
TOK=os.environ.get('QWEN38_TOKENIZER','/tmp/qwen38_27b/tokenizer.json')
exp={'2k':2048,'4k':4096,'8k':8192,'16k':16384,'32k':32768,'40k':40960,'56k':57344,'64k':65536}
cnt={'2k':20,'4k':20,'8k':20,'16k':20,'32k':20,'40k':10,'56k':10,'64k':10}
def main():
    v2=[json.loads(l) for l in open(os.path.join(BASE,'mixed_length_v2.jsonl'),encoding='utf-8')]
    gsm=[json.loads(l) for l in open(os.path.join(BASE,'mixed_length_gsm8k.jsonl'),encoding='utf-8')]
    assert len(v2)==len(gsm)==130
    assert v2[:65]==v2[65:]
    assert gsm[:65]==gsm[65:]
    c=Counter(r['bucket'] for r in v2); assert all(c[k]==v for k,v in cnt.items()),(c)
    tok=Tokenizer.from_file(TOK) if os.path.exists(TOK) else None
    for r in v2:
        assert r['_tokens']==exp[r['bucket']]
        assert r['target_tokens']==r['_tokens']
        if tok: assert len(tok.encode(r['context']).ids)==r['_tokens']
    for r,g in zip(v2,gsm):
        assert g['answer']==r['answer']
        assert g['question'].startswith(r['context'])
    print('rows',len(v2),dict(c),'halves equal, OK')
if __name__=='__main__': main()
