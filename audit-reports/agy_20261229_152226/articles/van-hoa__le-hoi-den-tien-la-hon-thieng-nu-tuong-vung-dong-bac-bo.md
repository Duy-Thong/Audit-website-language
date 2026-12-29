# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/le-hoi-den-tien-la-hon-thieng-nu-tuong-vung-dong-bac-bo`

- **Route:** `/van-hoa/le-hoi-den-tien-la-hon-thieng-nu-tuong-vung-dong-bac-bo`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/le-hoi-den-tien-la-hon-thieng-nu-tuong-vung-dong-bac-bo
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__le-hoi-den-tien-la-hon-thieng-nu-tuong-vung-dong-bac-bo.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/le-hoi-den-tien-la-hon-thieng-nu-tuong-vung-dong-bac-bo | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/le-hoi-den-tien-la-hon-thieng-nu-tuong-vung-dong-bac-bo | 🟡 MEDIUM | 2 | 0 | 1 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/le-hoi-den-tien-la-hon-thieng-nu-tuong-vung-dong-bac-bo | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/le-hoi-den-tien-la-hon-thieng-nu-tuong-vung-dong-bac-bo | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/le-hoi-den-tien-la-hon-thieng-nu-tuong-vung-dong-bac-bo | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/le-hoi-den-tien-la-hon-thieng-nu-tuong-vung-dong-bac-bo | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/le-hoi-den-tien-la-hon-thieng-nu-tuong-vung-dong-bac-bo | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `blocks[15]` | hát chèo, thi têm trầu cánh phượng, giã bánh dày, kéo co | 쩨오 노래, 봉황 날개 잎차 담기 시합, 찹쌀떡 만들기, 줄다리기 | `mistranslation` | Dịch sai thuật ngữ văn hóa: 'têm trầu cánh phượng' (têm trầu cau hình cánh phượng) bị dịch thành '잎차 담기' (đóng gói trà lá). | 쩨오 노래, 봉황 날개 모양 빈랑 쌈 싸기 시합, 찹쌀떡 만들기, 줄다리기 |
| `zh` | 🟠 HIGH | `blocks[10]` | nuôi dưỡng lòng yêu nước và gắn kết tình làng nghĩa xóm của cư dân vùng châu thổ Bắc Bộ. | 滋养着爱国情怀，凝聚着北部湾三角洲地区居民的乡邻情谊。 | `mistranslation` | Dịch sai địa danh: 'châu thổ Bắc Bộ' (Đồng bằng Bắc Bộ) bị dịch thành '北部湾三角洲' (Vịnh Bắc Bộ). | 滋养着爱国情怀，凝聚着北部三角洲地区居民的乡邻情谊。 |
| `ja` | 🟡 MEDIUM | `blocks[22]` | Lễ hội đền Tiên La là kết tinh sâu sắc giữa truyền thống yêu nước bất khuất | Đền Tiên Laの祭りは、不屈の愛国伝統と古くからの民間信仰の美しさが深く結晶したものである。 | `untranslated_fragment` | Sót tên tiếng Việt 'Đền Tiên La' giữa câu tiếng Nhật, không nhất quán với 'ティエンラ祠' ở các đoạn trên. | ティエンラ祠の祭りは、不屈の愛国伝統と古くからの民間信仰の美しさが深く結晶したものである。 |
| `ko` | 🟡 MEDIUM | `blocks[22]` | Lễ hội đền Tiên La là kết tinh sâu sắc giữa truyền thống yêu nước bất khuất | Lễ hội đền Tiên La는 불굴의 애국 전통과 오랜 민간 신앙의 아름다움이 깊이 응집된 결정체입니다. | `untranslated_fragment` | Sót cụm tiếng Việt 'Lễ hội đền Tiên La' ở đầu câu tiếng Hàn, không nhất quán với '띠엔 라 사당 축제' ở các đoạn trên. | 띠엔 라 사당 축제는 불굴의 애국 전통과 오랜 민간 신앙의 아름다움이 깊이 응집된 결정체입니다. |
| `ja` | 🔵 LOW | `blocks[7]` | gắn liền với ký ức giữ nước hào hùng của dân tộc từ những năm đầu Công nguyên. | 威厳ある建築を持ち、紀元初頭からの民族の英雄的な建国の記憶と結びついています。 | `mistranslation` | 'giữ nước' (bảo vệ đất nước / 守国) bị dịch nhầm thành '建国' (dựng nước). | 威厳ある建築を持ち、紀元初頭からの民族の英雄的な守国の記憶と結びついています。 |
