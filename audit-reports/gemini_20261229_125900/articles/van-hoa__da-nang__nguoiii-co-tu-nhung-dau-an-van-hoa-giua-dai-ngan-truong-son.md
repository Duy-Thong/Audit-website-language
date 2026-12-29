# Báo cáo Audit Đa ngôn ngữ: Người Cơ Tu - Dấu ấn văn hóa giữa đại ngàn Trường Sơn - Đà Nẵng | Deep Culture

- **Route gốc**: `/van-hoa/da-nang/nguoiii-co-tu-nhung-dau-an-van-hoa-giua-dai-ngan-truong-son`
- **URL Tiếng Việt**: https://v3-deepculture.vercel.app/vi/van-hoa/da-nang/nguoiii-co-tu-nhung-dau-an-van-hoa-giua-dai-ngan-truong-son
- **Model kiểm tra**: `gemini-3.5-flash-lite`
- **Thời gian kiểm tra**: 2026-12-29 06:09:07
- **Tổng số lỗi phát hiện**: `12`

## 1. Tổng quan theo ngôn ngữ

| Ngôn ngữ | Route cụ thể | Trạng thái | CRITICAL | HIGH | MEDIUM | LOW | Tổng lỗi |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **EN** (English) | `/en/van-hoa/da-nang/nguoiii-co-tu-nhung-dau-an-van-hoa-giua-dai-ngan-truong-son` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **JA** (Japanese (日本語)) | `/ja/van-hoa/da-nang/nguoiii-co-tu-nhung-dau-an-van-hoa-giua-dai-ngan-truong-son` | 🔵 LOW | 0 | 0 | 0 | 7 | **7** |
| **KO** (Korean (한국어)) | `/ko/van-hoa/da-nang/nguoiii-co-tu-nhung-dau-an-van-hoa-giua-dai-ngan-truong-son` | 🔴 CRITICAL | 1 | 0 | 0 | 0 | **1** |
| **ZH** (Chinese Simplified (中文)) | `/zh/van-hoa/da-nang/nguoiii-co-tu-nhung-dau-an-van-hoa-giua-dai-ngan-truong-son` | 🔴 CRITICAL | 1 | 0 | 0 | 0 | **1** |
| **FR** (French (Français)) | `/fr/van-hoa/da-nang/nguoiii-co-tu-nhung-dau-an-van-hoa-giua-dai-ngan-truong-son` | 🔴 CRITICAL | 1 | 0 | 0 | 0 | **1** |
| **DE** (German (Deutsch)) | `/de/van-hoa/da-nang/nguoiii-co-tu-nhung-dau-an-van-hoa-giua-dai-ngan-truong-son` | 🔴 CRITICAL | 1 | 0 | 0 | 0 | **1** |
| **ES** (Spanish (Español)) | `/es/van-hoa/da-nang/nguoiii-co-tu-nhung-dau-an-van-hoa-giua-dai-ngan-truong-son` | 🔴 CRITICAL | 1 | 0 | 0 | 0 | **1** |

## 2. Bảng chi tiết lỗi dịch cần sửa

