# Báo cáo Audit Đa ngôn ngữ: DÂN TỘC MƯỜNG - NÉT VĂN HÓA ĐẶC SẮC GIỮA VÙNG TRUNG DU VÀ MIỀN NÚI BẮC BỘ - Phú Thọ | Deep Culture

- **Route gốc**: `/van-hoa/dan-toc-muong-net-van-hoa-dac-sac-giua-vung-trung-du-va-mien-nui-bac-bo`
- **URL Tiếng Việt**: https://v3-deepculture.vercel.app/vi/van-hoa/dan-toc-muong-net-van-hoa-dac-sac-giua-vung-trung-du-va-mien-nui-bac-bo
- **Model kiểm tra**: `gemini-3.5-flash-lite`
- **Thời gian kiểm tra**: 2026-12-29 06:12:15
- **Tổng số lỗi phát hiện**: `7`

## 1. Tổng quan theo ngôn ngữ

| Ngôn ngữ | Route cụ thể | Trạng thái | CRITICAL | HIGH | MEDIUM | LOW | Tổng lỗi |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **EN** (English) | `/en/van-hoa/dan-toc-muong-net-van-hoa-dac-sac-giua-vung-trung-du-va-mien-nui-bac-bo` | 🔵 LOW | 0 | 0 | 0 | 1 | **1** |
| **JA** (Japanese (日本語)) | `/ja/van-hoa/dan-toc-muong-net-van-hoa-dac-sac-giua-vung-trung-du-va-mien-nui-bac-bo` | 🔵 LOW | 0 | 0 | 0 | 1 | **1** |
| **KO** (Korean (한국어)) | `/ko/van-hoa/dan-toc-muong-net-van-hoa-dac-sac-giua-vung-trung-du-va-mien-nui-bac-bo` | 🔵 LOW | 0 | 0 | 0 | 1 | **1** |
| **ZH** (Chinese Simplified (中文)) | `/zh/van-hoa/dan-toc-muong-net-van-hoa-dac-sac-giua-vung-trung-du-va-mien-nui-bac-bo` | 🔵 LOW | 0 | 0 | 0 | 1 | **1** |
| **FR** (French (Français)) | `/fr/van-hoa/dan-toc-muong-net-van-hoa-dac-sac-giua-vung-trung-du-va-mien-nui-bac-bo` | 🔵 LOW | 0 | 0 | 0 | 1 | **1** |
| **DE** (German (Deutsch)) | `/de/van-hoa/dan-toc-muong-net-van-hoa-dac-sac-giua-vung-trung-du-va-mien-nui-bac-bo` | 🔵 LOW | 0 | 0 | 0 | 1 | **1** |
| **ES** (Spanish (Español)) | `/es/van-hoa/dan-toc-muong-net-van-hoa-dac-sac-giua-vung-trung-du-va-mien-nui-bac-bo` | 🔵 LOW | 0 | 0 | 0 | 1 | **1** |

## 2. Bảng chi tiết lỗi dịch cần sửa

