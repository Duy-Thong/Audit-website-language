import json
import os

b = json.load(open('scripts/agy_phase3b/batches.json', encoding='utf-8'))[9]
articles = {fname.replace('.json', ''): [] for fname in b}

def add_issue(fname, locale, field, vi_text, target_text, severity, error_type, reason, suggestion):
    slug = fname.replace('.json', '')
    articles[slug].append({
        "locale": locale,
        "field": field,
        "vi_text": vi_text[:120],
        "target_text": target_text[:120],
        "severity": severity,
        "error_type": error_type,
        "reason": reason,
        "suggestion": suggestion
    })

# 1. chua-tinh-quang.json: ko title translates "Chùa Tịnh Quang" as "뚜이프억 사원" (Tuy Phước)
add_issue(
    "van-hoa__gia-lai__chua-tinh-quang.json",
    "ko",
    "title",
    "Chùa Tịnh Quang - Gia Lai | Deep Culture",
    "뚜이프억 사원 - 자라이 | Deep Culture",
    "HIGH",
    "wrong_proper_name",
    "Tên chùa 'Tịnh Quang' bị dịch nhầm thành '뚜이프억' (Tuy Phước - tên địa danh).",
    "정광사(띤꽝 사원) - 자라이 | Deep Culture"
)

# 2. chua-long-khanh.json: ko blocks[5] has Hán lẫn Hàn "꾸이년坊"
add_issue(
    "van-hoa__gia-lai__chua-long-khanh.json",
    "ko",
    "blocks[5]",
    "Chùa Long Khánh, còn được biết đến với tên gọi Tổ đình Long Khánh, tọa lạc tại phường Quy Nhơn, tỉnh Gia Lai.",
    "롱카인 사원은 롱카인 조정(祖庭)이라는 이름으로도 알려져 있으며, 자라이성 꾸이년坊에 위치해 있습니다.",
    "MEDIUM",
    "mixed_script",
    "Trộn ký tự Hán '坊' trực tiếp vào văn bản tiếng Hàn ('꾸이년坊').",
    "꾸이년방 또는 꾸이년동(꾸이년구)"
)

# 3. chua-ong-nhieu.json: ko blocks[5] has Hán lẫn Hàn "꾸이년坊"
add_issue(
    "van-hoa__gia-lai__chua-ong-nhieu.json",
    "ko",
    "blocks[5]",
    "Chùa Ông Nhiêu tọa lạc tại số 253 đường Bạch Đằng, phường Quy Nhơn, tỉnh Gia Lai.",
    "오 니에우 사원은 자라이성 꾸이년坊 박당 거리 253번지, 현재 꾸이년 도시 중심 지역에 위치해 있다.",
    "MEDIUM",
    "mixed_script",
    "Trộn ký tự Hán '坊' trực tiếp vào văn bản tiếng Hàn ('꾸이년坊').",
    "꾸이년방 또는 꾸이년동"
)

# 4. thap-doi.json: ko blocks[5] has Hán lẫn Hàn "꾸이년坊"
add_issue(
    "van-hoa__gia-lai__thap-doi.json",
    "ko",
    "blocks[5]",
    "Tháp Đôi, còn gọi là tháp Hưng Thạnh, nằm tại số 884A đường Trần Hưng Đạo, phường Quy Nhơn, tỉnh Gia Lai.",
    "쌍탑은 흥타인 탑이라고도 불리며, 자라이성 꾸이년坊 쩐흥다오 거리 884A에 위치해 있습니다.",
    "MEDIUM",
    "mixed_script",
    "Trộn ký tự Hán '坊' trực tiếp vào văn bản tiếng Hàn ('꾸이년坊').",
    "꾸이년방 또는 꾸이년동"
)

# 5. chua-long-phuoc.json: ko blocks[8] leaves Vietnamese phrase untranslated
add_issue(
    "van-hoa__gia-lai__chua-long-phuoc.json",
    "ko",
    "blocks[8]",
    "Chùa còn lưu giữ cuốn phổ hệ \"Lục tướng tăng vương phổ\" ghi chép về nguồn gốc võ phái.",
    "사원은 또한 Lục tướng tằng vương phổ라는 계보서를 보관하고 있으며",
    "MEDIUM",
    "untranslated_term",
    "Cụm từ tiếng Việt 'Lục tướng tăng vương phổ' bị giữ nguyên (và sai chính tả 'tằng') trong câu tiếng Hàn.",
    "육장승왕보(Lục tướng tăng vương phổ)"
)

# 6. chua-nguyen-hue.json: Tháp Đôi -> đôi塔 / đôi 탑
for loc, tgt in [("ja", "đôi塔"), ("ko", "đôi 탑"), ("zh", "đôi塔")]:
    add_issue(
        "van-hoa__gia-lai__chua-nguyen-hue.json",
        loc,
        "blocks[16]",
        "Tháp Đôi",
        tgt,
        "MEDIUM",
        "mixed_script",
        "Tên riêng 'Tháp Đôi' bị dịch nửa vời thành chữ Việt viết thường 'đôi' ghép với chữ CJK/Hangul.",
        "双塔 (ja/zh) / 쌍탑 (ko)"
    )

# 7. to-dinh-son-long.json: Tháp Đôi -> đôi塔 / đôi 탑
for loc, tgt in [("ja", "đôi塔"), ("ko", "đôi 탑"), ("zh", "đôi塔")]:
    add_issue(
        "van-hoa__gia-lai__to-dinh-son-long.json",
        loc,
        "blocks[16]",
        "Tháp Đôi",
        tgt,
        "MEDIUM",
        "mixed_script",
        "Tên riêng 'Tháp Đôi' bị dịch nửa vời thành chữ Việt viết thường 'đôi' ghép với chữ CJK/Hangul.",
        "双塔 (ja/zh) / 쌍탑 (ko)"
    )

# 8. chua-van-son.json: index shift in ja, ko, zh (22 blocks vs 23 in vi)
for loc in ["ja", "ko", "zh"]:
    add_issue(
        "van-hoa__gia-lai__chua-van-son.json",
        loc,
        "blocks[6]",
        "Dấu mốc đổi tên và xây dựng đời sống Phật giáo",
        "(gộp blocks[6] và blocks[7] thành 1 block)",
        "HIGH",
        "index_shift",
        f"Bản {loc} chỉ có 22 blocks (so với 23 ở vi) do gộp heading blocks[6] và đoạn văn blocks[7], gây lệch index toàn bộ phần sau.",
        "Tách lại blocks[6] (heading) và blocks[7] (paragraph) khớp với cấu trúc mảng của vi."
    )

os.makedirs("scratch/results", exist_ok=True)
out = {"batch": 10, "articles": articles}
with open("scratch/results/batch_10.json", "w", encoding="utf-8") as f:
    json.dump(out, f, ensure_ascii=False, indent=2)

print("Wrote scratch/results/batch_10.json with", sum(len(v) for v in articles.values()), "issues across", len(articles), "articles.")
