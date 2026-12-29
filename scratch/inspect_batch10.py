import json
import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')

b = json.load(open('scripts/agy_phase3b/batches.json', encoding='utf-8'))[9]
locales = ['vi', 'en', 'ja', 'ko', 'zh', 'fr', 'de', 'es']

mode = sys.argv[1] if len(sys.argv) > 1 else 'auto'

def extract_texts(obj, prefix=''):
    res = []
    if isinstance(obj, dict):
        for k, v in obj.items():
            res.extend(extract_texts(v, f'{prefix}.{k}' if prefix else k))
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            res.extend(extract_texts(v, f'{prefix}[{i}]'))
    elif isinstance(obj, str):
        res.append((prefix, obj))
    return res

if mode == 'auto':
    for fname in b:
        d = json.load(open(os.path.join('data/articles/by-slug', fname), encoding='utf-8'))['locales']
        vi = d.get('vi', {})
        vi_texts = dict(extract_texts(vi))
        for loc in locales[1:]:
            t = d.get(loc, {})
            for k in ['headings', 'blocks']:
                if isinstance(vi.get(k), list) and isinstance(t.get(k), list):
                    if len(vi[k]) != len(t[k]):
                        print(f'LEN_MISMATCH {fname} {loc} {k}: vi={len(vi[k])} {loc}={len(t[k])}')
            t_texts = extract_texts(t)
            for field, val in t_texts:
                vi_val = vi_texts.get(field, '')
                if loc == 'fr' and re.search(r'\b(le|un|du|au)\s+pagode\b', val, re.I):
                    print(f'FR_PAGODE {fname} {field}: {val[:120]}')
                if loc == 'ko' and re.search(r'[\u4e00-\u9fff]', val):
                    print(f'KO_HANJA {fname} {field}: {val[:120]}')
                vi_years = set(re.findall(r'\b(?:1[0-9]{3}|20[0-2][0-9])\b', vi_val))
                t_years = set(re.findall(r'\b(?:1[0-9]{3}|20[0-2][0-9])\b', val))
                if vi_years != t_years and (vi_years or t_years):
                    print(f'YEAR_MISMATCH {fname} {loc} {field}: vi={vi_years} {loc}={t_years}')
elif mode == 'titles':
    for i, fname in enumerate(b):
        print(f'=== [{i}] {fname} ===')
        d = json.load(open(os.path.join('data/articles/by-slug', fname), encoding='utf-8'))['locales']
        for loc in locales:
            print(f'[{loc}] {d[loc].get("title", "")}')
elif mode == 'file':
    idx = int(sys.argv[2])
    fname = b[idx]
    d = json.load(open(os.path.join('data/articles/by-slug', fname), encoding='utf-8'))['locales']
    print('=== ' + fname + ' ===')
    for k in ['title', 'description', 'h1']:
        print(f'--- {k} ---')
        for loc in locales:
            print(f'[{loc}] {d[loc].get(k, "")}')
    vi_blocks = d['vi'].get('blocks', [])
    for i in range(len(vi_blocks)):
        print(f'--- block[{i}] ({vi_blocks[i].get("type", "")}) ---')
        for loc in locales:
            blk = d[loc]['blocks'][i]
            txt = blk.get('text', blk.get('items', ''))
            print(f'[{loc}] {txt}')
