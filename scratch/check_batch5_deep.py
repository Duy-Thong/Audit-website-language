import json, os, re

b = json.load(open('scripts/agy_phase3b/batches.json', encoding='utf-8'))[4]
locales = ['en', 'ja', 'ko', 'zh', 'fr', 'de', 'es']

num_re = re.compile(r'\b\d+(?:[.,]\d+)?\b')
han_re = re.compile(r'[\u4e00-\u9fff]+')

def get_field_pairs(vi_obj, loc_obj, prefix=''):
    res = []
    if isinstance(vi_obj, dict) and isinstance(loc_obj, dict):
        for k in vi_obj:
            if k in loc_obj:
                res.extend(get_field_pairs(vi_obj[k], loc_obj[k], f'{prefix}.{k}' if prefix else k))
    elif isinstance(vi_obj, list) and isinstance(loc_obj, list):
        for i, (v1, v2) in enumerate(zip(vi_obj, loc_obj)):
            res.extend(get_field_pairs(v1, v2, f'{prefix}[{i}]'))
    elif isinstance(vi_obj, str) and isinstance(loc_obj, str):
        res.append((prefix, vi_obj, loc_obj))
    return res

han_in_ko_count = 0
num_mismatches = []
len_anomalies = []

for fname in b:
    path = os.path.join('data/articles/by-slug', fname)
    locales_data = json.load(open(path, encoding='utf-8')).get('locales', {})
    vi = locales_data.get('vi', {})
    for loc in locales:
        t = locales_data.get(loc, {})
        for field, v_txt, t_txt in get_field_pairs(vi, t):
            # Check Han in ko (outside parentheses)
            if loc == 'ko':
                # remove (...) to see if Han is used directly in Korean prose
                no_paren = re.sub(r'\([^)]*\)', '', t_txt)
                if han_re.search(no_paren):
                    han_in_ko_count += 1
                    print(f'[HAN_IN_KO] {fname} {field}: {t_txt[:100]}')
            # Check numbers (4-digit years especially)
            v_years = set(re.findall(r'(?<!\d)(?:1[0-9]{3}|20[0-2][0-9])(?!\d)', v_txt))
            t_years = set(re.findall(r'(?<!\d)(?:1[0-9]{3}|20[0-2][0-9])(?!\d)', t_txt))
            if v_years != t_years:
                num_mismatches.append((fname, loc, field, v_years, t_years, v_txt[:80], t_txt[:80]))
            # Check length ratio for long blocks (>100 chars in vi)
            if len(v_txt) > 100:
                ratio = len(t_txt) / len(v_txt)
                if loc in ('en', 'fr', 'de', 'es') and (ratio < 0.45 or ratio > 2.2):
                    len_anomalies.append((fname, loc, field, round(ratio, 2), v_txt[:80], t_txt[:80]))
                elif loc in ('ja', 'ko', 'zh') and (ratio < 0.15 or ratio > 1.2):
                    len_anomalies.append((fname, loc, field, round(ratio, 2), v_txt[:80], t_txt[:80]))

print(f'\nTotal HAN_IN_KO (outside parens): {han_in_ko_count}')
print(f'Total year mismatches: {len(num_mismatches)}')
for m in num_mismatches[:20]:
    print('  YEAR:', m[0], m[1], m[2], m[3], 'vs', m[4])
print(f'Total len anomalies: {len(len_anomalies)}')
for a in len_anomalies[:20]:
    print('  LEN:', a[0], a[1], a[2], a[3])
