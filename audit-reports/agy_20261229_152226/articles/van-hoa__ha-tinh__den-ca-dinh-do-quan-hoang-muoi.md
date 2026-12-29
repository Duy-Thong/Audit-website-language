# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ha-tinh/den-ca-dinh-do-quan-hoang-muoi`

- **Route:** `/van-hoa/ha-tinh/den-ca-dinh-do-quan-hoang-muoi`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ha-tinh/den-ca-dinh-do-quan-hoang-muoi
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ha-tinh__den-ca-dinh-do-quan-hoang-muoi.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ha-tinh/den-ca-dinh-do-quan-hoang-muoi | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ha-tinh/den-ca-dinh-do-quan-hoang-muoi | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ha-tinh/den-ca-dinh-do-quan-hoang-muoi | 🟠 HIGH | 2 | 2 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ha-tinh/den-ca-dinh-do-quan-hoang-muoi | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ha-tinh/den-ca-dinh-do-quan-hoang-muoi | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ha-tinh/den-ca-dinh-do-quan-hoang-muoi | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ha-tinh/den-ca-dinh-do-quan-hoang-muoi | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do & Gợi ý sửa |
|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `blocks[5]` | Đền Cả – Dinh Đô Quan Hoàng Mười hiện thuộc tổ dân phố Hầu Đền, phường Bắc Hồng Lĩnh... | Cả 사당 – Quan Hoàng Mười 저택 hiện thuộc tổ dân phố Hầu Đền, phường Bắc Hồng Lĩnh... | `untranslated_fragment` | Các đoạn blocks[4], [5], [7], [11], [13], [14] chỉ thay mỗi tên đền sang tiếng Hàn rồi giữ nguyên toàn bộ câu tiếng Việt phía sau. **→ Gợi ý:** Dịch đầy đủ toàn bộ nội dung thân bài sang tiếng Hàn. |
| `ko` | 🟠 HIGH | `headings[2]` | Đền Cả – Dinh Đô Quan Hoàng Mười bên ngã ba sông linh thiêng | Cả 사당 – Quan Hoàng Mười 저택 bên ngã ba sông linh thiêng | `untranslated_fragment` | Dịch nửa vời, còn sót nguyên cụm tiếng Việt 'bên ngã ba sông linh thiêng' trong tiêu đề tiếng Hàn. **→ Gợi ý:** Dịch đầy đủ sang tiếng Hàn: '신성한 세 강 합류 지점의 까 사당 – 꾸안호앙무어이 저택'. |
| `zh` | 🟠 HIGH | `blocks[5]` | ...gắn với tín ngưỡng thờ Quan Hoàng Mười và đời sống tâm linh lâu đời của người dân xứ Nghệ. | ...与十皇爷信仰及乂安地区人民悠久的 spiritual 生活紧密相连。 | `leftover_foreign_word` | Còn sót từ tiếng Anh 'spiritual' xen giữa câu tiếng Trung. **→ Gợi ý:** Thay 'spiritual 生活' bằng '精神生活'. |
