# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/lam-dong/dinh-iii-bao-dai`

- **Route:** `/van-hoa/lam-dong/dinh-iii-bao-dai`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/lam-dong/dinh-iii-bao-dai
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__lam-dong__dinh-iii-bao-dai.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/lam-dong/dinh-iii-bao-dai | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/lam-dong/dinh-iii-bao-dai | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/lam-dong/dinh-iii-bao-dai | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/lam-dong/dinh-iii-bao-dai | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/lam-dong/dinh-iii-bao-dai | 🔵 LOW | 1 | 0 | 0 | 1 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/lam-dong/dinh-iii-bao-dai | 🔵 LOW | 1 | 0 | 0 | 1 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/lam-dong/dinh-iii-bao-dai | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ja` | 🟠 HIGH | `title, description, h1, headings[0], blocks[2,4-11]` | Dinh III Bảo Đại / Dinh III | バオダイ3世邸 / 3世邸 | `historical_error` | '3世' means 'the 3rd' as a monarch's regnal number (Bảo Đại III), whereas 'III' refers to Palace No. 3. | バオダイ第3宮（ディンIII） / 第3宮 |
| `ko` | 🟠 HIGH | `title, description, h1, headings[0], blocks[2,4-11]` | Dinh III Bảo Đại / Dinh III | 바오다이 별장 3세 / 별장 3세 | `historical_error` | '3세' means 'the 3rd' as a monarch's regnal/generational title, not Villa/Palace No. 3. | 바오다이 3호 별장 / 3호 별장 |
| `ja` | 🟡 MEDIUM | `headings[7], blocks[19]` | Điểm tham quan Hồng treo gió Gia Thịnh Farm | ザ・ウィンドドライ・パーシモン・ザイン・ファーム観光スポット | `proper_noun_error` | Proper noun 'Gia Thịnh Farm' is garbled into 'ザイン・ファーム' (Zain Farm) with an extraneous 'ザ' (The). | ザ・ティン・ファーム（Gia Thịnh Farm）吊るし柿観光スポット |
| `de` | 🔵 LOW | `blocks[8]` | ...hoạt động của chính quyền Quốc gia Việt Nam và Hoàng triều Cương thổ. | ...Regierung des Staates Vietnam und des Kaiserreichs Cương thổ. | `cultural_mistranslation` | Hoàng triều Cương thổ was the Crown Domain (special administrative territory), not an empire ('Kaiserreich'). | ...und der Krondomäne (Hoàng triều Cương thổ). |
| `fr` | 🔵 LOW | `description` | Ẩn mình giữa rừng thông trên đồi Ái Ân, Dinh III Bảo Đại mang vẻ đẹp... | Nichée au milieu de la forêt de pins sur la colline Ái Ân, le palais III de Bảo Đại présente... | `grammar_error` | Participle 'Nichée' is feminine singular while its subject 'le palais III de Bảo Đại' is masculine singular. | Niché au milieu de la forêt de pins sur la colline Ái Ân, le palais III de Bảo Đại présente... |
