# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/le-hoi-ok-om-bok-va-duong-dua-ghe-ngo-cua-nguoi-khmer-nam-bo-khi-ca-dong-song-ho-reo`

- **Route:** `/van-hoa/le-hoi-ok-om-bok-va-duong-dua-ghe-ngo-cua-nguoi-khmer-nam-bo-khi-ca-dong-song-ho-reo`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/le-hoi-ok-om-bok-va-duong-dua-ghe-ngo-cua-nguoi-khmer-nam-bo-khi-ca-dong-song-ho-reo
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__le-hoi-ok-om-bok-va-duong-dua-ghe-ngo-cua-nguoi-khmer-nam-bo-khi-ca-dong-song-ho-reo.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/le-hoi-ok-om-bok-va-duong-dua-ghe-ngo-cua-nguoi-khmer-nam-bo-khi-ca-dong-song-ho-reo | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/le-hoi-ok-om-bok-va-duong-dua-ghe-ngo-cua-nguoi-khmer-nam-bo-khi-ca-dong-song-ho-reo | 🟠 HIGH | 3 | 1 | 2 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/le-hoi-ok-om-bok-va-duong-dua-ghe-ngo-cua-nguoi-khmer-nam-bo-khi-ca-dong-song-ho-reo | 🟠 HIGH | 3 | 1 | 2 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/le-hoi-ok-om-bok-va-duong-dua-ghe-ngo-cua-nguoi-khmer-nam-bo-khi-ca-dong-song-ho-reo | 🟡 MEDIUM | 3 | 0 | 3 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/le-hoi-ok-om-bok-va-duong-dua-ghe-ngo-cua-nguoi-khmer-nam-bo-khi-ca-dong-song-ho-reo | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/le-hoi-ok-om-bok-va-duong-dua-ghe-ngo-cua-nguoi-khmer-nam-bo-khi-ca-dong-song-ho-reo | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/le-hoi-ok-om-bok-va-duong-dua-ghe-ngo-cua-nguoi-khmer-nam-bo-khi-ca-dong-song-ho-reo | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ja` | 🟠 HIGH | `blocks[11]` | đường đua ghe Ngo | ガイドボートレース | `mistranslation` | Dịch nhầm 'ghe Ngo' thành 'ガイドボート' (guide boat) xuyên suốt bài (description, headings, blocks[4,11,15,16,19,20]). | Dịch là 'ゴ船' (ンゴ船 / ゲ・ンゴ) hoặc 'クメールの伝統長舟（ゲ・ンゴ）'. |
| `ko` | 🟠 HIGH | `blocks[7]` | Lễ đút cốm dẹp (làm từ nếp non rang chín, giã dẹp) | 뻬(편곡한 어린 찹쌀) 먹이기 의례 | `mistranslation` | Dịch 'giã dẹp' thành '편곡한' (biên khúc / phối khí âm nhạc) và gọi cốm dẹp là '뻬' (cũng lặp ở blocks[12,13,19]). | Dịch là '꼼젭(어린 찹쌀을 볶아 납작하게 찧은 것)'. |
| `en` | 🟡 MEDIUM | `headings` | headings[0]: Lễ hội Ok Om Bok... (4 phần tử) | headings[0]: Lễ hội...; headings[1]: Ok Om Bok Festival... (5 phần tử) | `array_mismatch` | Sót h1 tiếng Việt chưa dịch ở headings[0] và lặp tiêu đề tiếng Anh ở headings[1] (blocks[2] và blocks[4] tương tự). | Xóa phần tử h1 tiếng Việt dư ở headings[0] và blocks[2], chỉ giữ bản dịch. |
| `ja` | 🟡 MEDIUM | `blocks[12]` | dây trầu 12 lá (12 tháng) và dây cau 7 trái (7 ngày) | 12枚の葉（12ヶ月）のビンロウの蔓と7個の実（7日）のキンマの蔓 | `mistranslation` | Đảo ngược 'trầu' và 'cau': trầu là キンマ (kinma), cau là ビンロウ (binrō). | Sửa thành '12枚の葉（12ヶ月）のキンマの蔓と7個の実（7日）のビンロウの蔓'. |
| `ja` | 🟡 MEDIUM | `headings` | headings[0]: Lễ hội Ok Om Bok... (4 phần tử) | headings[0]: Lễ hội...; headings[1]: 南部クメール人の... (5 phần tử) | `array_mismatch` | Sót h1 tiếng Việt chưa dịch ở headings[0] và lặp tiêu đề tiếng Nhật ở headings[1] (blocks[2] và blocks[4] tương tự). | Xóa phần tử h1 tiếng Việt dư ở headings[0] và blocks[2], chỉ giữ bản dịch. |
| `ko` | 🟡 MEDIUM | `blocks[12]` | dây trầu 12 lá (12 tháng) | 12잎(12개월)의 후추 덩굴 | `mistranslation` | Dịch 'dây trầu' (lá trầu không) thành '후추 덩굴' (dây hồ tiêu). | Dịch là '구장나무 잎(베텔 잎) 줄기'. |
| `ko` | 🟡 MEDIUM | `headings` | headings[0]: Lễ hội Ok Om Bok... (4 phần tử) | headings[0]: Lễ hội...; headings[1]: 남부 크메르족의... (5 phần tử) | `array_mismatch` | Sót h1 tiếng Việt chưa dịch ở headings[0] và lặp tiêu đề tiếng Hàn ở headings[1] (blocks[2] và blocks[4] tương tự). | Xóa phần tử h1 tiếng Việt dư ở headings[0] và blocks[2], chỉ giữ bản dịch. |
| `zh` | 🟡 MEDIUM | `blocks[12]` | dây trầu 12 lá (12 tháng) và dây cau 7 trái (7 ngày) | 12片槟榔叶串（代表12个月）和7颗槟榔果串（代表7天） | `mistranslation` | Dịch 'dây trầu' thành '槟榔叶' (lá cau) thay vì '蒌叶' (lá trầu), trùng với 'cau'. | Sửa '槟榔叶串' thành '蒌叶串'. |
| `zh` | 🟡 MEDIUM | `blocks[13]` | cùng thả đèn gió và đèn hoa đăng trên sông | 一同放风筝灯和河灯 | `mistranslation` | Dịch 'đèn gió' (đèn trời) thành '风筝灯' (đèn diều). | Sửa '风筝灯' thành '天灯' hoặc '孔明灯'. |
| `zh` | 🟡 MEDIUM | `headings` | headings[0]: Lễ hội Ok Om Bok... (4 phần tử) | headings[0]: Lễ hội...; headings[1]: 南部高棉人的... (5 phần tử) | `array_mismatch` | Sót h1 tiếng Việt chưa dịch ở headings[0] và lặp tiêu đề tiếng Trung ở headings[1] (blocks[2] và blocks[4] tương tự). | Xóa phần tử h1 tiếng Việt dư ở headings[0] và blocks[2], chỉ giữ bản dịch. |
