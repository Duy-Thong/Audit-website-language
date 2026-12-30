# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/sac-cham-la-chi-di-san-van-hoa-giua-nhung-trien-ruong-bac-thang-dong-bac`

- **Route:** `/van-hoa/sac-cham-la-chi-di-san-van-hoa-giua-nhung-trien-ruong-bac-thang-dong-bac`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/sac-cham-la-chi-di-san-van-hoa-giua-nhung-trien-ruong-bac-thang-dong-bac
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__sac-cham-la-chi-di-san-van-hoa-giua-nhung-trien-ruong-bac-thang-dong-bac.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/sac-cham-la-chi-di-san-van-hoa-giua-nhung-trien-ruong-bac-thang-dong-bac | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/sac-cham-la-chi-di-san-van-hoa-giua-nhung-trien-ruong-bac-thang-dong-bac | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/sac-cham-la-chi-di-san-van-hoa-giua-nhung-trien-ruong-bac-thang-dong-bac | 🟠 HIGH | 4 | 3 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/sac-cham-la-chi-di-san-van-hoa-giua-nhung-trien-ruong-bac-thang-dong-bac | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/sac-cham-la-chi-di-san-van-hoa-giua-nhung-trien-ruong-bac-thang-dong-bac | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/sac-cham-la-chi-di-san-van-hoa-giua-nhung-trien-ruong-bac-thang-dong-bac | 🟠 HIGH | 2 | 2 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/sac-cham-la-chi-di-san-van-hoa-giua-nhung-trien-ruong-bac-thang-dong-bac | 🟠 HIGH | 1 | 1 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `de` | 🟠 HIGH | `blocks` | Giữa những dãy núi trùng điệp ở vùng Đông Bắc, người La Chí vẫn lưu giữ một đời sống văn hóa mang đậm dấu ấn riêng... | (missing vi.blocks[4]; de.blocks has 63 items vs 64 in vi) | `array_mismatch` | Missing the intro paragraph (vi.blocks[4]); de.blocks[4] jumps directly to the first section heading. | Translate and insert vi.blocks[4] at de.blocks[4]. |
| `de` | 🟠 HIGH | `blocks[26]` | kết hợp với khăn đội đầu, yếm và trang sức bạc | zusammen mit dem Kopfschuh, dem Brustlatz und dem Silberschmuck | `mistranslation` | 'khăn đội đầu' (headscarf) is mistranslated as 'Kopfschuh' (head-shoe) in blocks[26] and twice in blocks[27]. | zusammen mit dem Kopftuch, dem Brustlatz und dem Silberschmuck |
| `en` | 🟠 HIGH | `blocks` | Giữa những dãy núi trùng điệp ở vùng Đông Bắc, người La Chí vẫn lưu giữ một đời sống văn hóa mang đậm dấu ấn riêng... | (missing vi.blocks[4]; en.blocks has 63 items vs 64 in vi) | `array_mismatch` | Missing the intro paragraph (vi.blocks[4]); en.blocks[4] jumps directly to the first section heading. | Translate and insert vi.blocks[4] at en.blocks[4]. |
| `es` | 🟠 HIGH | `blocks` | Giữa những dãy núi trùng điệp ở vùng Đông Bắc, người La Chí vẫn lưu giữ một đời sống văn hóa mang đậm dấu ấn riêng... | (missing vi.blocks[4]; es.blocks has 63 items vs 64 in vi) | `array_mismatch` | Missing the intro paragraph (vi.blocks[4]); es.blocks[4] jumps directly to the first section heading. | Translate and insert vi.blocks[4] at es.blocks[4]. |
| `fr` | 🟠 HIGH | `blocks` | Giữa những dãy núi trùng điệp ở vùng Đông Bắc, người La Chí vẫn lưu giữ một đời sống văn hóa mang đậm dấu ấn riêng... | (missing vi.blocks[4]; fr.blocks has 63 items vs 64 in vi) | `array_mismatch` | Missing the intro paragraph (vi.blocks[4]); fr.blocks[4] jumps directly to the first section heading. | Translate and insert vi.blocks[4] at fr.blocks[4]. |
| `ja` | 🟠 HIGH | `blocks` | Giữa những dãy núi trùng điệp ở vùng Đông Bắc, người La Chí vẫn lưu giữ một đời sống văn hóa mang đậm dấu ấn riêng... | (missing vi.blocks[4]; ja.blocks has 63 items vs 64 in vi) | `array_mismatch` | Missing the intro paragraph (vi.blocks[4]); ja.blocks[4] jumps directly to the first section heading. | Translate and insert vi.blocks[4] at ja.blocks[4]. |
| `ko` | 🟠 HIGH | `blocks` | Giữa những dãy núi trùng điệp ở vùng Đông Bắc, người La Chí vẫn lưu giữ một đời sống văn hóa mang đậm dấu ấn riêng... | (missing vi.blocks[4]; ko.blocks has 63 items vs 64 in vi) | `array_mismatch` | Missing the intro paragraph (vi.blocks[4]); ko.blocks[4] jumps directly to the first section heading. | Translate and insert vi.blocks[4] at ko.blocks[4]. |
| `ko` | 🟠 HIGH | `blocks[42]` | Trồng trọt từ lâu đã là sinh kế chính của người La Chí. Với kinh nghiệm khai khẩn đất đai và làm ruộng bậc thang, đồng b | 라 찌(La Chí)족은 여러 토종 품종의 멥쌀벼와 찹쌀벼를 모두 재배한다. 그중 김 파이 토(kim phai thồ)는 알이 긴 멥쌀벼 품종으로 밥을 지으면 찰기가 있지만 수확량이 높지 않다. 코 띠 뚱(kho t | `en_phrase_in_ko` | Lẫn cụm tiếng Anh trong thân bài tiếng Hàn: kim phai | Chuẩn hóa/dịch lại sang đúng ngôn ngữ đích, không sót chữ Hán/tiếng Anh/chữ Việt có dấu. |
| `ko` | 🟠 HIGH | `blocks[53]` | Từ nguyên liệu sẵn có trong sản xuất và sinh hoạt, người La Chí đã hình thành cách chế biến... | 생산과 생활에서 readily available 재료로부터 라찌족은 산간 지역 조건에 맞는 식품 가공 및 보관 방법을 형성했다. | `untranslated_fragment` | Untranslated English phrase 'readily available' appears inside the Korean sentence. | 생산과 생활에서 손쉽게 구할 수 있는 재료로부터 라찌족은 산간 지역 조건에 맞는 식품 가공 및 보관 방법을 형성했다. |
| `zh` | 🟠 HIGH | `blocks` | Giữa những dãy núi trùng điệp ở vùng Đông Bắc, người La Chí vẫn lưu giữ một đời sống văn hóa mang đậm dấu ấn riêng... | (missing vi.blocks[4]; zh.blocks has 63 items vs 64 in vi) | `array_mismatch` | Missing the intro paragraph (vi.blocks[4]); zh.blocks[4] jumps directly to the first section heading. | Translate and insert vi.blocks[4] at zh.blocks[4]. |
| `fr` | 🟡 MEDIUM | `blocks[32]` | sau khi đồng bào hoàn thành việc cấy lúa | après que les habitants ont achevé la repiquage du riz | `grammar` | Wrong grammatical gender: 'repiquage' is masculine ('le repiquage'), not feminine ('la repiquage'). | après que les habitants ont achevé le repiquage du riz |
| `ko` | 🟡 MEDIUM | `blocks[35]` | Thầy cúng Mổ Cóc chủ trì lễ cúng tổ tiên dịp Tết Khu Cù Tê. | 뚜언 꾸 꾸 테(Tết Khu Cù Tê) 기간에 조상 제사를 주관하는 주술사 모 꼭(Mổ Cóc). | `cultural_term` | 'Tết' is mistransliterated as '뚜언' (which sounds like 'tuần') across blocks[35], [37], [38], [39], and [42]. | 뗏 꾸 꾸 테(Tết Khu Cù Tê) 기간에 조상 제사를 주관하는 주술사 모 꼭(Mổ Cóc). |
