# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/non-la-lang-chuong-net-duyen-tu-nghe-thu-cong-truyen-thong`

- **Route:** `/van-hoa/non-la-lang-chuong-net-duyen-tu-nghe-thu-cong-truyen-thong`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/non-la-lang-chuong-net-duyen-tu-nghe-thu-cong-truyen-thong
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__non-la-lang-chuong-net-duyen-tu-nghe-thu-cong-truyen-thong.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/non-la-lang-chuong-net-duyen-tu-nghe-thu-cong-truyen-thong | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/non-la-lang-chuong-net-duyen-tu-nghe-thu-cong-truyen-thong | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/non-la-lang-chuong-net-duyen-tu-nghe-thu-cong-truyen-thong | 🟠 HIGH | 3 | 2 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/non-la-lang-chuong-net-duyen-tu-nghe-thu-cong-truyen-thong | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/non-la-lang-chuong-net-duyen-tu-nghe-thu-cong-truyen-thong | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/non-la-lang-chuong-net-duyen-tu-nghe-thu-cong-truyen-thong | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/non-la-lang-chuong-net-duyen-tu-nghe-thu-cong-truyen-thong | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ja` | 🟠 HIGH | `blocks[5], blocks[14], blocks[15]` | mo nang / tre, nứa | 籾殻 / 竹や籐 | `mistranslation` | 'mo nang' (bẹ măng/bẹ tre) bị dịch sai thành '籾殻' (trấu); 'nứa' bị dịch sai thành '籐' (song/mây). | 竹の皮（mo nang） / 竹や細い竹（nứa） |
| `ko` | 🟠 HIGH | `blocks[10]` | bên đình làng | 딘 마을 옆에 | `mistranslation` | 'đình làng' (ngôi đình của làng) bị dịch sai thành '딘 마을' (làng Dinh). | 마을 정자(딘) 옆에 |
| `ko` | 🟠 HIGH | `blocks[20], blocks[21], blocks[22], blocks[23]` | nón lá / nón ba tầm, nón quai thao / Nón làng Chuông | 라이엔 꼬앗 / 바 떰 사당, 꽈이 타오 사당 / 쭈옹 마을 사당 | `mistranslation` | Từ 'nón' (chiếc nón) bị dịch sai hoàn toàn thành '사당' (đền thờ/miếu) xuyên suốt 4 đoạn cuối bài. | 농라(원뿔형 잎모자) / 바 떰 모자, 꽈이 타오 모자 / 쭈옹 마을 농라 |
| `en` | 🟡 MEDIUM | `blocks[20]` | nón ba tầm | the three-tiered hat | `mistranslation` | 'nón ba tầm' là loại nón phẳng vành rộng truyền thống, không phải 'three-tiered' (ba tầng). | the ba tam flat palm hat |
| `en` | 🟡 MEDIUM | `blocks[5], blocks[14], blocks[15]` | mo nang / tre hoặc nứa | mo nang / bamboo or nua | `untranslated_term` | Các từ 'mo nang' (bẹ măng) và 'nứa' (nua) để nguyên tiếng Việt giữa câu tiếng Anh. | bamboo sheaths (mo nang) / bamboo or thin bamboo (nứa) |
| `ko` | 🟡 MEDIUM | `blocks[14], blocks[15]` | nứa / mo nang / nức cạp, lồng nhôi | 니아 / 모낭 / 눅 깝, 롱 노이 | `untranslated_term` | Phiên âm nguyên các từ tiếng Việt mà không giải nghĩa cho người đọc tiếng Hàn. | 얇은 대나무(니아) / 죽순 껍질(모낭) / 테두리 마감(눅 깝), 안감 넣기(롱 노이) |
| `zh` | 🟡 MEDIUM | `blocks[20]` | nón ba tầm | 三桅笠 | `mistranslation` | Ở blocks[8], [17] dịch là '三寻笠', nhưng ở blocks[20] lại dịch sai thành '三桅笠' (nón ba cột buồm). | 三寻笠 |
