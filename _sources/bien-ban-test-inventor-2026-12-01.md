---
title: Biên bản test tích hợp trên Inventor 2021 – trục hộp giảm tốc (01/12/2026)
pham_vi: SKILL tieu-chuan-co-khi + MCP Inventor 2021 (server 1.0.2) + template HSTK cơ quan
ket_qua: "Hoàn thành thiết kế + mô hình 3D; bản vẽ dừng ở bước hình cắt (Inventor bị đóng trong lúc chờ). 11 phát hiện, đã xử lý 7 trong file skill; 4 thuộc MCP/template – chuyển cho skill Inventor Automation"
---

# Biên bản test Inventor 2021 – 01/12/2026

## 1. Nội dung test
Thiết kế trục trung gian hộp giảm tốc **chỉ bằng cách tra skill**, dựng 3D, lập bản vẽ chi tiết A3 theo template HSTK.

| Bước | Tra file | Kết quả chọn |
|---|---|---|
| Ổ lăn 6205, ngõng trục | A06 §8, D06, `fit_lookup.py 25 k6` | Ø25k6 (+0,015/+0,002); vai ≥ Ø31 → chọn Ø32; R chân vai ≤ 1 → R1; đảo mặt mút vai ≤ 0,02; Ra ngõng ≤ 1,25, mặt vai ≤ 2,5 |
| Then bằng Ø20 / Ø30 | D03, A07, `fit_lookup.py 6 N9 / 8 N9` | 6×6, t1 3,5 → 16,5 −0,1; 8×7, t1 4 → 26 −0,2; rãnh N9; l = 32 / 36 (dãy chiều dài then) |
| Lắp bánh răng, khớp nối | A04 | Ø30k6, Ø20k6 – **phải suy từ Shigley "định vị trung gian"** (xem phát hiện F6) |
| Dung sai hình học | B02 (cấp 7), A06 | Đảo hướng kính Ø30, Ø20 so với A–B: 0,025; độ tròn ngõng ổ 0,006 (½ IT6) |
| Nhám | B03 §7, A06 §6 | Xung đột: B03 cho Ra 0,4 với Ø30k6 (IT6, D ≤ 50), A06 cho Ra 1,25 với ngõng ổ k6 (F7) |
| Mép vát, góc lượn | D07 §4, C08 §4 | Vát 1×45° đầu trục và mặt vào lắp; 0,5×45° các cạnh khác; R0,5 không chỉ dẫn |
| Lỗ tâm | D07 §3 | Chưa có bảng cỡ theo đường kính – để trống, đúng quy tắc "không tự bịa" |
| Kiểm bền (tải giả định P = 3 kW, n = 300 vg/ph) | E02, E03, F01, `design_calc.py` | Đầu Ø20 có rãnh then, AISI 1045 cán nóng: n_mỏi 1,80; **n_chảy 0,98** → cần thép kéo nguội/tôi cải thiện hoặc tăng d. Then: l_min 15,4 mm (đạt với l = 32) |

Mô hình: `_test/Truc_test.ipt` (152 mm, 6 bậc, 2 rãnh then, khối lượng 0,654 kg với "Steel, Carbon").

## 2. Đã xác minh trên máy (cập nhật S01)
- Template chi tiết: `Standard.ipt` trong thư mục template cơ quan. Template bản vẽ HSTK: `TTCN-Arial - Inventor 2021.idw` gồm các tờ Danh kê, Bảng kê, Bản vẽ lắp, Sơ đồ nguyên lý, BVCT; có sheet format A4 D KTM … A0 N KTM, A0–A3 N BL, A4 D BK.
- **Drafting standard "TCVN", First Angle = True** ✓; dimension style "TCVN" (mm, 1 chữ số thập phân, mũi tên tô đặc); text style "TCVN 2.5" (Arial, **cao 2,5 mm**); surface texture / FCF style "TCVN".
- Layer cơ quan: Nét đậm 0,5; Nét mảnh 0,25; Nét khuất 0,25 nét đứt; Đường tâm 0,25 gạch chấm dài; Kích thước 0,25; Mặt cắt 0,2.

## 3. Phát hiện
| # | Phát hiện | Loại | Xử lý |
|---|---|---|---|
| F1 | Chữ số kích thước template cơ quan cao **2,5 mm**, C02/S01 ghi 3,5 mm | Skill ↔ template | S01: template cơ quan được ưu tiên (quy tắc 1 SKILL.md); ghi rõ trị số đã xác minh |
| F2 | Ô vật liệu khung tên lấy **tên vật liệu Inventor** ("Steel, Carbon"); thư viện không có vật liệu TCVN (tìm "C45" = 0 kết quả) | Template | S01: bắt buộc tạo thư viện vật liệu TCVN (vd. "Thép C45 – thường hóa") trước khi xuất HSTK; chuyển skill Inventor Automation |
| F3 | Ô khối lượng hiển thị **"0.7 kg"** (dấu chấm, 1 chữ số) – trái A01 (dấu phẩy) | Template | S01 ⚠️: kiểm định dạng thuộc tính khối lượng trong title block |
| F4 | Ô tên chi tiết trống dù đã điền *Description* – title block dùng thuộc tính khác (nghi *Title*) | Template | S01 ⚠️: lập bảng ánh xạ ô khung tên ↔ iProperty |
| F5 | Template có sẵn họ tên, ngày (4/2025) ở các ô ký | Template | Nhắc người dùng; iLogic xuất HSTK cần ghi đè |
| F6 | A04 **không có bảng ứng dụng theo chi tiết** (bánh răng, khớp nối, puli lắp then) – phải suy từ mô tả Shigley | Skill | A04 §2.4 bổ sung hướng dẫn chọn có nhãn [KN] + ⚠️ |
| F7 | Xung đột nhám: B03 bảng chung (IT6, D ≤ 50: Ra 0,4) ↔ A06 (ngõng ổ k6: Ra 1,25) | Skill | B03 §7 thêm quy tắc ưu tiên: bảng chuyên dùng (A06…) > bảng chung |
| F8 | D06 chỉ có **đường kính vai trục tối thiểu** (ds min), không có tối đa → có nguy cơ vai chạm phớt/vòng cách | Skill | D06 ⚠️ ghi rõ giới hạn; tra catalog hãng (da max) |
| F9 | MCP `sketch_draw`: line + arc rời không tạo profile kín; phác thảo trên mặt XZ có **trục X sketch ngược trục X mô hình** | MCP | Ghi vào INTEGRATION.md cho skill Inventor Automation (dùng iLogic tạo rãnh then; kiểm `SketchToModelSpace`) |
| F10 | iLogic có Sub phụ phải viết dạng `Sub Main()`; một lần chạy treo 140 s (không thấy hộp thoại) | MCP | Ghi INTEGRATION.md |
| F11 | `Centerlines.Add` lỗi E_FAIL → vẽ đường tâm bằng sketch trên layer "Duong tam"; hình cắt rời bị khóa thẳng hàng với hình gốc (không có `BreakAlignment` trên SectionDrawingView) | MCP | Ghi INTEGRATION.md; cần thêm công cụ section/centerline cho MCP |

## 4. Việc còn lại của bài test
Lập lại bản vẽ (hình cắt rời, kích thước + dung sai, GD&T, nhám, yêu cầu kỹ thuật), xuất PDF và kiểm C10 – làm khi skill Inventor Automation có công cụ section/centerline (F11) và template sửa F2–F5.
