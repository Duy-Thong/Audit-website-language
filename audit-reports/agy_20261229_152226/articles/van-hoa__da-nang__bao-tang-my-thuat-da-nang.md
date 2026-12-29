# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/da-nang/bao-tang-my-thuat-da-nang`

- **Route:** `/van-hoa/da-nang/bao-tang-my-thuat-da-nang`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/da-nang/bao-tang-my-thuat-da-nang
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__da-nang__bao-tang-my-thuat-da-nang.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/da-nang/bao-tang-my-thuat-da-nang | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/da-nang/bao-tang-my-thuat-da-nang | 🟡 MEDIUM | 3 | 0 | 2 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/da-nang/bao-tang-my-thuat-da-nang | 🟡 MEDIUM | 4 | 0 | 3 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/da-nang/bao-tang-my-thuat-da-nang | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/da-nang/bao-tang-my-thuat-da-nang | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/da-nang/bao-tang-my-thuat-da-nang | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/da-nang/bao-tang-my-thuat-da-nang | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ja` | 🟡 MEDIUM | `blocks[16]` | Chùa Bát Nhã | Bát Nhã寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Nhã寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[18]` | Chùa Phổ Đà | Phổ Đà寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Phổ, Đà寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[16]` | Chùa Bát Nhã | Bát Nhã 사찰 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Nhã) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[18]` | Chùa Phổ Đà | Phổ Đà 사찰 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Phổ, Đà) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[5]` | Bảo tàng Mỹ thuật Đà Nẵng tọa lạc tại số 78 Lê Duẩn, phường Hải Châu, thành phố Đà Nẵng | 다낭 미술관은 다낭시 하이쩌우坊 레주언 78번지에 위치하며... | `mixed_script` | Trộn chữ Hán '坊' vào văn bản tiếng Hàn. | Thay '하이쩌우坊' bằng '하이쩌우동'. |
| `zh` | 🟡 MEDIUM | `blocks[16]` | Chùa Bát Nhã | Bát Nhã寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Nhã寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[18]` | Chùa Phổ Đà | Phổ Đà寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Phổ, Đà寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `ja` | 🔵 LOW | `title` | Bảo tàng Mỹ thuật Đà Nẵng - Đà Nẵng \| Deep Culture | ダナン美術館 - ダナン \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `ko` | 🔵 LOW | `title` | Bảo tàng Mỹ thuật Đà Nẵng - Đà Nẵng \| Deep Culture | 다낭 미술관 - 다낭 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
