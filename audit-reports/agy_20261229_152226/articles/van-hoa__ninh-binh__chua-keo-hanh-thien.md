# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ninh-binh/chua-keo-hanh-thien`

- **Route:** `/van-hoa/ninh-binh/chua-keo-hanh-thien`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ninh-binh/chua-keo-hanh-thien
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ninh-binh__chua-keo-hanh-thien.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ninh-binh/chua-keo-hanh-thien | 🔵 LOW | 1 | 0 | 0 | 1 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ninh-binh/chua-keo-hanh-thien | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ninh-binh/chua-keo-hanh-thien | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ninh-binh/chua-keo-hanh-thien | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ninh-binh/chua-keo-hanh-thien | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ninh-binh/chua-keo-hanh-thien | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ninh-binh/chua-keo-hanh-thien | 🔵 LOW | 1 | 0 | 0 | 1 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `blocks[6]` | Tam quan nội kiêm gác chuông, Phủ Mẫu, hai dãy hành lang | 종루를 겸한 내삼관문, 부모당, 두 줄의 행랑 | `cultural_term_error` | 'Phủ Mẫu' (điện thờ Thánh Mẫu) bị dịch nhầm thành '부모당' (Phụ mẫu đường - nhà thờ cha mẹ). | 마우 사당 (또는 모신당) |
| `de` | 🟡 MEDIUM | `blocks[10]` | ba bia đá thời Lê Trung Hưng tại Chùa Keo Hành Thiện | drei Steinsteine aus der Zeit der Lê Trung Hưng in der Pagode Keo Hành Thiện | `typo_mistranslation` | Lỗi đánh máy/dịch 'Steinsteine' (đá-đá) thay vì 'Steinstelen' (bia đá). | drei Steinstelen |
| `de` | 🟡 MEDIUM | `blocks[5]` | xây dựng Chùa Keo ở khu vực Thái Bình cũ | errichtete die Pagode Keo im Gebiet des heutigen Thái Bình | `mistranslation` | Dịch ngược nghĩa 'Thái Bình cũ' thành 'des heutigen Thái Bình' (Thái Bình ngày nay). | im Gebiet des ehemaligen Thái Bình |
| `fr` | 🟡 MEDIUM | `blocks[5]` | xây dựng Chùa Keo ở khu vực Thái Bình cũ | construisit la pagode Keo dans la région de l'actuelle Thái Bình | `mistranslation` | Dịch ngược nghĩa 'Thái Bình cũ' thành 'l'actuelle Thái Bình' (Thái Bình hiện nay). | dans la région de l'ancienne Thái Bình |
| `zh` | 🟡 MEDIUM | `blocks[5]` | gắn với chùa Nghiêm Quang, được Dương Không Lộ dựng vào năm Tân Sửu 1061 | 与原光寺相关，该寺由阳空路于李圣宗时期的新丑年（1061年） | `proper_noun_error` | 'chùa Nghiêm Quang' bị viết sai chữ Hán thành '原光寺' (Nguyên Quang tự) thay vì '严光寺'. | 严光寺 |
| `zh` | 🟡 MEDIUM | `blocks[6]` | Đền Thánh, nhà Ký đồ, nhà Tổ, nhà oản, nhà bếp | 圣殿、忌日房、祖堂、饼房、厨房 | `mistranslation` | 'nhà Ký đồ' bị dịch nhầm thành '忌日房' (phòng ngày giỗ). | 记图房 (hoặc giữ phiên âm kèm chú thích) |
| `en` | 🔵 LOW | `blocks[12]` | múa rối, chèo cạn, bơi trải, cờ tướng | water puppetry, dry cheo, boat racing, Chinese chess | `mistranslation` | Bản tiếng Việt ghi 'múa rối' (nói chung), bản tiếng Anh thêm thành 'water puppetry' (múa rối nước). | puppetry, dry cheo, boat racing, Chinese chess |
| `es` | 🔵 LOW | `blocks[9]` | theo kiểu chồng diêm hai tầng tám mái | según el estilo chồng diêm de dos pisos y ocho aleros | `untranslated_term` | Để sót từ tiếng Việt 'chồng diêm' (và 'nhà Tổ, nhà oản', 'thần đạo' ở các đoạn trên) giữa câu tiếng Tây Ban Nha. | estilo de aleros superpuestos (chồng diêm) |
