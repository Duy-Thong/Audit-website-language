import json
import re

b = json.load(open('scripts/agy_phase3b/batches.json', encoding='utf-8'))[8]
locales = ['en', 'ja', 'ko', 'zh', 'fr', 'de', 'es']

# Check 1: CJK in Latin locales (en, fr, de, es)
cjk_re = re.compile(r'[\u4e00-\u9fff\u3040-\u309f\u30a0-\u30ff\uac00-\ud7af]')
# Check 2: Hanja in ko
hanja_re = re.compile(r'[\u4e00-\u9fff]')
# Check 3: French "le pagode" or "un pagode"
fr_pagode_re = re.compile(r'\b(le|du|au|un|ce|mon|ton|son)\s+pagode\b', re.I)

def get_texts(obj, prefix=""):
    res = []
    if isinstance(obj, dict):
        for k, v in obj.items():
            res.extend(get_texts(v, f"{prefix}.{k}" if prefix else k))
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            res.extend(get_texts(v, f"{prefix}[{i}]"))
    elif isinstance(obj, str):
        res.append((prefix, obj))
    return res

for fname in b:
    data = json.load(open(f'data/articles/by-slug/{fname}', encoding='utf-8'))['locales']
    for loc in locales:
        t = data.get(loc, {})
        for field, txt in get_texts(t):
            if loc in ('en', 'fr', 'de', 'es') and cjk_re.search(txt):
                print(f"CJK_IN_LATIN | {fname} | {loc} | {field} | {txt[:100]}")
            if loc == 'ko' and hanja_re.search(txt):
                print(f"HANJA_IN_KO | {fname} | {loc} | {field} | {txt[:100]}")
            if loc == 'fr' and fr_pagode_re.search(txt):
                print(f"FR_PAGODE | {fname} | {loc} | {field} | {txt[:100]}")

print("Diag complete.")
