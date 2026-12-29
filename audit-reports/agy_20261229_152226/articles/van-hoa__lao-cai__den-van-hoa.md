# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/lao-cai/den-van-hoa`

- **Route:** `/van-hoa/lao-cai/den-van-hoa`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/lao-cai/den-van-hoa
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__lao-cai__den-van-hoa.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/lao-cai/den-van-hoa | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/lao-cai/den-van-hoa | 🟠 HIGH | 3 | 2 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/lao-cai/den-van-hoa | 🟡 MEDIUM | 2 | 0 | 1 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/lao-cai/den-van-hoa | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/lao-cai/den-van-hoa | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/lao-cai/den-van-hoa | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/lao-cai/den-van-hoa | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ja` | 🟠 HIGH | `blocks[5]` | Quốc công Tiết chế Hưng Đạo Đại Vương Trần Quốc Tuấn | 国 công Tiết chế Hưng Đạo Đại Vương Trần Quốc Tuấn | `mixed_script` | Trộn chữ Hán '国' với cụm tiếng Việt có dấu chưa dịch. | Dịch đầy đủ sang tiếng Nhật: '国公節制興道大王チャン・クオック・トゥアン'. |
| `ja` | 🟠 HIGH | `blocks[7]` | giao Quốc Tuấn tiết chế... Hưng Đạo Vương từng đưa quân | 陳朝は国 Tuấn に水陸軍を統率させ... フン Đạo Vương が紅河を遡って | `mixed_script` | Trộn chữ Nhật ('国', 'フン') với từ tiếng Việt có dấu ('Tuấn', 'Đạo Vương'). Lặp lại 'フン Đạo Vương' ở blocks[11]. | Dịch/phiên âm đồng bộ sang tiếng Nhật ('クオック・トゥアン', 'フン・ダオ・ヴオン'). |
| `zh` | 🟠 HIGH | `blocks[5]` | Quốc công Tiết chế Hưng Đạo Đại Vương Trần Quốc Tuấn | 与国 công tiết chế 兴道大王陈国峻的信仰 | `mixed_script` | Trộn tiếng Việt có dấu 'công tiết chế' vào giữa câu tiếng Trung. | Sửa thành '国公节制兴道大王陈国峻'. |
| `en` | 🟡 MEDIUM | `headings[7]` | Bảo tàng tỉnh Lào Cai | tỉnh Lào Cai Museum | `untranslated_word` | Sót từ tiếng Việt 'tỉnh' trong tên địa điểm. Lặp lại ở blocks[15]. | Sửa thành 'Lao Cai Provincial Museum'. |
| `ja` | 🟡 MEDIUM | `headings[7]` | Bảo tàng tỉnh Lào Cai | tỉnh Lào Cai博物館 | `mixed_script` | Sót cụm tiếng Việt 'tỉnh Lào Cai' trộn với chữ Hán '博物館'. Lặp lại ở blocks[15]. | Sửa thành 'ラオカイ省博物館'. |
| `ko` | 🟡 MEDIUM | `headings[7]` | Bảo tàng tỉnh Lào Cai | tỉnh Lào Cai 박물관 | `mixed_script` | Sót cụm tiếng Việt 'tỉnh Lào Cai' trộn với tiếng Hàn. Lặp lại ở blocks[15]. | Sửa thành '라오까이성 박물관'. |
| `zh` | 🟡 MEDIUM | `headings[7]` | Bảo tàng tỉnh Lào Cai | tỉnh Lào Cai博物馆 | `mixed_script` | Sót cụm tiếng Việt 'tỉnh Lào Cai' trộn với chữ Hán. Lặp lại ở blocks[15]. | Sửa thành '老街省博物馆'. |
| `ko` | 🔵 LOW | `blocks[7]` | năm Đinh Tỵ (1257) | 정티년(1257년)에 | `wrong_terminology` | Can chi 'Đinh Tỵ' (丁巳) trong tiếng Hàn đọc là '정사년', không phải '정티년'. | Sửa '정티년' thành '정사년'. |
