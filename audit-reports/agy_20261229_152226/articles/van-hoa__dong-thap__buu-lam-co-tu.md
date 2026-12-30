# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/dong-thap/buu-lam-co-tu`

- **Route:** `/van-hoa/dong-thap/buu-lam-co-tu`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/dong-thap/buu-lam-co-tu
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__dong-thap__buu-lam-co-tu.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/dong-thap/buu-lam-co-tu | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/dong-thap/buu-lam-co-tu | 🔵 LOW | 1 | 0 | 0 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/dong-thap/buu-lam-co-tu | 🔵 LOW | 1 | 0 | 0 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/dong-thap/buu-lam-co-tu | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/dong-thap/buu-lam-co-tu | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/dong-thap/buu-lam-co-tu | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/dong-thap/buu-lam-co-tu | 🟡 MEDIUM | 2 | 0 | 2 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `en` | 🟠 HIGH | `headings[3]` | Ba long trụ và năm bộ bao lam trong chánh điện | Three long pillars and five sets of bao lam in the main hall | `mistranslation` | 'long trụ' (cột rồng / 龍柱) bị dịch nhầm chữ Hán-Việt 'long' thành tính từ tiếng Anh 'long' (dài); lỗi lặp lại ở blocks[5], [6], [7], [11]. | Dịch 'long trụ' thành 'dragon pillars' ở cả tiêu đề và các đoạn văn bản liên quan. |
| `en` | 🟡 MEDIUM | `blocks[8]` | Đáng chú ý nhất là các mảng chạm Cửu long tranh châu và mẫu đơn – chim trĩ | Most notable are the carvings of Cửu long tranh châu and mẫu đơn – chim trĩ | `vi_leftover` | Sót nguyên cụm từ tiếng Việt 'Cửu long tranh châu' và 'mẫu đơn – chim trĩ' chưa dịch giữa câu tiếng Anh. | Dịch thành 'Nine Dragons vying for the pearl and peony – pheasant'. |
| `es` | 🟡 MEDIUM | `blocks[7]` | gồm ba phần chính: tiền đường, chánh điện và hậu tổ. | y consta de tres partes principales: tiền đường, chánh điện y hậu tổ. | `vi_leftover` | Sót nguyên các từ tiếng Việt 'tiền đường, chánh điện, hậu tổ' chưa dịch giữa câu tiếng Tây Ban Nha. | Dịch thành 'vestíbulo (tiền đường), sala principal (chánh điện) y sala ancestral (hậu tổ)'. |
| `es` | 🟡 MEDIUM | `blocks[8]` | Đáng chú ý nhất là các mảng chạm Cửu long tranh châu và mẫu đơn – chim trĩ | Lo más notable son los paneles tallados de Cửu long tranh châu y mẫu đơn – chim trĩ | `vi_leftover` | Sót nguyên cụm từ tiếng Việt 'Cửu long tranh châu' và 'mẫu đơn – chim trĩ' chưa dịch giữa câu tiếng Tây Ban Nha. | Dịch thành 'Nueve Dragones disputándose la perla y peonía – faisán'. |
| `ja` | 🔵 LOW | `title` | Bửu Lâm Cổ Tự - Đồng Tháp \| Deep Culture | ブウ・ラム古寺 - ドンタップ省 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `ko` | 🔵 LOW | `title` | Bửu Lâm Cổ Tự - Đồng Tháp \| Deep Culture | 부우럼 고사 - 동탑 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
