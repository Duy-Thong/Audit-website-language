# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ha-tinh/chua-da-thach-dong-tu`

- **Route:** `/van-hoa/ha-tinh/chua-da-thach-dong-tu`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ha-tinh/chua-da-thach-dong-tu
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ha-tinh__chua-da-thach-dong-tu.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ha-tinh/chua-da-thach-dong-tu | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ha-tinh/chua-da-thach-dong-tu | 🟡 MEDIUM | 2 | 0 | 1 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ha-tinh/chua-da-thach-dong-tu | 🟠 HIGH | 15 | 1 | 13 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ha-tinh/chua-da-thach-dong-tu | 🟡 MEDIUM | 3 | 0 | 2 | 1 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ha-tinh/chua-da-thach-dong-tu | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ha-tinh/chua-da-thach-dong-tu | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ha-tinh/chua-da-thach-dong-tu | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `title, h1, headings, blocks` | Chùa Đá (Thạch Động Tự) | 석굴사 (석동사) | `mistranslation` | Dịch sai "Chùa Đá" (Đá = stone/돌) thành "석굴사" (Chùa Hang/Động đá), gây nhầm lẫn với Chùa Hang. | 석사 (석동사) |
| `fr` | 🟡 MEDIUM | `blocks[7]` | làm nền đặt bàn thờ Phật. | qui aurait servi de base pour le autel du Bouddha. | `grammar_error` | Sai ngữ pháp tiếng Pháp: danh từ "autel" bắt đầu bằng nguyên âm nên phải dùng lược âm "l'autel", không dùng "le autel". | pour l'autel du Bouddha |
| `ja` | 🟡 MEDIUM | `blocks[17]` | Chùa Hang | ハン寺（洞窟寺院） | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Hang' \| Thực tế='ハン寺（洞窟寺院）' \| Chuẩn H1='ハン寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[10]` | Tảng đá 7 tấn mang dấu chân giữa lòng Thạch Động | Thạch Động 내부에 발자국이 있는 7톤 바위 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Thạch) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[11]` | Một điểm đặc biệt của Thạch Động Tự là tảng đá nguyên khối nặng khoảng 7 tấn được phát hiện trong quá trình phục dựng kh | Thạch Động Tự의 특별한 점은 옛 석굴 지역을 복원하는 과정에서 발견된 약 7톤 무게의 단일 암석이다. 이 바위는 약 1.7m 깊이에 있었고 표면에는 비교적 선명한 발자국 하나가 찍혀 있다. | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Thạch, Tự의) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[13]` | Bao quanh chùa là màu xanh của cây cối, nổi bật với cây thị cổ được người dân cho rằng đã hàng trăm năm tuổi. Phía trước | 사찰을 둘러싼 것은 나무들의 푸른빛이며, 주민들이 수백 년 된 것으로 여기는 고목 감나무가 특히 눈에 띈다. 앞쪽으로는 La 강을 향하고 뒤쪽으로는 Trà Sơn 산맥을 등지고 있어, 넓고도 고요한 공간을 이룬다. | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Sơn) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[14]` | Từ một cổ tự từng chịu nhiều mất mát bởi chiến tranh, Chùa Đá Hà Tĩnh hôm nay được phục dựng bằng sự chung tay của người | 전쟁으로 많은 손실을 겪은 고찰에서, 오늘날 Hà Tĩnh 석굴사는 주민과 불자들의 힘을 합친 복원으로 다시 세워졌다. 발자국이 있는 바위, 토기 탑암, 석굴과 같은 유적들은 600년이 넘은 이 유적만의 독특한 특징 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Tĩnh) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[17]` | Chùa Hang | 항 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Hang' \| Thực tế='항 사찰' \| Chuẩn H1='축항 사원' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[18]` | Chùa Đại Hùng | Đại Hùng 사찰 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Đại) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[18]` | Chùa Đại Hùng | Đại Hùng 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Đại Hùng' \| Thực tế='Đại Hùng 사찰' \| Chuẩn H1='대웅사' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[4]` | Chùa Đá (Thạch Động Tự) – cổ tự hơn 600 năm bên dãy Trà Sơn | 석굴사 (Thạch Động Tự) – Trà Sơn 산맥 곁 600년이 넘은 고찰 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Thạch, Tự, Sơn) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[5]` | Chùa Đá (Thạch Động Tự) hiện thuộc xã Đức Thọ, tỉnh Hà Tĩnh, nằm gần chân núi Tùng Lĩnh, phía trước hướng về không gian | 석굴사(Thạch Động Tự)는 현재 Hà Tĩnh 성 Đức Thọ 사에 속하며, Tùng Lĩnh 산 기슭 근처에 자리하고 앞쪽으로는 La 강 – Tùng Ảnh의 공간을 향하고 있다. 600년이 넘는 역사를 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (석굴사(Thạch, Tự)는, Tĩnh, Đức, Thọ, Lĩnh, Ảnh의, Sơn) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[6]` | Thạch Động Tự và câu chuyện ngôi chùa mang tên “Đá” | Thạch Động Tự와 “돌”이라는 이름을 지닌 사찰 이야기 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Thạch, Tự와) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[7]` | Theo tư liệu còn lưu lại, tiền thân của Chùa Đá Hà Tĩnh là Huyền Lâm Tự. Sau khi chùa cũ đổ nát, công trình được dựng lạ | 남아 있는 자료에 따르면, Hà Tĩnh 석굴사의 전신은 Huyền Lâm Tự였다. 옛 사찰이 무너진 후 건물은 다시 세워졌고 Thạch Động Tự, 즉 석굴사라는 이름을 갖게 되었다. 이 명칭은 Tam Bảo | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Tĩnh, Huyền, Tự였다, Thạch, Tự, Bảo) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[8]` | Không gian chùa là sự kết hợp giữa kiến trúc Phật giáo và cảnh quan tự nhiên. Qua Tam Quan là tượng Di Lặc, đài Quan Âm, | 사찰 공간은 불교 건축과 자연 경관이 결합된 형태이다. Tam Quan을 지나면 Di Lặc상, Quan Âm대, 18 나한상이 있는 길을 지나 Tam Bảo 전에 이른다. 지붕과 건축 부재에 있는 쌍룡이 달을 희롱 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Lặc상, Bảo) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[9]` | Phía sau chùa từng có am tháp bằng đất nung gắn với xá lợi của các nhà sư như Phan Lĩnh, Mai Phúc Thông và Võ Chân Nhân. | 사찰 뒤편에는 Phan Lĩnh, Mai Phúc Thông, Võ Chân Nhân과 같은 승려들의 사리와 관련된 토기 탑암이 있었다. 이는 고찰의 역사적 깊이를 밝히는 데 기여하는 중요한 유적이다. 2022년에 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Lĩnh, Võ) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[17]` | Chùa Hang | 洞寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Hang' \| Thực tế='洞寺' \| Chuẩn H1='杭寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[19]` | Đền Cả - Dinh Đô Quan Hoàng Mười | 大庙-黄十官祠 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Đền Cả - Dinh Đô Quan Hoàng Mười' \| Thực tế='大庙-黄十官祠' \| Chuẩn H1='大庙 - 十皇爷都城' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🔵 LOW | `headings[8], blocks[18]` | Chùa Đại Hùng | Đại Hùng寺 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt ("Đại Hùng") với chữ Hán ("寺"), không nhất quán với "大雄寺". | 大雄寺 |
| `ko` | 🔵 LOW | `title` | Chùa Đá (Thạch Động Tự) - Hà Tĩnh \| Deep Culture | 석굴사 (석동사) - 하띤 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `zh` | 🔵 LOW | `headings[8], blocks[18]` | Chùa Đại Hùng | Đại Hùng寺 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt ("Đại Hùng") với chữ Hán ("寺"), không nhất quán với "大雄寺". | 大雄寺 |
