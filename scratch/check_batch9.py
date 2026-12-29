import json
import re

b = json.load(open('scripts/agy_phase3b/batches.json', encoding='utf-8'))[8]
locales = ['en', 'ja', 'ko', 'zh', 'fr', 'de', 'es']

for fname in b:
    path = f'data/articles/by-slug/{fname}'
    data = json.load(open(path, encoding='utf-8'))['locales']
    vi = data.get('vi', {})
    vi_h = len(vi.get('headings', []))
    vi_b = len(vi.get('blocks', []))
    issues = []
    for loc in locales:
        t = data.get(loc, {})
        if not t:
            issues.append(f'{loc}:MISSING')
            continue
        if len(t.get('headings', [])) != vi_h:
            issues.append(f'{loc}:headings({len(t.get("headings", []))}!={vi_h})')
        if len(t.get('blocks', [])) != vi_b:
            issues.append(f'{loc}:blocks({len(t.get("blocks", []))}!={vi_b})')
    if issues:
        print(f"STRUCT {fname}: {issues}")

print("Structure check complete.")
