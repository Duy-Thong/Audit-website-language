# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/dien-bien/doi-a1`

- **Route:** `/van-hoa/dien-bien/doi-a1`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/dien-bien/doi-a1
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__dien-bien__doi-a1.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/dien-bien/doi-a1 | 🟠 HIGH | 3 | 1 | 1 | 1 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/dien-bien/doi-a1 | 🟠 HIGH | 6 | 3 | 2 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/dien-bien/doi-a1 | 🟠 HIGH | 5 | 2 | 2 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/dien-bien/doi-a1 | 🟠 HIGH | 4 | 2 | 2 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/dien-bien/doi-a1 | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/dien-bien/doi-a1 | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/dien-bien/doi-a1 | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `en` | 🟠 HIGH | `headings[8], blocks[14]` | Đền thờ Liệt sĩ tại Chiến trường Điện Biên Phủ | thờ Liệt sĩ tại Chiến trường Điện Biên Phủ Temple | `untranslated_fragment` | Chỉ dịch chữ 'Đền' thành 'Temple' ở cuối, để sót nguyên cụm tiếng Việt 'thờ Liệt sĩ tại Chiến trường Điện Biên Phủ'. | Martyrs' Temple at Dien Bien Phu Battlefield |
| `ja` | 🟠 HIGH | `blocks/headings` | blocks/headings | blocks 22/22, headings 15/14 | `unreported_len_mismatch` | Lệch số lượng phần tử mảng: blocks 22/22, headings 15/14 | Kiểm tra và đồng bộ số phần tử mảng blocks/headings với bản tiếng Việt. |
| `ja` | 🟠 HIGH | `description, blocks[11]` | phường Mường Thanh / gần trung tâm Mường Thanh | ムオンヌアン坊 / ムオンヌアン中心部近く | `wrong_place_name` | Phiên âm sai địa danh 'Mường Thanh' thành 'ムオンヌアン' (Muong Nuan). | ムオンタイン (Mường Thanh) |
| `ja` | 🟠 HIGH | `headings[9], blocks[15]` | Đền thờ Liệt sĩ tại Chiến trường Điện Biên Phủ | thờ Liệt sĩ tại Chiến trường Điện Biên Phủ祠 | `untranslated_fragment` | Chỉ dịch chữ 'Đền' thành '祠', để sót nguyên cụm tiếng Việt 'thờ Liệt sĩ tại Chiến trường Điện Biên Phủ'. | ディエンビエンフー戦場烈士寺院 |
| `ko` | 🟠 HIGH | `blocks/headings` | blocks/headings | blocks 22/22, headings 15/14 | `unreported_len_mismatch` | Lệch số lượng phần tử mảng: blocks 22/22, headings 15/14 | Kiểm tra và đồng bộ số phần tử mảng blocks/headings với bản tiếng Việt. |
| `ko` | 🟠 HIGH | `headings[9], blocks[15]` | Đền thờ Liệt sĩ tại Chiến trường Điện Biên Phủ | thờ Liệt sĩ tại Chiến trường Điện Biên Phủ 사당 | `untranslated_fragment` | Chỉ dịch chữ 'Đền' thành '사당', để sót nguyên cụm tiếng Việt 'thờ Liệt sĩ tại Chiến trường Điện Biên Phủ'. | 디엔비엔푸 전장 열사 사당 |
| `zh` | 🟠 HIGH | `blocks/headings` | blocks/headings | blocks 22/22, headings 15/14 | `unreported_len_mismatch` | Lệch số lượng phần tử mảng: blocks 22/22, headings 15/14 | Kiểm tra và đồng bộ số phần tử mảng blocks/headings với bản tiếng Việt. |
| `zh` | 🟠 HIGH | `headings[9], blocks[15]` | Đền thờ Liệt sĩ tại Chiến trường Điện Biên Phủ | thờ Liệt sĩ tại Chiến trường Điện Biên Phủ庙 | `untranslated_fragment` | Chỉ dịch chữ 'Đền' thành '庙', để sót nguyên cụm tiếng Việt 'thờ Liệt sĩ tại Chiến trường Điện Biên Phủ'. | 奠边府战场烈士祠 |
| `en` | 🟡 MEDIUM | `headings[7], blocks[13]` | Bảo tàng Chiến thắng | Chiến thắng Museum | `untranslated_fragment` | Sót từ tiếng Việt 'Chiến thắng' ghép với 'Museum' trong mục Địa điểm gần đây. | Victory Museum |
| `ja` | 🟡 MEDIUM | `blocks[14]` | Nghĩa trang Liệt sĩ | Nghĩa trang Liệt sĩ | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Nghĩa) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `headings[8], blocks[14]` | Bảo tàng Chiến thắng | Chiến thắng博物館 | `untranslated_fragment` | Sót từ tiếng Việt 'Chiến thắng' ghép với '博物館' trong mục Địa điểm gần đây. | 戦勝博物館 |
| `ko` | 🟡 MEDIUM | `blocks[14]` | Nghĩa trang Liệt sĩ | Nghĩa trang Liệt sĩ | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Nghĩa) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `headings[8], blocks[14]` | Bảo tàng Chiến thắng | Chiến thắng 박물관 | `untranslated_fragment` | Sót từ tiếng Việt 'Chiến thắng' ghép với '박물관' trong mục Địa điểm gần đây. | 전승 박물관 |
| `zh` | 🟡 MEDIUM | `blocks[14]` | Nghĩa trang Liệt sĩ | Nghĩa trang Liệt sĩ | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Nghĩa) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `headings[8], blocks[14]` | Bảo tàng Chiến thắng | Chiến thắng博物馆 | `untranslated_fragment` | Sót từ tiếng Việt 'Chiến thắng' ghép với '博物馆' trong mục Địa điểm gần đây. | 胜利博物馆 |
| `en` | 🔵 LOW | `headings` | (thiếu headings[4]: Khối bộc phá 960 kg và rạng sáng 7/5/1954) | headings[4]: The 960 kg Explosive Charge and the Early Morning of May 7, 1954 | `array_mismatch` | Mảng headings bản vi có 14 phần tử do sót tiêu đề 'Khối bộc phá 960 kg và rạng sáng 7/5/1954' (có ở blocks[9]); cả 7 bản dịch đều có 15 phần tử. | Bổ sung 'Khối bộc phá 960 kg và rạng sáng 7/5/1954' vào vi.headings[4] cho khớp. |
| `ja` | 🔵 LOW | `title` | Đồi A1 - Điện Biên \| Deep Culture | A1の丘 - ディエンビエン省 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `ko` | 🔵 LOW | `title` | Đồi A1 - Điện Biên \| Deep Culture | A1 언덕 - 디엔비엔 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
