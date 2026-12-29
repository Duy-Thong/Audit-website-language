# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/dien-bien/tuong-dai-keo-phao`

- **Route:** `/van-hoa/dien-bien/tuong-dai-keo-phao`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/dien-bien/tuong-dai-keo-phao
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__dien-bien__tuong-dai-keo-phao.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/dien-bien/tuong-dai-keo-phao | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/dien-bien/tuong-dai-keo-phao | 🟡 MEDIUM | 6 | 0 | 5 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/dien-bien/tuong-dai-keo-phao | 🟡 MEDIUM | 7 | 0 | 6 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/dien-bien/tuong-dai-keo-phao | 🟡 MEDIUM | 5 | 0 | 5 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/dien-bien/tuong-dai-keo-phao | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/dien-bien/tuong-dai-keo-phao | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/dien-bien/tuong-dai-keo-phao | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `en` | 🟡 MEDIUM | `blocks[15]` | Bản Văn hóa Du lịch Phiêng Lơi | Văn hóa Du lịch Phiêng Lơi Village | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Bản Văn hóa Du lịch Phiêng Lơi' \| Thực tế='Văn hóa Du lịch Phiêng Lơi Village' \| Chuẩn H1='Phieng Loi Cultural Tourism Village' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `en` | 🟡 MEDIUM | `blocks[16]` | Bản Mển | Mển Village | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Bản Mển' \| Thực tế='Mển Village' \| Chuẩn H1='Ban Men' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `fr` | 🟡 MEDIUM | `title` | Tượng đài Kéo Pháo - Điện Biên \| Deep Culture | Monument du Traction de Canon - Dien Bien \| Deep Culture | `grammar` | Sai giống ngữ pháp tiếng Pháp: 'traction' là danh từ giống cái nên 'du Traction' sai ngữ pháp (lặp lại ở h1, headings, blocks). | Monument de la Traction de Canon - Dien Bien \| Deep Culture |
| `ja` | 🟡 MEDIUM | `blocks[14]` | Trận địa Pháo 105mm | Trận địa Pháo 105mm | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Trận, địa) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[15]` | Bản Văn hóa Du lịch Phiêng Lơi | Văn hóa Du lịch Phiêng Lơi村 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Văn, lịch, Lơi村) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[15]` | Bản Văn hóa Du lịch Phiêng Lơi | Văn hóa Du lịch Phiêng Lơi村 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Bản Văn hóa Du lịch Phiêng Lơi' \| Thực tế='Văn hóa Du lịch Phiêng Lơi村' \| Chuẩn H1='ピエンロイ文化観光村' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[16]` | Bản Mển | Mển村 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Mển村) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[16]` | Bản Mển | Mển村 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Bản Mển' \| Thực tế='Mển村' \| Chuẩn H1='バン・メン' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[14]` | Trận địa Pháo 105mm | Trận địa Pháo 105mm | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Trận, địa) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[15]` | Bản Văn hóa Du lịch Phiêng Lơi | Văn hóa Du lịch Phiêng Lơi 마을 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Văn, lịch, Lơi) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[15]` | Bản Văn hóa Du lịch Phiêng Lơi | Văn hóa Du lịch Phiêng Lơi 마을 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Bản Văn hóa Du lịch Phiêng Lơi' \| Thực tế='Văn hóa Du lịch Phiêng Lơi 마을' \| Chuẩn H1='피엥러이 문화관광마을' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[16]` | Bản Mển | Mển 마을 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Mển) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[16]` | Bản Mển | Mển 마을 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Bản Mển' \| Thực tế='Mển 마을' \| Chuẩn H1='반 멘' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[17]` | Chùa Linh Quang | 린꽝 사원 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Linh Quang' \| Thực tế='린꽝 사원' \| Chuẩn H1='린광 사원' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[14]` | Trận địa Pháo 105mm | Trận địa Pháo 105mm | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Trận, địa) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[15]` | Bản Văn hóa Du lịch Phiêng Lơi | Văn hóa Du lịch Phiêng Lơi村 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Văn, lịch, Lơi村) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[15]` | Bản Văn hóa Du lịch Phiêng Lơi | Văn hóa Du lịch Phiêng Lơi村 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Bản Văn hóa Du lịch Phiêng Lơi' \| Thực tế='Văn hóa Du lịch Phiêng Lơi村' \| Chuẩn H1='扁莱文化旅游村' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[16]` | Bản Mển | Mển村 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Mển村) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[16]` | Bản Mển | Mển村 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Bản Mển' \| Thực tế='Mển村' \| Chuẩn H1='班门村' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🔵 LOW | `title` | Tượng đài Kéo Pháo - Điện Biên \| Deep Culture | 砲牽引記念碑 - ディエンビエン省 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `ko` | 🔵 LOW | `title` | Tượng đài Kéo Pháo - Điện Biên \| Deep Culture | 포병 견인 기념비 - 디엔비엔 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
