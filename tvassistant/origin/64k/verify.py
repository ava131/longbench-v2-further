#!/usr/bin/env python3
"""校验 tvassistant/origin/64k 下的独立 64k 对话（162 条）。"""
import json, glob, re, os, sys

BASE = os.path.dirname(os.path.abspath(__file__))
TOPICS = os.path.join(os.path.dirname(os.path.dirname(BASE)), 'topics.json')

def norm(s):
    return re.sub(r'\s+', '', s).lower()

def main():
    files = sorted(glob.glob(os.path.join(BASE, 'dialogues', '*.json')))
    topics = json.load(open(TOPICS, encoding='utf-8'))
    queries = {q for v in topics.values() for q in v['user']}
    bad_first = bad_alt = bad_tandem = bad_tokens = bad_role = 0
    seen = set(); dup = 0; toks = []
    for f in files:
        d = json.load(open(f, encoding='utf-8'))
        t = d['turns']; toks.append(d['tokens'])
        if not t or t[0]['role'] != 'user' or t[-1]['role'] != 'assistant':
            bad_role += 1
        if not t or t[0]['content'] not in queries:
            bad_first += 1
        roles = [x['role'] for x in t]
        if any(a == b for a, b in zip(roles, roles[1:])):
            bad_alt += 1
        seq = [norm(x['content']) for x in t]
        if any(seq[i:i+2] == seq[i+2:i+4] for i in range(len(seq)-3)):
            bad_tandem += 1
        if not (64000 <= d['tokens'] <= 66000):
            bad_tokens += 1
        h = json.dumps(t, ensure_ascii=False, separators=(',', ':'))
        if h in seen:
            dup += 1
        seen.add(h)
    print(f'files={len(files)} unique={len(seen)} dup={dup}')
    print(f'bad_first={bad_first} bad_alt={bad_alt} bad_tandem={bad_tandem} bad_role={bad_role} bad_tokens={bad_tokens}')
    print(f'tokens min={min(toks)} median={sorted(toks)[len(toks)//2]} max={max(toks)}')
    ok = (len(files) == 162 and dup == 0 and bad_first == 0 and bad_alt == 0
          and bad_tandem == 0 and bad_role == 0 and bad_tokens == 0)
    print('OK' if ok else 'FAILED')
    return 0 if ok else 1

if __name__ == '__main__':
    sys.exit(main())
