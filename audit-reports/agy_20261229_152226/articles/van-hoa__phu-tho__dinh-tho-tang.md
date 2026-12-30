# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/phu-tho/dinh-tho-tang`

- **Route:** `/van-hoa/phu-tho/dinh-tho-tang`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/phu-tho/dinh-tho-tang
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__phu-tho__dinh-tho-tang.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/phu-tho/dinh-tho-tang | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/phu-tho/dinh-tho-tang | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/phu-tho/dinh-tho-tang | 🟡 MEDIUM | 3 | 0 | 2 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/phu-tho/dinh-tho-tang | 🟡 MEDIUM | 3 | 0 | 3 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/phu-tho/dinh-tho-tang | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/phu-tho/dinh-tho-tang | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/phu-tho/dinh-tho-tang | 🟠 HIGH | 1 | 1 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `es` | 🟠 HIGH | `headings, blocks` | 12 headings / 17 blocks (8 địa điểm gần đây) | 7 headings / 12 blocks (chỉ có 3 địa điểm gần đây) | `array_length_mismatch` | Thiếu 5 địa điểm gần đây trong headings và blocks: Chùa Chu Quyến, Chùa Tích Sơn, Thành cổ Sơn Tây, Làng cổ Đường Lâm, Đình Tây Đằng. | Bổ sung đủ 5 địa điểm gần đây còn thiếu vào headings và blocks. |
| `de` | 🟡 MEDIUM | `blocks[5]` | “đá cầu” | „Fußballspiel“ | `cultural_term_mistranslation` | Dịch trò chơi dân gian 'đá cầu' thành 'Fußballspiel' (bóng đá). | „Federfußballspiel“ |
| `ko` | 🟡 MEDIUM | `blocks[5]` | Cảnh vui chơi giải trí có: “đá cầu” | 오락과 놀이 장면으로는 '축구' | `cultural_term_mistranslation` | Dịch trò chơi dân gian 'đá cầu' (shuttlecock) thành '축구' (bóng đá hiện đại). | '제기차기' |
| `ko` | 🟡 MEDIUM | `headings[4,5,7], blocks[9,10,12]` | Đền Tam Giang Bạch Hạc / Đền Bắc Cung / Đền Ngự Dội | Tam Giang Bạch Hạc 사당 / Bắc Cung 사당 / Ngự Dội 사당 | `mixed_script_untranslated` | Tên địa danh tiếng Việt có dấu trộn lẫn với Hangul trong phần Địa điểm gần đây. | 땀장 백학 사당 / 박꿍 사당 / 응으조이 사당 |
| `zh` | 🟡 MEDIUM | `blocks[5]` | Phê phán những thói hư tật xấu có: “đánh ghen” | 批判恶习的有：“打醋” | `mistranslation` | 'đánh ghen' bị dịch sai thành '打醋' (nghĩa tiếng Trung là mua giấm/làm giấm). | “争风吃醋”（或“打小三/斗醋”） |
| `zh` | 🟡 MEDIUM | `headings[4,5,7], blocks[9,10,12]` | Đền Tam Giang Bạch Hạc / Đền Bắc Cung / Đền Ngự Dội | Tam Giang Bạch Hạc庙 / Bắc Cung庙 / Ngự Dội庙 | `mixed_script_untranslated` | Tên địa danh tiếng Việt có dấu trộn lẫn với chữ Hán (庙) trong phần Địa điểm gần đây. | 三江白鹤庙 / 北宫庙 / 御濑庙 |
| `zh` | 🟡 MEDIUM | `title, h1, description, blocks[4..6]` | Đình Thổ Tang | 土江亭 | `wrong_proper_noun` | Dịch sai âm Hán-Việt của 'Thổ Tang' (土唐/土桑) thành '土江' (Thổ Giang) xuyên suốt toàn bài. | 土唐亭（或土桑亭） |
| `ko` | 🔵 LOW | `headings[10], blocks[15]` | Làng cổ Đường Lâm | 동라암 고대 마을 | `wrong_proper_noun` | Phiên âm sai 'Đường Lâm' thành '동라암'. | 드엉럼 고촌 |
