# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/lon-cap-nach-lai-chau-huong-vi-am-thuc-vung-cao`

- **Route:** `/van-hoa/lon-cap-nach-lai-chau-huong-vi-am-thuc-vung-cao`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/lon-cap-nach-lai-chau-huong-vi-am-thuc-vung-cao
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__lon-cap-nach-lai-chau-huong-vi-am-thuc-vung-cao.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/lon-cap-nach-lai-chau-huong-vi-am-thuc-vung-cao | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/lon-cap-nach-lai-chau-huong-vi-am-thuc-vung-cao | 🟡 MEDIUM | 2 | 0 | 1 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/lon-cap-nach-lai-chau-huong-vi-am-thuc-vung-cao | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/lon-cap-nach-lai-chau-huong-vi-am-thuc-vung-cao | 🟡 MEDIUM | 2 | 0 | 1 | 1 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/lon-cap-nach-lai-chau-huong-vi-am-thuc-vung-cao | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/lon-cap-nach-lai-chau-huong-vi-am-thuc-vung-cao | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/lon-cap-nach-lai-chau-huong-vi-am-thuc-vung-cao | 🟡 MEDIUM | 2 | 0 | 1 | 1 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `de` | 🟡 MEDIUM | `headings` | headings[0]: Lợn Cắp Nách Lai Châu... (4 phần tử) | headings[0]: Lợn Cắp Nách...; headings[1]: Lợn Cắp Nách Lai Châu – Der Geschmack... (5 phần tử) | `array_mismatch` | Sót h1 tiếng Việt chưa dịch ở headings[0] và lặp tiêu đề tiếng Đức ở headings[1] (blocks[2] và blocks[4] tương tự). | Xóa phần tử h1 tiếng Việt dư ở headings[0] và blocks[2], chỉ giữ bản dịch. |
| `en` | 🟡 MEDIUM | `blocks[14]` | lợn được thui đủ hai lửa | the pig is singed over fire on both sides | `mistranslation` | Dịch sai 'thui đủ hai lửa' (thui hai lượt lửa) thành 'on both sides' (hai bên). | Dịch là 'singed twice over the fire'. |
| `en` | 🟡 MEDIUM | `headings` | headings[0]: Lợn Cắp Nách Lai Châu... (4 phần tử) | headings[0]: Lợn Cắp Nách...; headings[1]: Lai Châu Arm-Pit Pig... (5 phần tử) | `array_mismatch` | Sót h1 tiếng Việt chưa dịch ở headings[0] và lặp tiêu đề tiếng Anh ở headings[1] (blocks[2] và blocks[4] tương tự). | Xóa phần tử h1 tiếng Việt dư ở headings[0] và blocks[2], chỉ giữ bản dịch. |
| `es` | 🟡 MEDIUM | `headings` | headings[0]: Lợn Cắp Nách Lai Châu... (4 phần tử) | headings[0]: Lợn Cắp Nách...; headings[1]: Lợn Cắp Nách Lai Châu – Sabor de la... (5 phần tử) | `array_mismatch` | Sót h1 tiếng Việt chưa dịch ở headings[0] và lặp tiêu đề tiếng Tây Ban Nha ở headings[1] (blocks[2] và blocks[4] tương tự). | Xóa phần tử h1 tiếng Việt dư ở headings[0] và blocks[2], chỉ giữ bản dịch. |
| `fr` | 🟡 MEDIUM | `headings` | headings[0]: Lợn Cắp Nách Lai Châu... (4 phần tử) | headings[0]: Lợn Cắp Nách...; headings[1]: Le porc « cắp nách » de Lai Châu... (5 phần tử) | `array_mismatch` | Sót h1 tiếng Việt chưa dịch ở headings[0] và lặp tiêu đề tiếng Pháp ở headings[1] (blocks[2] và blocks[4] tương tự). | Xóa phần tử h1 tiếng Việt dư ở headings[0] và blocks[2], chỉ giữ bản dịch. |
| `ja` | 🟡 MEDIUM | `headings` | headings[0]: Lợn Cắp Nách Lai Châu... (4 phần tử) | headings[0]: Lợn Cắp Nách...; headings[1]: ライチャウのルン・カップ・ナック... (5 phần tử) | `array_mismatch` | Sót h1 tiếng Việt chưa dịch ở headings[0] và lặp tiêu đề tiếng Nhật ở headings[1] (blocks[2] và blocks[4] tương tự). | Xóa phần tử h1 tiếng Việt dư ở headings[0] và blocks[2], chỉ giữ bản dịch. |
| `ko` | 🟡 MEDIUM | `blocks[22]` | đưa lợn cắp nách đến gần hơn với người tiêu dùng | 돼지 새끼를 소비자에게 더 가까이 데려오는 데 기여했다면 | `mistranslation` | Phần cuối (blocks[22-28]) dịch 'lợn cắp nách' thành '돼지 새끼' (lợn con/heo sữa) thay vì '캅낙돼지' như phần đầu. | Thống nhất dùng '캅낙돼지' (hoặc '럼 깝낙 돼지') như phần đầu bài. |
| `ko` | 🟡 MEDIUM | `headings` | headings[0]: Lợn Cắp Nách Lai Châu... (4 phần tử) | headings[0]: Lợn Cắp Nách...; headings[1]: 라이쩌우의 캅낙돼지... (5 phần tử) | `array_mismatch` | Sót h1 tiếng Việt chưa dịch ở headings[0] và lặp tiêu đề tiếng Hàn ở headings[1] (blocks[2] và blocks[4] tương tự). | Xóa phần tử h1 tiếng Việt dư ở headings[0] và blocks[2], chỉ giữ bản dịch. |
| `zh` | 🟡 MEDIUM | `headings` | headings[0]: Lợn Cắp Nách Lai Châu... (4 phần tử) | headings[0]: Lợn Cắp Nách...; headings[1]: 莱州腋下猪... (5 phần tử) | `array_mismatch` | Sót h1 tiếng Việt chưa dịch ở headings[0] và lặp tiêu đề tiếng Trung ở headings[1] (blocks[2] và blocks[4] tương tự). | Xóa phần tử h1 tiếng Việt dư ở headings[0] và blocks[2], chỉ giữ bản dịch. |
| `es` | 🔵 LOW | `blocks[7]` | mang theo những chú lợn nhỏ bằng cách gùi, xách tay hoặc cắp bên nách | llevando consigo pequeños cerdos en gùi, en la mano o bajo el brazo | `untranslated_term` | Sót từ tiếng Việt 'gùi' giữa câu tiếng Tây Ban Nha (lặp lại ở blocks[9]). | Dịch 'gùi' thành 'cesta de espalda' hoặc 'canasto'. |
| `ja` | 🔵 LOW | `blocks[22]` | đưa lợn cắp nách đến gần hơn với người tiêu dùng | ルォン・キャップ・ナックを消費者にとってより身近なものにした | `inconsistency` | Phiên âm không nhất quán: blocks[0-20] dùng 'ルン・カップ・ナック', còn blocks[22-28] đổi thành 'ルォン・キャップ・ナック'. | Thống nhất một cách phiên âm xuyên suốt bài. |
| `zh` | 🔵 LOW | `blocks[8]` | Lợn cắp nách, còn được gọi là lợn lửng | 腋下猪，又称“lợn lửng” | `untranslated_term` | Để sót từ tiếng Việt 'lợn lửng' không giải thích trong câu tiếng Trung. | Dịch hoặc chú thích thêm (vd: '又称“矮脚猪”（lợn lửng）'). |
