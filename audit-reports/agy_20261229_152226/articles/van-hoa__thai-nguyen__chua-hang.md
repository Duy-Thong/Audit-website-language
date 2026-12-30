# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/thai-nguyen/chua-hang`

- **Route:** `/van-hoa/thai-nguyen/chua-hang`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/thai-nguyen/chua-hang
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__thai-nguyen__chua-hang.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/thai-nguyen/chua-hang | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/thai-nguyen/chua-hang | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/thai-nguyen/chua-hang | 🟠 HIGH | 3 | 2 | 0 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/thai-nguyen/chua-hang | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/thai-nguyen/chua-hang | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/thai-nguyen/chua-hang | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/thai-nguyen/chua-hang | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `blocks[13]` | Do tác động của thời gian, chiến tranh và nhu cầu sinh hoạt tôn giáo ngày càng tăng, Chùa Hang đã trải qua nhiều giai đo | 시간의 영향, 전쟁, 그리고 증가하는 종교 생활 수요로 인해 추아항은 여러 차례 보수를 거쳤습니다. 2011년 6월 27일, 타이응우옌성 인민위원회는 축제 및 유적 건설·중수를 위한 상세 계획을 승인하였으며, 총 면 | `en_phrase_in_ko` | Lẫn cụm tiếng Anh trong thân bài tiếng Hàn: tam quan | Chuẩn hóa/dịch lại sang đúng ngôn ngữ đích, không sót chữ Hán/tiếng Anh/chữ Việt có dấu. |
| `ko` | 🟠 HIGH | `blocks[9,18]` | một bài thơ Nôm của Đặng Nghiệm | 쩨(Đặng Nghiệm)의 노미(Nôm) 시 한 수를 | `proper_name_error` | Tên tác giả 'Đặng Nghiệm' bị phiên âm sai hoàn toàn thành '쩨' (ở cả blocks[9] và blocks[18]); 'Nôm' bị viết sai thành '노미'. | 당 응이엠(Đặng Nghiệm)의 놈(Nôm) 시 |
| `zh` | 🟠 HIGH | `title, description, h1, headings[0], blocks[2..18]` | Chùa Hang | hang寺 | `mixed_script_untranslated` | Tên 'Chùa Hang' bị dịch nửa vời thành 'hang寺' (để chữ Latin thường 'hang' ghép với '寺') xuyên suốt cả bài. | 洞寺 |
| `ja` | 🟡 MEDIUM | `blocks[7]` | một vùng đất đẹp ở Đồng Hỷ | ドンホイの美しい土地 | `proper_name_error` | Địa danh 'Đồng Hỷ' bị phiên âm sai thành 'ドンホイ' (giống Đồng Hới). | ドンヒー（Đồng Hỷ）の美しい土地 |
| `ko` | 🔵 LOW | `blocks[7]` | trong đời sống chính trị và văn hóa Đại Việt | 대비에트(Dại Việt)의 정치·문화 생활에서 | `typo` | Lỗi chính tả tên quốc hiệu trong ngoặc đơn: 'Dại Việt' thay vì 'Đại Việt'. | 대비에트(Đại Việt) |
