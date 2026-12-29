# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/hoi-lim-am-vang-cau-hat-quan-ho-giua-vung-kinh-bac`

- **Route:** `/van-hoa/hoi-lim-am-vang-cau-hat-quan-ho-giua-vung-kinh-bac`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/hoi-lim-am-vang-cau-hat-quan-ho-giua-vung-kinh-bac
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__hoi-lim-am-vang-cau-hat-quan-ho-giua-vung-kinh-bac.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/hoi-lim-am-vang-cau-hat-quan-ho-giua-vung-kinh-bac | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/hoi-lim-am-vang-cau-hat-quan-ho-giua-vung-kinh-bac | 🟠 HIGH | 3 | 2 | 0 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/hoi-lim-am-vang-cau-hat-quan-ho-giua-vung-kinh-bac | 🟠 HIGH | 3 | 3 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/hoi-lim-am-vang-cau-hat-quan-ho-giua-vung-kinh-bac | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/hoi-lim-am-vang-cau-hat-quan-ho-giua-vung-kinh-bac | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/hoi-lim-am-vang-cau-hat-quan-ho-giua-vung-kinh-bac | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/hoi-lim-am-vang-cau-hat-quan-ho-giua-vung-kinh-bac | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ja` | 🟠 HIGH | `blocks[5]` | tục mời trầu, mời nước | 噛みタバコやお茶を勧める習わし | `mistranslation` | Dịch sai 'trầu' thành '噛みタバコ' (thuốc lá nhai) ở blocks[5], [14], [15], và ở blocks[23] dịch thành 'お茶やお酒' (trà và rượu). | Sửa '噛みタバコ' thành 'キンマ' và 'お茶やお酒' thành 'キンマと水'. |
| `ja` | 🟠 HIGH | `headings[1]` | Hội Lim - Âm vang câu hát Quan họ giữa miền Kinh Bắc | ハー・リム - キンバック地方に響くクアンホーの歌声 | `wrong_proper_name` | Dịch sai tên lễ hội 'Hội Lim' thành 'ハー・リム' (lặp lại ở description và blocks[4],[5],[7],[9],[10],[13],[19]). | Sửa 'ハー・リム' thành 'リム祭り'. |
| `ko` | 🟠 HIGH | `blocks[23]` | Hội Lim hôm nay... câu hát mời trầu, mời nước | 오늘의 힘 리엠에는... 차와 물을 권하는 노래 | `mistranslation` | Dịch sai 'Hội Lim' thành '힘 리엠' (lặp lại ở blocks[24]) và dịch 'trầu' (trầu cau) thành '차' (trà). | Sửa '힘 리엠' thành '림 축제' và '차와 물' thành '구장과 물'. |
| `ko` | 🟠 HIGH | `blocks[7]` | lăng tướng công Nguyễn Đình Diễn | 응우옌 딘 지엔 장군의 황제릉 | `mistranslation` | Dịch sai 'lăng tướng công' (lăng mộ vị tướng) thành '황제릉' (lăng hoàng đế). Lặp lại ở blocks[12]. | Sửa '황제릉' thành '묘(또는 장군 묘)'. |
| `ko` | 🟠 HIGH | `headings[1]` | Hội Lim - Âm vang câu hát Quan họ giữa miền Kinh Bắc | 림 축제 - 낙랑 땅에서 울려 퍼지는 관호의 노래 | `wrong_proper_name` | Dịch sai địa danh 'Kinh Bắc' thành '낙랑' (Lạc Lãng / Nangnang). Lặp lại ở description, headings[4], blocks[5],[10],[19]. | Sửa '낙랑' thành '낀박(Kinh Bắc)'. |
| `zh` | 🟡 MEDIUM | `blocks[21]` | thị trấn Lim... Hội Lim... đồi Lim | Lim镇少年儿童官贺俱乐部 / 如今的Lim会... 登上Lim山 | `untranslated_term` | Sót chữ Latin 'Lim' trong câu tiếng Trung ở blocks[21], [23], [24] (các đoạn trên đã dịch là '林会', '林丘'). | Sửa 'Lim镇', 'Lim会', 'Lim山' thành '林镇', '林会', '林丘'. |
| `ja` | 🔵 LOW | `blocks[14]` | nón quai thao | クアンタオ帽 | `wrong_proper_name` | Ghi sai phiên âm 'nón quai thao' thành 'クアンタオ帽' (thiếu âm 'i' của 'quai'). | Sửa thành 'クアイタオ帽'. |