| Ngôn ngữ | Route cụ thể | Vị trí | Tiếng Việt (Gốc) | Bản dịch hiện tại | Mức độ sai | Loại lỗi | Lý do & Đề xuất sửa |
| :---: | :--- | :--- | :--- | :--- | :---: | :--- | :--- |
| **DE** | `/de/van-hoa/da-nang/nguoiii-co-tu-nhung-dau-an-van-hoa-giua-dai-ngan-truong-son` | `blocks` | 45 đoạn nội dung | (Trống) | 🔴 CRITICAL | `missing_content` | Nội dung chính của bài viết bị trống hoàn toàn. **→ Gợi ý:** Bổ sung bản dịch nội dung sang German (Deutsch). |
| **ES** | `/es/van-hoa/da-nang/nguoiii-co-tu-nhung-dau-an-van-hoa-giua-dai-ngan-truong-son` | `blocks` | 45 đoạn nội dung | (Trống) | 🔴 CRITICAL | `missing_content` | Nội dung chính của bài viết bị trống hoàn toàn. **→ Gợi ý:** Bổ sung bản dịch nội dung sang Spanish (Español). |
| **FR** | `/fr/van-hoa/da-nang/nguoiii-co-tu-nhung-dau-an-van-hoa-giua-dai-ngan-truong-son` | `blocks` | 45 đoạn nội dung | (Trống) | 🔴 CRITICAL | `missing_content` | Nội dung chính của bài viết bị trống hoàn toàn. **→ Gợi ý:** Bổ sung bản dịch nội dung sang French (Français). |
| **KO** | `/ko/van-hoa/da-nang/nguoiii-co-tu-nhung-dau-an-van-hoa-giua-dai-ngan-truong-son` | `blocks` | 45 đoạn nội dung | (Trống) | 🔴 CRITICAL | `missing_content` | Nội dung chính của bài viết bị trống hoàn toàn. **→ Gợi ý:** Bổ sung bản dịch nội dung sang Korean (한국어). |
| **ZH** | `/zh/van-hoa/da-nang/nguoiii-co-tu-nhung-dau-an-van-hoa-giua-dai-ngan-truong-son` | `blocks` | 45 đoạn nội dung | (Trống) | 🔴 CRITICAL | `missing_content` | Nội dung chính của bài viết bị trống hoàn toàn. **→ Gợi ý:** Bổ sung bản dịch nội dung sang Chinese Simplified (中文). |
| **JA** | `/ja/van-hoa/da-nang/nguoiii-co-tu-nhung-dau-an-van-hoa-giua-dai-ngan-truong-son` | `block[29]` | Năm 2014, vũ điệu này của người Cơ Tu tại Quảng Nam được đưa vào Danh mục di sản văn hóa phi vật thể quốc gia. | 2014年、Quảng NamのCơ Tuの人々によるこの踊りは、国家無形文化遺産リストに登録された。 | 🔵 LOW | `untranslated` | Tên tỉnh Quảng Nam chưa được dịch sang tiếng Nhật giống như các phần khác trong bài. **→ Gợi ý:** 2014年、クアンナム省のコトゥ族の人々によるこの踊りは、国家無形文化遺産リストに登録された。 |
| **JA** | `/ja/van-hoa/da-nang/nguoiii-co-tu-nhung-dau-an-van-hoa-giua-dai-ngan-truong-son` | `block[30]` | Nam nữ người Cơ Tu múa Tung tung da dá trên sân làng | 村の広場でTung tung da dáを踊るCơ Tuの男女 | 🔵 LOW | `untranslated` | Tên dân tộc Cơ Tu giữ nguyên dạng Latinh thay vì katakana như tiêu chuẩn dịch tiếng Nhật của bài. **→ Gợi ý:** 村の広場でTung tung da dáを踊るコトゥ族の男女 |
| **JA** | `/ja/van-hoa/da-nang/nguoiii-co-tu-nhung-dau-an-van-hoa-giua-dai-ngan-truong-son` | `block[35]` | Nghệ nhân Cơ Tu đan gùi Tà lắt ba ngăn bằng mây | 籐で三層のTà lắt籠を編むCơ Tuの職人 | 🔵 LOW | `untranslated` | Tên dân tộc Cơ Tu giữ nguyên dạng Latinh. **→ Gợi ý:** 籐で三層のTà lắt籠を編むコトゥ族の職人 |
| **JA** | `/ja/van-hoa/da-nang/nguoiii-co-tu-nhung-dau-an-van-hoa-giua-dai-ngan-truong-son` | `block[36]` | Nghệ nhân Cơ Tu ở vùng Tây Giang đang tạc tượng gỗ | Tây Giang地方で木像を彫るCơ Tuの職人 | 🔵 LOW | `untranslated` | Tên dân tộc Cơ Tu giữ nguyên dạng Latinh. **→ Gợi ý:** タイザン地方で木像を彫るコトゥ族の職人 |
| **JA** | `/ja/van-hoa/da-nang/nguoiii-co-tu-nhung-dau-an-van-hoa-giua-dai-ngan-truong-son` | `block[39]` | Tại khu vực Tà Lang - Giàn Bí, thuộc phường Hải Vân, thành phố Đà Nẵng hiện nay... | 現在のĐà Nẵng市Hải Vân街区に属するTà Lang - Giàn Bí地区では... | 🔵 LOW | `untranslated` | Tên địa danh Đà Nẵng và Hải Vân giữ nguyên dạng Latinh. **→ Gợi ý:** 現在のダナン市ハイヴァン街区に属するタラン・ジャンビ地区では... |
| **JA** | `/ja/van-hoa/da-nang/nguoiii-co-tu-nhung-dau-an-van-hoa-giua-dai-ngan-truong-son` | `block[40]` | Bảo tồn văn hóa Cơ Tu vì thế... | したがって、Cơ Tu文化の保全とは... | 🔵 LOW | `untranslated` | Tên dân tộc Cơ Tu giữ nguyên dạng Latinh. **→ Gợi ý:** したがって、コトゥ文化の保全とは... |
| **JA** | `/ja/van-hoa/da-nang/nguoiii-co-tu-nhung-dau-an-van-hoa-giua-dai-ngan-truong-son` | `block[42]` | Phụ nữ Cơ Tu tại Tà Lang - Giàn Bí, phường Hải Vân, Đà Nẵng hướng dẫn... | Đà Nẵng市Hải Vân街区Tà Lang - Giàn BíのCơ Tuの女性たちが... | 🔵 LOW | `untranslated` | Tên địa danh và dân tộc giữ nguyên dạng Latinh. **→ Gợi ý:** ダナン市ハイヴァン街区タラン・ジャンビのコトゥ族の女性たちが... |
