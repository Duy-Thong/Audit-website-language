# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/dong-nai/chua-dai-phuoc`

- **Route:** `/van-hoa/dong-nai/chua-dai-phuoc`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/dong-nai/chua-dai-phuoc
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__dong-nai__chua-dai-phuoc.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/dong-nai/chua-dai-phuoc | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/dong-nai/chua-dai-phuoc | 🟠 HIGH | 7 | 6 | 0 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/dong-nai/chua-dai-phuoc | 🔵 LOW | 1 | 0 | 0 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/dong-nai/chua-dai-phuoc | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/dong-nai/chua-dai-phuoc | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/dong-nai/chua-dai-phuoc | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/dong-nai/chua-dai-phuoc | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ja` | 🟠 HIGH | `blocks[5]` | qua tên gọi dân gian “chùa Ông Tám” | また「オンバット寺」という通称で仏教活動の場として親しまれ | `wrong_name` | Dịch sai tên dân gian 'Ông Tám' thành 'オンバット' (Ông Bát). | オンタム寺 |
| `ja` | 🟠 HIGH | `blocks[6]` | Câu chuyện phía sau tên gọi “chùa Ông Tám” | 「オンバット寺」という名称の背景にある物語 | `wrong_name` | Dịch sai tên dân gian 'Ông Tám' thành 'オンバット' (Ông Bát). | 「オンタム寺」という名称の背景にある物語 |
| `ja` | 🟠 HIGH | `blocks[8]` | quen gọi đây là chùa Ông Tám... từ đó tên gọi “Ông Tám” được dùng để gọi ngôi chùa. | この寺をオンバット寺と呼び慣れています... 「オンバット」という名称が寺を指すのに使われるようになりました。 | `wrong_name` | Dịch sai tên dân gian 'Ông Tám' thành 'オンバット' (Ông Bát). | オンタム寺 / 「オンタム」 |
| `ja` | 🟠 HIGH | `blocks[9]` | cái tên chùa Ông Tám vẫn được người dân sử dụng | オンバット寺という名称は正式名称と並行して人々に使われ続け | `wrong_name` | Dịch sai tên dân gian 'Ông Tám' thành 'オンバット' (Ông Bát). | オンタム寺 |
| `ja` | 🟠 HIGH | `description` | Chùa Đại Phước (chùa Ông Tám) ... phần mộ của quan Khâm sai đại thần Võ Quốc công | ダイフオック寺（オンバット寺）... 欽差大臣ヴォ・クアン公の墓所遺跡と深く結びついています。 | `wrong_name` | Dịch sai hai tên riêng: 'Ông Tám' bị dịch thành 'オンバット' (Ông Bát) và 'Võ Quốc công' bị dịch thành 'ヴォ・クアン公' (Võ Quang). | オンタム寺 / ヴォ・クオック公 |
| `ja` | 🟠 HIGH | `headings[3]` | Câu chuyện phía sau tên gọi “chùa Ông Tám” | 「オンバット寺」という名称の背景にある物語 | `wrong_name` | Dịch sai tên dân gian 'Ông Tám' thành 'オンバット' (Ông Bát - đọc âm Hán-Việt của số 8 'Bát' thay vì 'Tám'). | 「オンタム寺」という名称の背景にある物語 |
| `ja` | 🔵 LOW | `title` | Chùa Đại Phước - Đồng Nai \| Deep Culture | ダイフオック寺 - ドンナイ省 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `ko` | 🔵 LOW | `title` | Chùa Đại Phước - Đồng Nai \| Deep Culture | 다이프억 사원 - 동나이 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
