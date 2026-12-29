import json, os, re

b = json.load(open('scripts/agy_phase3b/batches.json', encoding='utf-8'))[4]
locales = ['en', 'ja', 'ko', 'zh', 'fr', 'de', 'es']

vn_diacritics = re.compile(r'[ăâđêôơưàáảãạằắẳẵặầấẩẫậèéẻẽẹềếểễệìíỉĩịòóỏõọồốổỗộờớởỡợùúủũụừứửữựỳýỷỹỵ]', re.I)
cjk_re = re.compile(r'[\u4e00-\u9fff\u3040-\u309f\u30a0-\u30ff\uac00-\ud7af]')
han_re = re.compile(r'[\u4e00-\u9fff]')
pagode_err = re.compile(r'\b(le|un|du|au)\s+pagode\b', re.I)

def get_texts(obj, prefix=''):
    res = []
    if isinstance(obj, dict):
        for k, v in obj.items():
            res.extend(get_texts(v, f'{prefix}.{k}' if prefix else k))
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            res.extend(get_texts(v, f'{prefix}[{i}]'))
    elif isinstance(obj, str):
        res.append((prefix, obj))
    return res

for fname in b:
    path = os.path.join('data/articles/by-slug', fname)
    data = json.load(open(path, encoding='utf-8')).get('locales', {})
    vi = data.get('vi', {})
    vi_h = len(vi.get('headings', []))
    vi_b = len(vi.get('blocks', []))
    for loc in locales:
        if loc not in data:
            print(f'{fname} MISSING locale {loc}')
            continue
        t = data[loc]
        lh = len(t.get('headings', []))
        lb = len(t.get('blocks', []))
        if lh != vi_h:
            print(f'{fname} [{loc}] headings len {lh} != {vi_h}')
        if lb != vi_b:
            print(f'{fname} [{loc}] blocks len {lb} != {vi_b}')
        for field, txt in get_texts(t):
            # check mixed VN diacritics + CJK in ja/ko/zh
            if loc in ('ja', 'ko', 'zh'):
                if vn_diacritics.search(txt) and cjk_re.search(txt):
                    print(f'{fname} [{loc}] {field}: MIXED VN+CJK: {txt[:100]}')
            if loc == 'ko' and han_re.search(txt):
                print(f'{fname} [{loc}] {field}: HAN IN KO: {txt[:100]}')
            if loc == 'fr' and pagode_err.search(txt):
                print(f'{fname} [{loc}] {field}: FR PAGODE GENDER: {txt[:100]}')
