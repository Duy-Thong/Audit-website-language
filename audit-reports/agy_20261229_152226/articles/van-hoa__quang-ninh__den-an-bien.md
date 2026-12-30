# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/quang-ninh/den-an-bien`

- **Route:** `/van-hoa/quang-ninh/den-an-bien`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/quang-ninh/den-an-bien
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__quang-ninh__den-an-bien.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/quang-ninh/den-an-bien | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/quang-ninh/den-an-bien | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/quang-ninh/den-an-bien | 🟢 OK | 0 | 0 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/quang-ninh/den-an-bien | 🟡 MEDIUM | 3 | 0 | 3 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/quang-ninh/den-an-bien | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/quang-ninh/den-an-bien | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/quang-ninh/den-an-bien | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `zh` | 🟡 MEDIUM | `blocks[5]` | Đền An Biên nằm bên sườn núi Vẻn, thôn An Biên, phường Đông Triều, tỉnh Quảng Ninh, là di tích lịch sử quốc gia gắn với | 安边祠位于广宁省东潮坊安边村Vẻn山腰，是与女将黎真故乡相关的国家历史遗迹。祠庙空间处于Vẻn山、淡水河及周围群山之间，既带有历史遗迹的印记，也是世代民众尊崇祭祀女将的信仰场所。 | `vi_diacritic_in_cjk` | Trộn chữ Việt có dấu thật trong thân bài: 安边祠位于广宁省东潮坊安边村Vẻn山腰，是与女将黎真故乡相关的国家历史遗迹。祠庙空间处于Vẻn山、淡水河及周围群山之间，既带有历史遗迹的印记，也是世代民众尊崇祭祀女将的信仰场所。 | Chuẩn hóa/dịch lại sang đúng ngôn ngữ đích, không sót chữ Hán/tiếng Anh/chữ Việt có dấu. |
| `zh` | 🟡 MEDIUM | `blocks[6]` | Quê hương nữ tướng Lê Chân bên núi Vẻn | Vẻn山旁女将黎真的故乡 | `vi_diacritic_in_cjk` | Trộn chữ Việt có dấu thật trong thân bài: Vẻn山旁女将黎真的故乡 | Chuẩn hóa/dịch lại sang đúng ngôn ngữ đích, không sót chữ Hán/tiếng Anh/chữ Việt có dấu. |
| `zh` | 🟡 MEDIUM | `description, headings[3], blocks[5], blocks[6]` | núi Vẻn | Vẻn山 | `leftover_vietnamese` | Để sót từ tiếng Việt có dấu "Vẻn" ghép với chữ Hán "山" trong bản tiếng Trung. | 文山 (hoặc 温山) |
