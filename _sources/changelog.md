# Nhật ký thay đổi – skill tieu-chuan-co-khi

## 1.1.0 – Dùng trên Claude và Antigravity (01/12/2026)
- Mới: **HUONG-DAN-SU-DUNG.md** – hướng dẫn cho kỹ sư (cài đặt, câu hỏi mẫu, đọc nhãn nguồn/[KN]/⚠️/"Chưa có", dùng script, quy trình mẫu trục → bản vẽ, cấu hình máy, cập nhật).
- INTEGRATION.md viết lại: submodule `standards/` là cách khuyến nghị (khóa tag, nâng phiên bản, clone `--recurse-submodules`, lưu ý Download ZIP và repo private); khối chèn SKILL.md cho skill Automation; mục 4 dùng trên Claude và Antigravity (định dạng, nơi cài theo App/IDE/CLI/Claude Code/ứng dụng Claude, đường dẫn khi chạy script, skill lồng, rule luôn bật của Antigravity, đóng gói .zip, MCP); checklist tích hợp; bỏ khuyến nghị `git submodule update --remote`.
- Script: `fit_lookup`, `geom_tol`, `thread_tol`, `gear_w`, `design_calc` đặt stdout UTF-8 – gọi qua pipe trên Windows (iLogic `Process`, MCP) không còn lỗi mã hóa tiếng Việt; ví dụ iLogic thêm `StandardOutputEncoding = UTF8` và kiểm mã thoát.
- README.md: cài đặt cho Antigravity/Claude, liên kết hướng dẫn, quy tắc phát hành theo tag. SKILL.md: ghi chú đường dẫn tương đối và nền tảng.
- Mới: thư mục **integration/** – `tcvn_mechanical.md` (file thay thế, tiếng Anh, không chứa trị số, dùng chung cho skill SolidWorks và Inventor Automation) và `HUONG-DAN-AP-DUNG-ANTIGRAVITY.md` (đọc hai skill trên Antigravity ngày 01/12/2026: hiện trạng, bảng đối chiếu nội dung cũ với STV – rãnh then, ổ lăn, dấu thập phân, nhám, chữ, lề, mã TCVN chưa có nguồn; các bước áp dụng; RULE_CLAUSES của design_rule_check; câu lệnh giao việc cho agent).
- Ghi nhận thiếu (đợt sau): cơ tính 65Mn, nhôm 5052-T651, 6061-T651, LCuZn20 (vật liệu trong template cơ quan); ISO 5817, ISO 13920.
- Không đổi trị số, CSV, khóa JSON.

## 1.0.0 – Đóng gói (01/12/2026)
- Test tích hợp trên Inventor 2021 (trục hộp giảm tốc): `_sources/bien-ban-test-inventor-2026-12-01.md` – 11 phát hiện.
- Sửa theo test: S01 §0 (trị số đã xác minh của template HSTK: TCVN, First Angle, chữ 2,5; lỗi ô vật liệu, khối lượng, tên chi tiết); A04 §2.4 (chi tiết lắp then trên trục, [KN] ⚠️); B03 §7 (thứ tự ưu tiên bảng nhám chuyên dùng); D06 (thiếu da max ⚠️).
- Sửa tham chiếu cũ "sẽ có ở Đợt 3" trong A04, C05, C08, D01, S01.
- Đóng gói: README.md, INTEGRATION.md, NOTICE.md, VERSION, .gitignore, config/site.example.json (+ site.local.json riêng máy), tests/run_tests.py.
- Script: thêm `--json` cho fit_lookup, geom_tol, thread_tol, design_calc; fit_lookup hiển thị dấu phẩy thập phân. verify_all chạy được không cần `_khao-sat` (bỏ qua kiểm 3, 4, 6).

## 2026-12 – Đợt 3 (lập 01/12/2026)
- Nhóm A: **A08** dung sai góc và côn (AT cấp 5–12, côn Morse, 7:24), **A09** dung sai ren hệ mét (4h…8g / 4H…8H, chiều dài vặn), **A10** dung sai bánh răng trụ TCVN 1067-84; **A03 §6** sai lệch cơ bản 500–3150 mm.
- Nhóm B: **B02** trị số dung sai hình học theo cấp 3–12.
- Nhóm E (mới, Shigley + Orlop): **E01** hệ số an toàn – bền tĩnh, **E02** mỏi, **E03** trục, **E04** bu lông (thêm mômen xiết MISUMI/JIS B 1051), **E05** lắp có độ dôi, **E06** ổ lăn, **E07** bánh răng AGMA, **E08** lò xo nén, **E09** mối hàn, **E10** nguyên tắc kết cấu Orlop.
- Nhóm F (mới): **F01** vật liệu – cơ tính, tính chất vật lý, đối chiếu mác (⚠️ [KN]).
- Dữ liệu mới: geom_tol_grade.csv, angle_tol_AT.csv, thread_fund_dev.csv, thread_tol_Td_TD1.csv, thread_tol_d2_D2.csv, thread_engagement.csv, gear_tol.csv, material_props.csv; fd_shaft.csv / fd_hole.csv thêm 16 khoảng 500–3150 mm.
- Script mới: geom_tol.py, thread_tol.py, gear_w.py, design_calc.py (se, shaft_d/n, key, bolt, press_fit, gear, spring, fe, c10, bearing). fit_lookup.py mở rộng đến 3150 mm.
- verify_all.py: thêm mục 11–17. SKILL.md (quy tắc 5 tính bền sơ bộ; bảng tra nhanh; công cụ), 00_index.md (sinh lại từ frontmatter, 43 file).
- Sửa: E01 bảng Mohr sửa đổi (ký tự `\|`), ví dụ C45 thay bằng AISI 1045 có nguồn; A09 bổ sung 3 ô ⚠️ phát hiện khi chạy verify 13.

## 2026-12 – Đợt 2 (lập 30/11/2026)
- Nhóm A: **A06** lắp ghép ổ lăn, **A07** then bằng – then bán nguyệt – then hoa chữ nhật.
- Nhóm C: **C05** ren và mối ghép ren, **C06** then/then hoa/chốt/đinh tán/hàn (ISO 2553 + TCVN 1691 cũ), **C07** bánh răng/đĩa xích/lò xo/ổ lăn/vòng bít, **C09** bản vẽ lắp – số vị trí – bảng kê. **C10** thêm mục H (biểu diễn quy ước) và I (bản vẽ lắp).
- Nhóm D (mới): **D01** ren hệ mét, **D02** bu lông – đai ốc – vòng đệm – lỗ lắp, **D03** then, **D04** chốt, **D05** vòng chặn, **D06** ổ bi đỡ, **D07** dãy kích thước ưu tiên – lỗ tâm – mép vát – rãnh thoát dao.
- Dữ liệu: 14 CSV mới trong data/ (mỗi dòng có cột nguồn).
- verify_all.py: thêm mục 5–10 cho dữ liệu Đợt 2. SKILL.md, 00_index.md cập nhật.
- Sửa: 4 ký tự `|` trong code span ở bảng ký hiệu hàn (C06) → `│`.

## 2026-12 – Đợt 1 (lập 30/11/2026)
- Tạo skill: SKILL.md, references/00_index.md.
- Nhóm A: A01–A05. Dữ liệu IT1–IT18 (≤3150 mm), sai lệch cơ bản trục/lỗ, Δ (≤500 mm) dạng CSV. Script fit_lookup.py.
- Nhóm B: B01 (GD&T), B03 (nhám, lớp phủ, nhiệt luyện).
- Nhóm C: C01, C02, C03, C04, C08, C10.
- Nhóm S: S01 Inventor 2021, S02 SolidWorks 2024 (draft – chờ xác minh menu trên máy).
- Kiểm chứng: xem _sources/bien-ban-kiem-chung.md (0 ô sai trên 1 614 phép so tự động + kiểm thủ công).
