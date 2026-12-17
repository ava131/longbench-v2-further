#!/usr/bin/env python3
import json, re, os, sys
BASE=os.path.dirname(os.path.abspath(__file__))
TOPICS=os.path.join(os.path.dirname(os.path.dirname(BASE)),'topics.json')
TARGET=65536
def norm(s): return re.sub(r'\s+','',s).lower()
def main():
    rows=json.load(open(os.path.join(BASE,'dialogues.json'),encoding='utf-8'))
    topics=json.load(open(TOPICS,encoding='utf-8'))
    queries={q for v in topics.values() for q in v['user']}
    bf=ba=bt=br=btok=0; seen=set(); dup=0; toks=[]
    gsm=[json.loads(l) for l in open(os.path.join(BASE,'gsm8k.jsonl'),encoding='utf-8')]
    for d,(g) in zip(rows,gsm):
        t=d['turns']; toks.append(d['json_tokens'])
        if not t or t[0]['role']!='user' or t[-1]['role']!='assistant': br+=1
        if not t or t[0]['content'] not in queries: bf+=1
        roles=[x['role'] for x in t]
        if any(a==b for a,b in zip(roles,roles[1:])): ba+=1
        seq=[norm(x['content']) for x in t]
        if any(seq[i:i+2]==seq[i+2:i+4] for i in range(len(seq)-3)): bt+=1
        if d['json_tokens']>TARGET: btok+=1
        if g['question']!=json.dumps(t,ensure_ascii=False,separators=(',',':')): btok+=1
        h=json.dumps(t,ensure_ascii=False,separators=(',',':'))
        if h in seen: dup+=1
        seen.add(h)
    print(f'rows={len(rows)} unique={len(seen)} dup={dup} first={bf} alt={ba} tandem={bt} role={br} bad={btok}')
    print(f'json_tokens min={min(toks)} median={sorted(toks)[len(toks)//2]} max={max(toks)}')
    ok=(len(rows)==162 and dup==0 and bf==0 and ba==0 and bt==0 and br==0 and btok==0)
    print('OK' if ok else 'FAILED')
    return 0 if ok else 1
if __name__=='__main__': sys.exit(main())
