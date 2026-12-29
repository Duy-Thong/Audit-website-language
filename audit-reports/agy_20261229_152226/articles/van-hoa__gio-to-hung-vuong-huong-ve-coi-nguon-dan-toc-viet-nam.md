# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/gio-to-hung-vuong-huong-ve-coi-nguon-dan-toc-viet-nam`

- **Route:** `/van-hoa/gio-to-hung-vuong-huong-ve-coi-nguon-dan-toc-viet-nam`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/gio-to-hung-vuong-huong-ve-coi-nguon-dan-toc-viet-nam
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__gio-to-hung-vuong-huong-ve-coi-nguon-dan-toc-viet-nam.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/gio-to-hung-vuong-huong-ve-coi-nguon-dan-toc-viet-nam | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/gio-to-hung-vuong-huong-ve-coi-nguon-dan-toc-viet-nam | 🟠 HIGH | 4 | 2 | 2 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/gio-to-hung-vuong-huong-ve-coi-nguon-dan-toc-viet-nam | 🟠 HIGH | 5 | 2 | 3 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/gio-to-hung-vuong-huong-ve-coi-nguon-dan-toc-viet-nam | 🟠 HIGH | 4 | 2 | 2 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/gio-to-hung-vuong-huong-ve-coi-nguon-dan-toc-viet-nam | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/gio-to-hung-vuong-huong-ve-coi-nguon-dan-toc-viet-nam | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/gio-to-hung-vuong-huong-ve-coi-nguon-dan-toc-viet-nam | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do & Gợi ý sửa |
|---|---|---|---|---|---|---|
| `ja` | 🟠 HIGH | `blocks[24]` | ...duy trì trong các làng xã vùng Đất Tổ, tục thờ Vua Hùng dần lan tỏa... | ...Đất Tổ地方の村々で維持されてきた祭祀活動から、Vua Hùngを祀る慣習は... | `untranslated_term` | Sót cụm từ tiếng Việt 'Đất Tổ' và 'Vua Hùng' giữa câu tiếng Nhật, dù ở các đoạn trên đã dịch là 祖地 và フング王. **→ Gợi ý:** Thay 'Đất Tổ' bằng '祖地' và 'Vua Hùng' bằng 'フング王'. |
| `ja` | 🟠 HIGH | `blocks[25]` | Lễ hội Đền Hùng không chỉ là dịp tưởng nhớ các Vua Hùng... | Đền Hùngの祭りは、Vua Hùngを追悼する機会であるだけでなく... | `untranslated_term` | Sót từ tiếng Việt 'Đền Hùng' và 'Vua Hùng' giữa câu tiếng Nhật, không nhất quán với フング祠 và フング王 ở trên. **→ Gợi ý:** Thay 'Đền Hùng' bằng 'フング祠' và 'Vua Hùng' bằng 'フング王'. |
| `ko` | 🟠 HIGH | `blocks[24]` | ...duy trì trong các làng xã vùng Đất Tổ, tục thờ Vua Hùng dần lan tỏa... | Đất Tổ 지역의 마을과 촌락에서 이어져 온 제사 활동에서 비롯된 Hùng 왕 숭배 신앙은... | `untranslated_term` | Sót từ tiếng Việt 'Đất Tổ' và 'Hùng' giữa câu tiếng Hàn (các đoạn trên dùng 훙왕). **→ Gợi ý:** Thay 'Đất Tổ' bằng '조상의 땅' và 'Hùng 왕' bằng '훙왕'. |
| `ko` | 🟠 HIGH | `blocks[25]` | Lễ hội Đền Hùng không chỉ là dịp tưởng nhớ các Vua Hùng... | Đền Hùng 축제는 Hùng 왕들을 추모하는 자리일 뿐만 아니라... | `untranslated_term` | Sót từ tiếng Việt 'Đền Hùng' và 'Hùng' giữa câu tiếng Hàn (các đoạn trên dùng 훙 사당 và 훙왕). **→ Gợi ý:** Thay 'Đền Hùng' bằng '훙 사당' và 'Hùng 왕들' bằng '훙왕들'. |
| `zh` | 🟠 HIGH | `blocks[24]` | Từ hoạt động thờ cúng được duy trì trong các làng xã vùng Đất Tổ... | 从Đất Tổ地区各村社延续的祭祀活动开始... | `untranslated_term` | Sót cụm từ tiếng Việt 'Đất Tổ' giữa câu tiếng Trung, dù ở blocks[7] và blocks[17] đã dịch là 祖地. **→ Gợi ý:** Thay 'Đất Tổ' bằng '祖地'. |
| `zh` | 🟠 HIGH | `headings[3]` | Những nghi lễ và hoạt động văn hóa đặc sắc trong Lễ hội Đền Hùng | 雄王祠节中独特的礼仪与文化 activity | `untranslated_term` | Sót từ tiếng Anh 'activity' chưa dịch trong tiêu đề tiếng Trung (cũng lặp lại ở blocks[12]). **→ Gợi ý:** Thay 'activity' bằng '活动' (雄王祠节中独特的礼仪与文化活动). |
| `en` | 🟡 MEDIUM | `blocks` | 25 phần tử (blocks[2] là tiêu đề bài, blocks[4] là đoạn mở đầu) | 26 phần tử: blocks[2] sót h1 tiếng Việt, blocks[4] lặp tiêu đề đã dịch | `array_mismatch` | Lệch số phần tử blocks (26 vs 25) do blocks[2] giữ nguyên h1 tiếng Việt và blocks[4] chèn thêm tiêu đề đã dịch, làm lệch chỉ số các block sau. **→ Gợi ý:** Thay blocks[2] bằng tiêu đề đã dịch và xóa blocks[4] bị lặp. |
| `en` | 🟡 MEDIUM | `headings` | 4 phần tử (tiêu đề bài + 3 mục H2) | 5 phần tử: [0] Giỗ Tổ Hùng Vương..., [1] Hùng Kings' Commemoration Day... | `array_mismatch` | Lệch số phần tử headings (5 vs 4) do sót h1 tiếng Việt ở headings[0] và lặp tiêu đề đã dịch ở headings[1]. **→ Gợi ý:** Xóa headings[0] tiếng Việt, chỉ giữ tiêu đề đã dịch ở headings[0]. |
| `ja` | 🟡 MEDIUM | `blocks` | 25 phần tử (blocks[2] là tiêu đề bài, blocks[4] là đoạn mở đầu) | 26 phần tử: blocks[2] sót h1 tiếng Việt, blocks[4] lặp tiêu đề tiếng Nhật | `array_mismatch` | Lệch số phần tử blocks (26 vs 25) do blocks[2] giữ nguyên h1 tiếng Việt và blocks[4] chèn thêm tiêu đề đã dịch. **→ Gợi ý:** Thay blocks[2] bằng tiêu đề tiếng Nhật và xóa blocks[4] bị lặp. |
| `ja` | 🟡 MEDIUM | `headings` | 4 phần tử (tiêu đề bài + 3 mục H2) | 5 phần tử: [0] Giỗ Tổ Hùng Vương..., [1] フング王の命日 - ベトナム民族のルーツへの回帰 | `array_mismatch` | Lệch số phần tử headings (5 vs 4) do sót h1 tiếng Việt ở headings[0] và lặp tiêu đề đã dịch ở headings[1]. **→ Gợi ý:** Xóa headings[0] tiếng Việt, chỉ giữ tiêu đề tiếng Nhật ở headings[0]. |
| `ko` | 🟡 MEDIUM | `blocks` | 25 phần tử (blocks[2] là tiêu đề bài, blocks[4] là đoạn mở đầu) | 26 phần tử: blocks[2] sót h1 tiếng Việt, blocks[4] lặp tiêu đề tiếng Hàn | `array_mismatch` | Lệch số phần tử blocks (26 vs 25) do blocks[2] giữ nguyên h1 tiếng Việt và blocks[4] chèn thêm tiêu đề đã dịch. **→ Gợi ý:** Thay blocks[2] bằng tiêu đề tiếng Hàn và xóa blocks[4] bị lặp. |
| `ko` | 🟡 MEDIUM | `blocks[7]` | ...là không gian văn hóa - lịch sử tiêu biểu của vùng Đất Tổ. | ...땅의 조상 지역을 대표하는 문화·역사 공간이다. | `mistranslation` | Dịch word-by-word 'Đất Tổ' thành '땅의 조상' (tổ tiên của đất), sai nghĩa so với 'vùng Đất Tổ' (vùng đất tổ tiên/cội nguồn). **→ Gợi ý:** Sửa thành '조상의 땅 지역' hoặc '본향(Đất Tổ) 지역'. |
| `ko` | 🟡 MEDIUM | `headings` | 4 phần tử (tiêu đề bài + 3 mục H2) | 5 phần tử: [0] Giỗ Tổ Hùng Vương..., [1] 훙왕 기일 - 베트남 민족의 뿌리를 향하여 | `array_mismatch` | Lệch số phần tử headings (5 vs 4) do sót h1 tiếng Việt ở headings[0] và lặp tiêu đề đã dịch ở headings[1]. **→ Gợi ý:** Xóa headings[0] tiếng Việt, chỉ giữ tiêu đề tiếng Hàn ở headings[0]. |
| `zh` | 🟡 MEDIUM | `blocks` | 25 phần tử (blocks[2] là tiêu đề bài, blocks[4] là đoạn mở đầu) | 26 phần tử: blocks[2] sót h1 tiếng Việt, blocks[4] lặp tiêu đề tiếng Trung | `array_mismatch` | Lệch số phần tử blocks (26 vs 25) do blocks[2] giữ nguyên h1 tiếng Việt và blocks[4] chèn thêm tiêu đề đã dịch. **→ Gợi ý:** Thay blocks[2] bằng tiêu đề tiếng Trung và xóa blocks[4] bị lặp. |
| `zh` | 🟡 MEDIUM | `headings` | 4 phần tử (tiêu đề bài + 3 mục H2) | 5 phần tử: [0] Giỗ Tổ Hùng Vương..., [1] 雄王忌日——心向越南民族根源 | `array_mismatch` | Lệch số phần tử headings (5 vs 4) do sót h1 tiếng Việt ở headings[0] và lặp tiêu đề đã dịch ở headings[1]. **→ Gợi ý:** Xóa headings[0] tiếng Việt, chỉ giữ tiêu đề tiếng Trung ở headings[0]. |
