# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/dien-bien/ban-long`

- **Route:** `/van-hoa/dien-bien/ban-long`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/dien-bien/ban-long
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__dien-bien__ban-long.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/dien-bien/ban-long | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/dien-bien/ban-long | 🟡 MEDIUM | 4 | 0 | 2 | 2 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/dien-bien/ban-long | 🟡 MEDIUM | 3 | 0 | 2 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/dien-bien/ban-long | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/dien-bien/ban-long | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/dien-bien/ban-long | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/dien-bien/ban-long | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `en` | 🟡 MEDIUM | `blocks[24]` | Bản Che Căn | Che Can Village | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Bản Che Căn' \| Thực tế='Che Can Village' \| Chuẩn H1='Ban Che Can' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[15]` | Quan niệm về “An cư lạc nghiệp” | Quan niệm về “An cư lạc nghiệp” | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (niệm, về, cư, lạc, nghiệp) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[24]` | Bản Che Căn | チェカン村 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Bản Che Căn' \| Thực tế='チェカン村' \| Chuẩn H1='バン・チェ・カン' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[15]` | Quan niệm về “An cư lạc nghiệp” | Quan niệm về “An cư lạc nghiệp” | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (niệm, về, cư, lạc, nghiệp) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[24]` | Bản Che Căn | 체깐 마을 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Bản Che Căn' \| Thực tế='체깐 마을' \| Chuẩn H1='반 체 껀' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[15]` | Quan niệm về “An cư lạc nghiệp” | Quan niệm về “An cư lạc nghiệp” | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (niệm, về, cư, lạc, nghiệp) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[24]` | Bản Che Căn | 车根村 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Bản Che Căn' \| Thực tế='车根村' \| Chuẩn H1='班车根村' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🔵 LOW | `blocks[12]` | Bản Lồng được chính quyền nhân dân định hướng là điểm đến chiến lược của du lịch Điện Biên | バン・ロンは、2026年から2035年のディエンビエン観光の戦略的観光地として位置づけられ | `omission` | Bỏ sót chủ thể 'chính quyền nhân dân' (人民政府/地元当局) trong câu bị động. | バン・ロンは、地元当局によって2026年から2035年のディエンビエン観光の戦略的観光地として位置づけられ |
| `ja` | 🔵 LOW | `title` | Bản Lồng - Điện Biên \| Deep Culture | バン・ロン - ディエンビエン省 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `ko` | 🔵 LOW | `title` | Bản Lồng - Điện Biên \| Deep Culture | 반롱 - 디엔비엔 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
