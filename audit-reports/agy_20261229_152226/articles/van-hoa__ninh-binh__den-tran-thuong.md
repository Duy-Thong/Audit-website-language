# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ninh-binh/den-tran-thuong`

- **Route:** `/van-hoa/ninh-binh/den-tran-thuong`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ninh-binh/den-tran-thuong
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ninh-binh__den-tran-thuong.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ninh-binh/den-tran-thuong | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ninh-binh/den-tran-thuong | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ninh-binh/den-tran-thuong | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ninh-binh/den-tran-thuong | 🟠 HIGH | 3 | 3 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ninh-binh/den-tran-thuong | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ninh-binh/den-tran-thuong | 🟡 MEDIUM | 2 | 0 | 1 | 1 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ninh-binh/den-tran-thuong | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `en` | 🟠 HIGH | `headings[5], blocks[14]` | Làng lụa Nha Xá | lụa Nha Xá Village | `leftover_vietnamese` | Sót từ tiếng Việt 'lụa' viết thường trong tên địa điểm tiếng Anh. | Nha Xa Silk Village |
| `ja` | 🟠 HIGH | `headings[5], blocks[14]` | Làng lụa Nha Xá | lụa Nha Xá村 | `leftover_vietnamese` | Sót từ tiếng Việt 'lụa' viết thường trộn với chữ Hán '村'. | ニャサー絹織物村 |
| `ko` | 🟠 HIGH | `headings[5], blocks[14]` | Làng lụa Nha Xá | lụa Nha Xá 마을 | `leftover_vietnamese` | Sót từ tiếng Việt 'lụa' viết thường trong tên địa điểm tiếng Hàn. | 나사 비단 마을 |
| `zh` | 🟠 HIGH | `blocks[4]` | ...gắn với Quốc công Tiết chế Hưng Đạo Đại Vương Trần Quốc Tuấn... | ...与国公社制兴道大王陈国峻... | `mistranslation` | Chức danh lịch sử 'Quốc công Tiết chế' bị dịch sai thành '国公社制' (nhầm 'Tiết' thành 'xã'). | 国公节制兴道大王陈国峻 |
| `zh` | 🟠 HIGH | `headings[5], blocks[14]` | Làng lụa Nha Xá | lụa Nha Xá村 | `leftover_vietnamese` | Sót từ tiếng Việt 'lụa' viết thường trộn với chữ Hán '村'. | 芽舍丝绸村 |
| `zh` | 🟠 HIGH | `headings[7], blocks[16]` | Chùa Bầu | ầu寺 | `corrupted_text` | Tên địa danh 'Chùa Bầu' bị cắt cụt/lỗi ký tự còn 'ầu寺' (chữ Việt có dấu mất phụ âm đầu trộn với chữ Hán). | 宝寺（Bầu寺） |
| `de` | 🟡 MEDIUM | `blocks[9]` | Lễ phát lương Đức Thánh Trần được tổ chức vào đêm 14 tháng Giêng âm lịch... | Die Lễ phát lương Đức Thánh Trần wird in der Nacht des 14. Januar... | `leftover_vietnamese` | Giữ nguyên cụm tiếng Việt 'Lễ phát lương Đức Thánh Trần' giữa câu tiếng Đức mà không dịch hoặc chú thích. | Die Reisverteilungszeremonie des Heiligen Trần (Lễ phát lương Đức Thánh Trần) |
| `ja` | 🟡 MEDIUM | `blocks[6]` | ...cùng hai dãy giải vũ, Nhà Mẫu và hệ thống giếng cổ. | ...2列の解宇、母屋、および古井戸システムを含みます。 | `cultural_term_mistranslation` | 'Nhà Mẫu' (điện thờ Thánh Mẫu) bị dịch thành '母屋' (nhà chính trong kiến trúc dân dụng Nhật). | 聖母殿（またはマウ祠） |
| `ko` | 🟡 MEDIUM | `description, blocks[4], blocks[5], blocks[9]` | Hưng Đạo Đại Vương Trần Quốc Tuấn | 흥도아이 대왕 쩐꾸옥뚜언 | `proper_name_error` | Phiên âm sai 'Hưng Đạo Đại Vương' thành '흥도아이 대왕' (lẫn âm Đạo + Đại). | 흥다오 대왕 쩐꾸옥뚜언 |
| `de` | 🔵 LOW | `description, blocks[4]` | ...là Di tích quốc gia đặc biệt... | ...und ist ein nationales Sondendenkmal... | `spelling_error` | Lỗi chính tả tiếng Đức 'Sondendenkmal' thay vì 'Sonderdenkmal'. | Sonderdenkmal |
