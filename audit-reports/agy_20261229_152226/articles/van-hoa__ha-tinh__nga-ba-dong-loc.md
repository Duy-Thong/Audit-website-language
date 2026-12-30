# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ha-tinh/nga-ba-dong-loc`

- **Route:** `/van-hoa/ha-tinh/nga-ba-dong-loc`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ha-tinh/nga-ba-dong-loc
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ha-tinh__nga-ba-dong-loc.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ha-tinh/nga-ba-dong-loc | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ha-tinh/nga-ba-dong-loc | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ha-tinh/nga-ba-dong-loc | 🟠 HIGH | 2 | 1 | 0 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ha-tinh/nga-ba-dong-loc | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ha-tinh/nga-ba-dong-loc | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ha-tinh/nga-ba-dong-loc | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ha-tinh/nga-ba-dong-loc | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ja` | 🟠 HIGH | `blocks[11]` | 10 nữ thanh niên xung phong thuộc Tiểu đội 4, Đại đội 552. | 第552大隊第4小隊の10人の女性青年突撃隊員の命が奪われました。 | `mistranslation` | 'Đại đội 552' (Company) bị dịch nhầm thành '第552大隊' (Tiểu đoàn 552). | 第552中隊第4小隊 |
| `ko` | 🟠 HIGH | `blocks[11]` | 10 nữ thanh niên xung phong thuộc Tiểu đội 4, Đại đội 552. | 552대대 4소대 소속 10명의 여성 청년돌격대원이 목숨을 잃었습니다. | `mistranslation` | 'Đại đội 552' (중대) bị dịch nhầm thành '552대대' (Tiểu đoàn 552). | 552중대 4소대 |
| `zh` | 🟠 HIGH | `blocks[11]` | 10 nữ thanh niên xung phong thuộc Tiểu đội 4, Đại đội 552. | 猛烈的轰炸夺去了552大队4小队10名女青年突击队员的生命。 | `mistranslation` | 'Đại đội 552' (连/中队) bị dịch nhầm thành '552大队' (Tiểu đoàn 552). | 552连4小队 |
| `ja` | 🟡 MEDIUM | `blocks[5]` | là địa chỉ đỏ để tưởng niệm, giáo dục truyền thống | 民族の忘れられない年月について学ぶための赤い地址となっています。 | `foreign_word_leakage` | Dùng từ tiếng Trung '地址' (địa chỉ) không tự nhiên trong câu tiếng Nhật. | 民族の忘れられない年月について学ぶための赤い聖地となっています。 |
| `ko` | 🔵 LOW | `title` | Ngã ba Đồng Lộc - Hà Tĩnh \| Deep Culture | 동록 삼거리 - 하띤 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
