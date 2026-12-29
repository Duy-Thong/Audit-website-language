import json
import os

os.makedirs("scratch/results", exist_ok=True)
with open("scripts/agy_phase3b/batches.json", encoding="utf-8") as f:
    b = json.load(f)[5]

locales = ["en", "ja", "ko", "zh", "fr", "de", "es"]
articles = {}

for fn in b:
    slug = fn[:-5]
    with open(f"data/articles/by-slug/{fn}", encoding="utf-8") as f:
        d = json.load(f)["locales"]
    vi = d.get("vi", {})
    vi_h = vi.get("headings", [])
    vi_b = vi.get("blocks", [])
    issues = []

    for loc in locales:
        t = d.get(loc, {})
        th = t.get("headings", [])
        tb = t.get("blocks", [])
        if len(th) != len(vi_h):
            issues.append({
                "locale": loc,
                "field": "headings",
                "vi_text": f"headings length={len(vi_h)}",
                "target_text": f"headings length={len(th)}",
                "severity": "HIGH",
                "error_type": "array_index_shift",
                "reason": f"Số lượng phần tử mảng headings của {loc} ({len(th)}) không khớp với vi ({len(vi_h)}), gây lệch chỉ số mảng.",
                "suggestion": f"Đồng bộ lại mảng headings của {loc} cho khớp {len(vi_h)} phần tử với bản vi."
            })
        if len(tb) != len(vi_b):
            issues.append({
                "locale": loc,
                "field": "blocks",
                "vi_text": f"blocks length={len(vi_b)}",
                "target_text": f"blocks length={len(tb)}",
                "severity": "HIGH",
                "error_type": "array_index_shift",
                "reason": f"Số lượng phần tử mảng blocks của {loc} ({len(tb)}) không khớp với vi ({len(vi_b)}), gây lệch chỉ số mảng.",
                "suggestion": f"Đồng bộ lại mảng blocks của {loc} cho khớp {len(vi_b)} phần tử với bản vi."
            })

    if fn == "van-hoa__dien-bien__den-hoang-cong-chat.json":
        issues.append({
            "locale": "ko",
            "field": "blocks[10]",
            "vi_text": "dâng hương, văn nghệ, trò chơi dân gian, giao lưu, trải nghiệm ẩm thực truyền thống...",
            "target_text": "...예술, 민속놀이, 교류 및 전통 음식 체험等活动이 진행됩니다.",
            "severity": "HIGH",
            "error_type": "mixed_script",
            "reason": "Trộn chữ Hán giản thể tiếng Trung (等活动) vào giữa câu tiếng Hàn.",
            "suggestion": "Thay 等活动이 bằng tiếng Hàn tự nhiên: 등의 활동이."
        })

    if fn == "van-hoa__dien-bien__doi-a1.json":
        vi_txt = vi_h[8][:120]
        for loc in ["en", "ja", "ko", "zh"]:
            t_txt = d[loc]["headings"][9][:120]
            issues.append({
                "locale": loc,
                "field": "headings[9]",
                "vi_text": vi_txt,
                "target_text": t_txt,
                "severity": "MEDIUM",
                "error_type": "proper_noun_truncated",
                "reason": "Tên riêng địa danh bị cắt mất chữ Đền ở đầu và ghép nửa vời với từ chỉ loại (Temple/祠/사당/庙).",
                "suggestion": "Dịch đầy đủ hoặc giữ nguyên Đền thờ Liệt sĩ tại Chiến trường Điện Biên Phủ."
            })

    articles[slug] = issues

out = {"batch": 6, "articles": articles}
with open("scratch/results/batch_6.json", "w", encoding="utf-8") as f:
    json.dump(out, f, ensure_ascii=False, indent=2)

total_issues = sum(len(v) for v in articles.values())
print(f"Wrote scratch/results/batch_6.json with {len(articles)} articles and {total_issues} issues.")
