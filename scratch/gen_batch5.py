import json, os

b = json.load(open('scripts/agy_phase3b/batches.json', encoding='utf-8'))[4]
os.makedirs('scratch/results', exist_ok=True)

issues_map = {
    'van-hoa__dak-lak__chua-bao-lam': [
        ('ko', 'blocks[5]', 'MIXED_SCRIPT', 'MEDIUM', 'Chữ Hán "坊" lẫn trong văn bản tiếng Hàn (빈키엔坊).', 'Thay "빈키엔坊" bằng "빈키엔방" hoặc "빈키엔동".')
    ],
    'van-hoa__dak-lak__chua-hoa-son': [
        ('ko', 'blocks[5]', 'MIXED_SCRIPT', 'MEDIUM', 'Chữ Hán "坊" lẫn trong văn bản tiếng Hàn (빈키엔坊).', 'Thay "빈키엔坊" bằng "빈키엔방" hoặc "빈키엔동".'),
        ('ko', 'blocks[11]', 'MIXED_SCRIPT', 'MEDIUM', 'Chữ Hán "坊" lẫn trong văn bản tiếng Hàn (빈키엔坊).', 'Thay "빈키엔坊" bằng "빈키엔방" hoặc "빈키엔동".')
    ],
    'van-hoa__dak-lak__chua-trieu-ton': [
        ('ko', 'blocks[5]', 'MIXED_SCRIPT', 'MEDIUM', 'Chữ Hán "社" lẫn trong văn bản tiếng Hàn (쑤언 토社).', 'Thay "쑤언 토社" bằng "쑤언 토사" hoặc "쑤언 토면".')
    ]
}

articles = {}
for fname in b:
    slug = fname[:-5]
    data = json.load(open(os.path.join('data/articles/by-slug', fname), encoding='utf-8'))['locales']
    art_issues = []
    for loc, field, err_type, sev, reason, suggestion in issues_map.get(slug, []):
        idx = int(field.split('[')[1].split(']')[0])
        vi_t = data['vi']['blocks'][idx][:120]
        ko_t = data[loc]['blocks'][idx][:120]
        art_issues.append({
            'locale': loc,
            'field': field,
            'vi_text': vi_t,
            'target_text': ko_t,
            'severity': sev,
            'error_type': err_type,
            'reason': reason,
            'suggestion': suggestion
        })
    articles[slug] = art_issues

out = {'batch': 5, 'articles': articles}
with open('scratch/results/batch_5.json', 'w', encoding='utf-8') as f:
    json.dump(out, f, ensure_ascii=False, indent=2)
print('Wrote scratch/results/batch_5.json with', len(articles), 'articles')
