# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/nha-nhac-cung-dinh-hue-am-nhac-trong-nghi-le-trieu-nguyen`

- **Route:** `/van-hoa/nha-nhac-cung-dinh-hue-am-nhac-trong-nghi-le-trieu-nguyen`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/nha-nhac-cung-dinh-hue-am-nhac-trong-nghi-le-trieu-nguyen
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__nha-nhac-cung-dinh-hue-am-nhac-trong-nghi-le-trieu-nguyen.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/nha-nhac-cung-dinh-hue-am-nhac-trong-nghi-le-trieu-nguyen | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/nha-nhac-cung-dinh-hue-am-nhac-trong-nghi-le-trieu-nguyen | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/nha-nhac-cung-dinh-hue-am-nhac-trong-nghi-le-trieu-nguyen | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/nha-nhac-cung-dinh-hue-am-nhac-trong-nghi-le-trieu-nguyen | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/nha-nhac-cung-dinh-hue-am-nhac-trong-nghi-le-trieu-nguyen | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/nha-nhac-cung-dinh-hue-am-nhac-trong-nghi-le-trieu-nguyen | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/nha-nhac-cung-dinh-hue-am-nhac-trong-nghi-le-trieu-nguyen | 🟠 HIGH | 2 | 1 | 1 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `de` | 🟠 HIGH | `blocks` | Nhã nhạc cung đình Huế là loại hình âm nhạc từng được sử dụng trong các nghi lễ... năm 2008. | (Missing blocks[4]; blocks[4] jumps directly to 'Nhã nhạc im Leben des königlichen Hofes') | `omission_array_mismatch` | blocks has 22 items instead of 23: the lead paragraph (vi.blocks[4]) is completely omitted. | Restore the translated lead paragraph at blocks[4]. |
| `en` | 🟠 HIGH | `blocks` | Nhã nhạc cung đình Huế là loại hình âm nhạc từng được sử dụng trong các nghi lễ... năm 2008. | (Missing blocks[4]; blocks[4] jumps directly to 'Nhã nhạc in the life of the royal court') | `omission_array_mismatch` | blocks has 22 items instead of 23: the lead paragraph (vi.blocks[4]) is completely omitted. | Restore the translated lead paragraph at blocks[4]. |
| `es` | 🟠 HIGH | `blocks` | Nhã nhạc cung đình Huế là loại hình âm nhạc từng được sử dụng trong các nghi lễ... năm 2008. | (Missing blocks[4]; blocks[4] jumps directly to 'Nhã nhạc en la vida de la corte imperial') | `omission_array_mismatch` | blocks has 22 items instead of 23: the lead paragraph (vi.blocks[4]) is completely omitted. | Restore the translated lead paragraph at blocks[4]. |
| `fr` | 🟠 HIGH | `blocks` | Nhã nhạc cung đình Huế là loại hình âm nhạc từng được sử dụng trong các nghi lễ... năm 2008. | (Missing blocks[4]; blocks[4] jumps directly to 'Le nhã nhạc dans la vie de la cité impériale') | `omission_array_mismatch` | blocks has 22 items instead of 23: the lead paragraph (vi.blocks[4]) is completely omitted. | Restore the translated lead paragraph at blocks[4]. |
| `ja` | 🟠 HIGH | `blocks` | Nhã nhạc cung đình Huế là loại hình âm nhạc từng được sử dụng trong các nghi lễ... năm 2008. | (Missing blocks[4]; blocks[4] jumps directly to '王宮の生活における雅楽') | `omission_array_mismatch` | blocks has 22 items instead of 23: the lead paragraph (vi.blocks[4]) is completely omitted. | Restore the translated lead paragraph at blocks[4]. |
| `ko` | 🟠 HIGH | `blocks` | Nhã nhạc cung đình Huế là loại hình âm nhạc từng được sử dụng trong các nghi lễ... năm 2008. | (Missing blocks[4]; blocks[4] jumps directly to '궁궐 생활 속의 아악') | `omission_array_mismatch` | blocks has 22 items instead of 23: the lead paragraph (vi.blocks[4]) is completely omitted. | Restore the translated lead paragraph at blocks[4]. |
| `zh` | 🟠 HIGH | `blocks` | Nhã nhạc cung đình Huế là loại hình âm nhạc từng được sử dụng trong các nghi lễ... năm 2008. | (Missing blocks[4]; blocks[4] jumps directly to '宫廷生活中的雅乐') | `omission_array_mismatch` | blocks has 22 items instead of 23: the lead paragraph (vi.blocks[4]) is completely omitted. | Restore the translated lead paragraph at blocks[4]. |
| `de` | 🟡 MEDIUM | `blocks[18]` | Buổi biểu diễn Nhã nhạc phục vụ công chúng tại Nhà hát Duyệt Thị Đường | Eine Nhã-nhạc-Aufführung für die Öffentlichkeit. (Quelle: Internet) | `omission_and_addition` | Omitted the location 'tại Nhà hát Duyệt Thị Đường' and added '(Quelle: Internet)' not present in vi. | Add 'im Duyệt-Thị-Đường-Theater' and remove '(Quelle: Internet)'. |
| `es` | 🟡 MEDIUM | `blocks[18]` | Buổi biểu diễn Nhã nhạc phục vụ công chúng tại Nhà hát Duyệt Thị Đường | Espectáculo de nhã nhạc para el público. (Fuente: Internet) | `omission_and_addition` | Omitted the location 'tại Nhà hát Duyệt Thị Đường' and added '(Fuente: Internet)' not present in vi. | Add 'en el Nhà hát Duyệt Thị Đường' and remove '(Fuente: Internet)'. |
| `fr` | 🟡 MEDIUM | `blocks[18]` | Buổi biểu diễn Nhã nhạc phục vụ công chúng tại Nhà hát Duyệt Thị Đường | Une représentation de nhã nhạc destinée au public. (Source : Internet) | `omission_and_addition` | Omitted the location 'tại Nhà hát Duyệt Thị Đường' and added '(Source : Internet)' not present in vi. | Add 'au Nhà hát Duyệt Thị Đường' and remove '(Source : Internet)'. |
| `ko` | 🟡 MEDIUM | `blocks[18]` | Buổi biểu diễn Nhã nhạc phục vụ công chúng tại Nhà hát Duyệt Thị Đường | 대중을 위한 아악 공연. (출처: 인터넷) | `omission_and_addition` | Omitted the location 'tại Nhà hát Duyệt Thị Đường' (at Duyệt Thị Đường Theatre) and added '(출처: 인터넷)' not present in vi. | Translate as '주옛티당 극장에서 열린 대중을 위한 아악 공연' and remove '(출처: 인터넷)'. |
| `zh` | 🟡 MEDIUM | `blocks[18]` | Buổi biểu diễn Nhã nhạc phục vụ công chúng tại Nhà hát Duyệt Thị Đường | 面向公众的雅乐演出。（来源：互联网） | `omission_and_addition` | Omitted the location 'tại Nhà hát Duyệt Thị Đường' and added '（来源：互联网）' not present in vi. | Translate as '在阅是堂戏院面向公众的雅乐演出' and remove '（来源：互联网）'. |
