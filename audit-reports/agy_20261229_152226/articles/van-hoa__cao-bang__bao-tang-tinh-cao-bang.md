# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/cao-bang/bao-tang-tinh-cao-bang`

- **Route:** `/van-hoa/cao-bang/bao-tang-tinh-cao-bang`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/cao-bang/bao-tang-tinh-cao-bang
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__cao-bang__bao-tang-tinh-cao-bang.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/cao-bang/bao-tang-tinh-cao-bang | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/cao-bang/bao-tang-tinh-cao-bang | 🟡 MEDIUM | 5 | 0 | 4 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/cao-bang/bao-tang-tinh-cao-bang | 🟡 MEDIUM | 8 | 0 | 7 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/cao-bang/bao-tang-tinh-cao-bang | 🟡 MEDIUM | 3 | 0 | 3 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/cao-bang/bao-tang-tinh-cao-bang | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/cao-bang/bao-tang-tinh-cao-bang | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/cao-bang/bao-tang-tinh-cao-bang | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `en` | 🟡 MEDIUM | `blocks[12]` | Đền Kỳ Sầm | Kỳ Sầm Temple | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Đền Kỳ Sầm' \| Thực tế='Kỳ Sầm Temple' \| Chuẩn H1='Ky Sam Temple' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[11]` | Di tích thảm sát Tổng Chúp | Di tích thảm sát Tổng Chúp | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (thảm, Tổng) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[12]` | Đền Kỳ Sầm | Kỳ Sầm祠 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Sầm祠) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[12]` | Đền Kỳ Sầm | Kỳ Sầm祠 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Đền Kỳ Sầm' \| Thực tế='Kỳ Sầm祠' \| Chuẩn H1='キーサム祠' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[13]` | Địa điểm lưu niệm đồng chí Hoàng Đình Giong | Địa điểm lưu niệm đồng chí Hoàng Đình Giong | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Địa, điểm, lưu, niệm, đồng, Đình) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[11]` | Di tích thảm sát Tổng Chúp | Di tích thảm sát Tổng Chúp | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (thảm, Tổng) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[12]` | Đền Kỳ Sầm | Kỳ Sầm 사당 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Sầm) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[12]` | Đền Kỳ Sầm | Kỳ Sầm 사당 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Đền Kỳ Sầm' \| Thực tế='Kỳ Sầm 사당' \| Chuẩn H1='끼섬 사당' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[13]` | Địa điểm lưu niệm đồng chí Hoàng Đình Giong | Địa điểm lưu niệm đồng chí Hoàng Đình Giong | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Địa, điểm, lưu, niệm, đồng, Đình) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[4]` | Bảo tàng tỉnh Cao Bằng nằm tại Khu hành chính tỉnh, phường Thục Phán, tỉnh Cao Bằng. | 까오방성 박물관은 까오방성 툭판坊 성 행정 중심지구에 위치해 있습니다. | `mixed_script` | Trộn chữ Hán '坊' vào văn bản tiếng Hàn. | Thay '툭판坊' bằng '툭판동'. |
| `ko` | 🟡 MEDIUM | `blocks[5]` | Trải qua quá trình xây dựng và phát triển, bảo tàng từng bước hình thành các bộ sưu tập gắn với lịch sử địa phương, truy | 건립과 발전 과정을 거치면서 박물관은 지역 역사, 혁명 투쟁 전통, 따이(Tày), 눙(Nùng), 몽(Mông), 다오(Dao), 로로(Lô Lô), 산찌(Sán Chỉ) 등 여러 민족의 삶과 관련된 소장품을 점차 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Chỉ) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[6]` | Nhằm đáp ứng nhu cầu bảo tồn và phát huy giá trị di sản trong giai đoạn mới, công trình bảo tàng mới được khởi công xây | 새로운 시기의 유산 보존 및 가치 발휘 요구에 부응하기 위해 새 박물관 건립 공사가 2021년 10월에 착공되었습니다. 건축 및 전시 공간은 현대적인 방향으로 투자되어 역사적 유물, 영상 자료, 시각적 소개 형식을 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (반족(Bản, Giốc) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[11]` | Di tích thảm sát Tổng Chúp | Di tích thảm sát Tổng Chúp | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (thảm, Tổng) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[13]` | Địa điểm lưu niệm đồng chí Hoàng Đình Giong | Địa điểm lưu niệm đồng chí Hoàng Đình Giong | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Địa, điểm, lưu, niệm, đồng, Đình) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `headings[5]` | Đền Kỳ Sầm | Kỳ Sầm庙 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt 'Kỳ Sầm' với chữ Hán '庙'. | 奇琛祠 |
| `ja` | 🔵 LOW | `title` | Bảo Tàng Tỉnh Cao Bằng - Cao Bằng \| Deep Culture | カオバン省博物館 - カオバン省 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `ko` | 🔵 LOW | `title` | Bảo Tàng Tỉnh Cao Bằng - Cao Bằng \| Deep Culture | 까오방성 박물관 - 까오방 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
