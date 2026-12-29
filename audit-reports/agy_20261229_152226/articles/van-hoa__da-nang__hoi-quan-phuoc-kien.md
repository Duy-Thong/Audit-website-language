# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/da-nang/hoi-quan-phuoc-kien`

- **Route:** `/van-hoa/da-nang/hoi-quan-phuoc-kien`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/da-nang/hoi-quan-phuoc-kien
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__da-nang__hoi-quan-phuoc-kien.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/da-nang/hoi-quan-phuoc-kien | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/da-nang/hoi-quan-phuoc-kien | 🟡 MEDIUM | 4 | 0 | 3 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/da-nang/hoi-quan-phuoc-kien | 🟡 MEDIUM | 6 | 0 | 5 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/da-nang/hoi-quan-phuoc-kien | 🟡 MEDIUM | 3 | 0 | 3 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/da-nang/hoi-quan-phuoc-kien | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/da-nang/hoi-quan-phuoc-kien | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/da-nang/hoi-quan-phuoc-kien | 🟡 MEDIUM | 1 | 0 | 1 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `en` | 🟡 MEDIUM | `blocks[17]` | Chùa Pháp Bảo | Pháp Bảo Pagoda | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Pháp Bảo' \| Thực tế='Pháp Bảo Pagoda' \| Chuẩn H1='Phap Bao Pagoda' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `es` | 🟡 MEDIUM | `description` | Khởi dựng năm 1697 theo bố cục chữ Tam... | La Casa de Asamblea de Fujian es un monumento arquitectónico y artístico representativo... | `omission` | Bản dịch tiếng Tây Ban Nha bỏ sót năm khởi dựng 1697 có trong bản tiếng Việt. | Bổ sung năm khởi dựng 1697 (Fundada en 1697...) vào description. |
| `ja` | 🟡 MEDIUM | `blocks[15]` | Hội quán Hải Nam | Hội quán Hải Nam | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Hội, Hải) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[17]` | Chùa Pháp Bảo | Pháp Bảo寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Bảo寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[17]` | Chùa Pháp Bảo | Pháp Bảo寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Pháp Bảo' \| Thực tế='Pháp Bảo寺' \| Chuẩn H1='ファップバオ寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[10]` | Hội quán Phước Kiến có mặt bằng kéo dài khoảng 100m, với tổng diện tích kiến trúc khoảng 2.000 m². Các hạng mục được tổ | 푹키엔 회관은 약 100m 길이로 뻗어 있으며, 총 건축 면적은 약 2,000m²입니다. 전면에서 후면으로 이어지는 축을 따라 전문, 마당, 삼관문, 전전, 천정(하늘 우물) 마당, 정전, 후전이 배치되어 있으며, | `hanzi_in_ko` | Lẫn chữ Hán (印) trong văn bản tiếng Hàn. | Chuyển chữ Hán (印) sang Hangul tương ứng. |
| `ko` | 🟡 MEDIUM | `blocks[15]` | Hội quán Hải Nam | Hội quán Hải Nam | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Hội, Hải) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[17]` | Chùa Pháp Bảo | Pháp Bảo 사찰 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Bảo) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[17]` | Chùa Pháp Bảo | Pháp Bảo 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Pháp Bảo' \| Thực tế='Pháp Bảo 사찰' \| Chuẩn H1='파프바오 사원' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[7]` | Lịch sử Hội quán Phước Kiến bắt đầu với Kim Sơn Tự, một ngôi miếu nhỏ được dựng vào khoảng năm 1697. Đến năm 1757, cộng | 푹키엔 회관의 역사는 1697년경에 세워진 작은 사당인 김산사(金山寺)에서 시작됩니다. 1757년에 이르러 푹키엔 공동체는 견고한 자재로 건축물을 보수하고 재건하여 이곳을 신을 모시고 선조를 기리며 동향인들이 모이는 | `hanzi_in_ko` | Lẫn chữ Hán (寺山金) trong văn bản tiếng Hàn. | Chuyển chữ Hán (寺山金) sang Hangul tương ứng. |
| `zh` | 🟡 MEDIUM | `blocks[15]` | Hội quán Hải Nam | Hội quán Hải Nam | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Hội, Hải) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[17]` | Chùa Pháp Bảo | Pháp Bảo寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Bảo寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[17]` | Chùa Pháp Bảo | Pháp Bảo寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Pháp Bảo' \| Thực tế='Pháp Bảo寺' \| Chuẩn H1='法宝寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🔵 LOW | `title` | Hội quán Phước Kiến - Đà Nẵng \| Deep Culture | 福建会館 - ダナン \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `ko` | 🔵 LOW | `title` | Hội quán Phước Kiến - Đà Nẵng \| Deep Culture | 푹키엔 회관 - 다낭 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