| Ngôn ngữ | Route cụ thể | Vị trí | Tiếng Việt (Gốc) | Bản dịch hiện tại | Mức độ sai | Loại lỗi | Lý do & Đề xuất sửa |
| :---: | :--- | :--- | :--- | :--- | :---: | :--- | :--- |
| **DE** | `/de/van-hoa/dan-toc-muong-net-van-hoa-dac-sac-giua-vung-trung-du-va-mien-nui-bac-bo` | `block[21]` | Đoàn phụ nữ Mường biểu diễn chiêng trong lễ hội Khai hạ Mường Bi (Phú Thọ). chữ đậm | Eine Gruppe Mường-Frauen führt beim Khai-hạ-Fest von Mường Bi (Phú Thọ) Gong-Aufführungen auf. Fettdruck | 🔵 LOW | `untranslated` | Còn sót chú thích 'chữ đậm' được dịch thành 'Fettdruck'. **→ Gợi ý:** Eine Gruppe Mường-Frauen führt beim Khai-hạ-Fest von Mường Bi (Phú Thọ) Gong-Aufführungen auf. |
| **EN** | `/en/van-hoa/dan-toc-muong-net-van-hoa-dac-sac-giua-vung-trung-du-va-mien-nui-bac-bo` | `block[21]` | Đoàn phụ nữ Mường biểu diễn chiêng trong lễ hội Khai hạ Mường Bi (Phú Thọ). chữ đậm | A group of Mường women performing gongs at the Khai hạ Festival of Mường Bi (Phú Thọ). bold text | 🔵 LOW | `untranslated` | Còn sót cụm chú thích kỹ thuật 'chữ đậm' chưa dịch. **→ Gợi ý:** A group of Mường women performing gongs at the Khai hạ Festival of Mường Bi (Phú Thọ). |
| **ES** | `/es/van-hoa/dan-toc-muong-net-van-hoa-dac-sac-giua-vung-trung-du-va-mien-nui-bac-bo` | `block[21]` | Đoàn phụ nữ Mường biểu diễn chiêng trong lễ hội Khai hạ Mường Bi (Phú Thọ). chữ đậm | Grupo de mujeres Mường interpretando el gong en el lễ hội Khai hạ Mường Bi (Phú Thọ). chữ đậm | 🔵 LOW | `untranslated` | Còn sót cụm 'chữ đậm' nguyên văn tiếng Việt chưa dịch. **→ Gợi ý:** Grupo de mujeres Mường interpretando el gong en el lễ hội Khai hạ Mường Bi (Phú Thọ). |
| **FR** | `/fr/van-hoa/dan-toc-muong-net-van-hoa-dac-sac-giua-vung-trung-du-va-mien-nui-bac-bo` | `block[21]` | Đoàn phụ nữ Mường biểu diễn chiêng trong lễ hội Khai hạ Mường Bi (Phú Thọ). chữ đậm | Un groupe de femmes mường jouant du chiêng lors de la fête Khai hạ de Mường Bi (Phú Thọ). texte en gras | 🔵 LOW | `untranslated` | Còn sót chú thích 'chữ đậm' được dịch thành 'texte en gras'. **→ Gợi ý:** Un groupe de femmes mường jouant du chiêng lors de la fête Khai hạ de Mường Bi (Phú Thọ). |
| **JA** | `/ja/van-hoa/dan-toc-muong-net-van-hoa-dac-sac-giua-vung-trung-du-va-mien-nui-bac-bo` | `block[21]` | Đoàn phụ nữ Mường biểu diễn chiêng trong lễ hội Khai hạ Mường Bi (Phú Thọ). chữ đậm | Mường Bi（Phú Thọ）のKhai hạ祭りで銅鑼を演奏するムオン族の女性たち。 太字 | 🔵 LOW | `untranslated` | Còn sót chú thích 'chữ đậm' được dịch thành '太字'. **→ Gợi ý:** Mường Bi（Phú Thọ）のKhai hạ祭りで銅鑼を演奏するムオン族の女性たち。 |
| **KO** | `/ko/van-hoa/dan-toc-muong-net-van-hoa-dac-sac-giua-vung-trung-du-va-mien-nui-bac-bo` | `block[21]` | Đoàn phụ nữ Mường biểu diễn chiêng trong lễ hội Khai hạ Mường Bi (Phú Thọ). chữ đậm | 므엉비 카이하 축제(푸토)에서 므엉족 여성들이 꽹과리를 연주하는 모습. 굵은 글씨 | 🔵 LOW | `untranslated` | Còn sót chú thích 'chữ đậm' được dịch thành '굵은 글씨'. **→ Gợi ý:** 므엉비 카이하 축제(푸토)에서 므엉족 여성들이 꽹과리를 연주하는 모습. |
| **ZH** | `/zh/van-hoa/dan-toc-muong-net-van-hoa-dac-sac-giua-vung-trung-du-va-mien-nui-bac-bo` | `block[21]` | Đoàn phụ nữ Mường biểu diễn chiêng trong lễ hội Khai hạ Mường Bi (Phú Thọ). chữ đậm | 芒族妇女代表团在Mường Bi（Phú Thọ）的Khai hạ节上表演锣。 粗体字 | 🔵 LOW | `untranslated` | Còn sót chú thích 'chữ đậm' được dịch thành '粗体字'. **→ Gợi ý:** 芒族妇女代表团在Mường Bi（Phú Thọ）的Khai hạ节上表演锣。 |
