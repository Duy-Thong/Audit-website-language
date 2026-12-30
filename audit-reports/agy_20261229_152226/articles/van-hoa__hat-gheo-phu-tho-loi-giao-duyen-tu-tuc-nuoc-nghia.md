# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/hat-gheo-phu-tho-loi-giao-duyen-tu-tuc-nuoc-nghia`

- **Route:** `/van-hoa/hat-gheo-phu-tho-loi-giao-duyen-tu-tuc-nuoc-nghia`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/hat-gheo-phu-tho-loi-giao-duyen-tu-tuc-nuoc-nghia
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__hat-gheo-phu-tho-loi-giao-duyen-tu-tuc-nuoc-nghia.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/hat-gheo-phu-tho-loi-giao-duyen-tu-tuc-nuoc-nghia | 🟠 HIGH | 2 | 1 | 0 | 1 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/hat-gheo-phu-tho-loi-giao-duyen-tu-tuc-nuoc-nghia | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/hat-gheo-phu-tho-loi-giao-duyen-tu-tuc-nuoc-nghia | 🟡 MEDIUM | 6 | 0 | 6 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/hat-gheo-phu-tho-loi-giao-duyen-tu-tuc-nuoc-nghia | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/hat-gheo-phu-tho-loi-giao-duyen-tu-tuc-nuoc-nghia | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/hat-gheo-phu-tho-loi-giao-duyen-tu-tuc-nuoc-nghia | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/hat-gheo-phu-tho-loi-giao-duyen-tu-tuc-nuoc-nghia | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `en` | 🟠 HIGH | `blocks` | Hát ghẹo Phú Thọ là lối hát đối đáp nam nữ gắn với tục kết nghĩa giữa các làng người Việt và người Mường... | [Missing lead paragraph; en.blocks[4] starts directly at heading 'From the custom of sworn brotherhood...'] | `missing_block` | en.blocks has 23 items vs vi.blocks 24 items because the lead paragraph (vi.blocks[4]) was omitted. | Insert the English translation of vi.blocks[4] at en.blocks[4]. |
| `ja` | 🟠 HIGH | `blocks` | Hát ghẹo Phú Thọ là lối hát đối đáp nam nữ gắn với tục kết nghĩa giữa các làng người Việt và người Mường... | [Missing lead paragraph; ja.blocks[4] starts directly at heading '擬兄弟関係の習俗から民間伝承へ'] | `missing_block` | ja.blocks has 23 items vs vi.blocks 24 items because the lead paragraph (vi.blocks[4]) was omitted. | Insert the Japanese translation of vi.blocks[4] at ja.blocks[4]. |
| `zh` | 🟠 HIGH | `blocks` | Hát ghẹo Phú Thọ là lối hát đối đáp nam nữ gắn với tục kết nghĩa giữa các làng người Việt và người Mường... | [Missing lead paragraph; zh.blocks[4] starts directly at heading '从结义水义习俗到民间传说'] | `missing_block` | zh.blocks has 23 items vs vi.blocks 24 items because the lead paragraph (vi.blocks[4]) was omitted. | Insert the Chinese translation of vi.blocks[4] at zh.blocks[4]. |
| `ja` | 🟡 MEDIUM | `blocks[13]` | bên nào cũng xưng “em” với bên kia, không phân biệt tuổi tác. | どちらの側も相手を「エム（em）」と呼び、年齢の違いは問わない。 | `mistranslation` | Vietnamese 'xưng em với bên kia' means each side refers to itself as 'em', whereas Japanese says each side calls the other party 'em'. | どちらの側も相手に対して自分を「エム（em）」と称し、年齢の違いは問わない。 |
| `ko` | 🟡 MEDIUM | `blocks[12]` | Một cuộc hát lần lượt đi qua bốn chặng. Mở đầu là ví đãi trầu. Quan chị mời trầu, song quan anh thường chưa nhận ngay, n | Bốn chặng hát và quy tắc ứng xử giữa quan anh, quan chị | `en_phrase_in_ko` | Lẫn cụm chữ Latin/tiếng Anh (quan anh) trong văn bản tiếng Hàn. | Kiểm tra và dịch sang tiếng Hàn nếu không phải tên riêng cần giữ. |
| `ko` | 🟡 MEDIUM | `blocks[13]` | Cuộc hát ghẹo có cả phường chủ và phường khách | Một cuộc hát lần lượt đi qua bốn chặng. Mở đầu là ví đãi trầu. Quan chị mời trầu, song quan anh thường chưa nhận ngay, n | `en_phrase_in_ko` | Lẫn cụm chữ Latin/tiếng Anh (song quan anh) trong văn bản tiếng Hàn. | Kiểm tra và dịch sang tiếng Hàn nếu không phải tên riêng cần giữ. |
| `ko` | 🟡 MEDIUM | `blocks[15]` | Chính những quy tắc ấy phân biệt hát ghẹo với các lối giao duyên tự do. Qua lời mời trầu, câu đối đáp và lời tiễn chân, | Cách xưng hô thể hiện sự khiêm nhường: bên nào cũng xưng “em” với bên kia, không phân biệt tuổi tác. Dù quý mến nhau, ha | `en_phrase_in_ko` | Lẫn cụm chữ Latin/tiếng Anh (anh em) trong văn bản tiếng Hàn. | Kiểm tra và dịch sang tiếng Hàn nếu không phải tên riêng cần giữ. |
| `ko` | 🟡 MEDIUM | `blocks[20]` | Hiện các nghệ nhân đang truyền dạy cho lớp trẻ. Gần đây, hát ghẹo được đưa vào hoạt động ngoại khóa tại trường tiểu học | Chặng đường gìn giữ từng không ít trở ngại. Khảo sát đầu năm 2013 của Bùi Trọng Hiền cho thấy tục hát nước nghĩa khi ấy | `en_phrase_in_ko` | Lẫn cụm chữ Latin/tiếng Anh (vai nam) trong văn bản tiếng Hàn. | Kiểm tra và dịch sang tiếng Hàn nếu không phải tên riêng cần giữ. |
| `ko` | 🟡 MEDIUM | `blocks[24]` | blocks[24] | Tương truyền, bè gỗ dựng đình năm xưa đã rời được chỗ cạn trong tiếng hát và những đôi tay cùng đẩy. Hôm nay, khi học tr | `en_phrase_in_ko` | Lẫn cụm chữ Latin/tiếng Anh (mai sau) trong văn bản tiếng Hàn. | Kiểm tra và dịch sang tiếng Hàn nếu không phải tên riêng cần giữ. |
| `ko` | 🟡 MEDIUM | `blocks[4]` | Hát ghẹo Phú Thọ là lối hát đối đáp nam nữ gắn với tục kết nghĩa giữa các làng người Việt và người Mường. Cuộc hát có nh | Hát ghẹo Phú Thọ là lối hát đối đáp nam nữ gắn với tục kết nghĩa giữa các làng người Việt và người Mường. Cuộc hát có nh | `en_phrase_in_ko` | Lẫn cụm chữ Latin/tiếng Anh (quan anh) trong văn bản tiếng Hàn. | Kiểm tra và dịch sang tiếng Hàn nếu không phải tên riêng cần giữ. |
| `en` | 🔵 LOW | `blocks[17]` | do Nghệ nhân Ưu tú Phạm Thị Doanh làm trưởng phường. | with Nghệ nhân Ưu tú Phạm Thị Doanh as its head. | `untranslated_term` | The Vietnamese honorific title 'Nghệ nhân Ưu tú' is left untranslated in an English sentence. | Translate 'Nghệ nhân Ưu tú' as 'Meritorious Artisan'. |
