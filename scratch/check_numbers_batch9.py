import json
import re

b = json.load(open('scripts/agy_phase3b/batches.json', encoding='utf-8'))[8]
locales = ['en', 'ja', 'ko', 'zh', 'fr', 'de', 'es']

num_re = re.compile(r'\b\d{3,4}\b')

for fname in b:
    data = json.load(open(f'data/articles/by-slug/{fname}', encoding='utf-8'))['locales']
    vi = data['vi']
    for field in ['title', 'description', 'h1']:
        v_txt = vi.get(field, '')
        v_nums = set(num_re.findall(v_txt))
        if not v_nums:
            continue
        for loc in locales:
            t_txt = data[loc].get(field, '')
            t_nums = set(num_re.findall(t_txt))
            missing = v_nums - t_nums
            if missing:
                print(f"NUM_MISMATCH | {fname} | {loc} | {field} | missing={missing} | vi={v_txt[:60]} | t={t_txt[:60]}")
print("Number check complete.")
