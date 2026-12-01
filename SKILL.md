---
name: tieu-chuan-co-khi
description: Bộ tiêu chuẩn kỹ thuật cơ khí TCVN/ISO cho thiết kế 3D và lập bản vẽ 2D (Inventor, SolidWorks) – dung sai lắp ghép (kể cả ổ lăn, then, then hoa), dung sai chung, GD&T, nhám, khổ giấy, khung tên, nét vẽ, hình chiếu – hình cắt, ghi kích thước, vẽ quy ước ren – then – hàn – bánh răng – lò xo – ổ lăn, bản vẽ chi tiết, bản vẽ lắp và bảng kê, tra kích thước ren, bu lông, đai ốc, vòng đệm, lỗ lắp, then, chốt, vòng chặn, ổ bi, dãy kích thước ưu tiên, checklist HSTK; dung sai góc – côn, ren 6H/6g, bánh răng, trị số GD&T theo cấp; tính bền theo Shigley (hệ số an toàn, mỏi, trục, bu lông, lắp có độ dôi, ổ lăn, bánh răng AGMA, lò xo, mối hàn), nguyên tắc kết cấu Orlop, cơ tính vật liệu. Dùng khi vẽ mô hình, xuất bản vẽ, chọn/tra dung sai, tra chi tiết tiêu chuẩn, tính bền sơ bộ hoặc kiểm tra bản vẽ.
---

# Tiêu chuẩn kỹ thuật cơ khí (TCVN / ISO) – Đợt 1 + 2 + 3

Skill tri thức dùng chung cho các skill phần mềm (Inventor 2021, SolidWorks 2024). Skill phần mềm lo **thao tác**. Skill này lo **đúng tiêu chuẩn**.

## Nguyên tắc bắt buộc
1. **Góc chiếu thứ nhất (TCVN)**, đơn vị mm, **dấu phẩy thập phân**, mẫu HSTK của cơ quan được ưu tiên hơn mọi đề xuất trong skill.
2. **Trị số dung sai và kích thước chi tiết tiêu chuẩn không lấy từ trí nhớ**: dung sai tra A02/A03/A04 hoặc chạy `scripts/fit_lookup.py`; kích thước ren, bu lông, then, chốt, vòng chặn, ổ lăn tra nhóm D hoặc CSV trong `data/`. Khi phần mềm (Content Center/Toolbox) hiển thị trị số khác thì báo cho người dùng.
   Chi tiết tiêu chuẩn trong mô hình lắp **lấy từ Content Center/Toolbox theo ký hiệu ISO**, không vẽ tay.
3. Mỗi trị số trong các file đều có nguồn (tên sách + trang). Dòng gắn **[KN]** là kinh nghiệm thông dụng, không trích từ tài liệu nguồn: được dùng nhưng phải nói rõ là khuyến nghị. Dòng gắn **⚠️** là trị số còn nghi vấn: phải cảnh báo khi dùng.
4. File có `trang_thai: draft` (S01, S02) thì đường dẫn menu phải xác minh trên máy (ảnh chụp MCP) trước khi hướng dẫn chi tiết.
5. **Tính bền (nhóm E) là tính sơ bộ theo Shigley/AGMA** – không thay thế quy phạm chuyên ngành (kết cấu chịu áp lực, thiết bị nâng, kết cấu thép xây dựng). Mọi tính toán phải có tải trọng thực do người dùng cung cấp; skill không tự giả định tải. Trị số vật liệu lấy theo **trạng thái** (F01).
6. Trước khi xuất bản vẽ: chạy **checklist C10** (mục A–H cho bản vẽ chi tiết, thêm mục I cho bản vẽ lắp). Còn mục [!] "Không đạt" thì không xuất.

## Tra cứu nhanh – nên mở file nào
| Câu hỏi / việc | File |
|---|---|
| Khái niệm ES/EI/IT, hệ lỗ/hệ trục, **cách ghi dung sai trên bản vẽ**, dãy kích thước ưu tiên Ra40 | `references/A_dung-sai/A01_khai-niem-va-cach-ghi-dung-sai.md` |
| Trị số **IT1–IT18** (đến 3150 mm) | `references/A_dung-sai/A02_cap-dung-sai-IT.md` |
| **Sai lệch cơ bản** trục a…zc, lỗ A…ZC, Δ (đến 500 mm); d…u / D…U **500–3150 mm** | `references/A_dung-sai/A03_sai-lech-co-ban.md` |
| **Lắp ghép ưu tiên**, chọn lắp ghép theo chức năng, bảng tra nhanh H7, g6, k6…, độ hở/độ dôi | `references/A_dung-sai/A04_lap-ghep-uu-tien-va-chon-lap-ghep.md` |
| **Dung sai chung** (kích thước không ghi dung sai), ISO 2768 mK | `references/A_dung-sai/A05_dung-sai-chung.md` |
| **Lắp ghép ổ lăn**: dạng tải, chọn k6/H7…, dung sai hình học và nhám chỗ lắp ổ, vai trục | `references/A_dung-sai/A06_lap-ghep-o-lan.md` |
| **Then bằng, then bán nguyệt, then hoa chữ nhật**: kích thước, miền dung sai N9/JS9…, ghi trên bản vẽ | `references/A_dung-sai/A07_then-va-then-hoa.md` |
| **Dung sai góc và côn**: AT theo cấp, côn thông dụng, côn Morse, 7:24, lắp ghép côn, ghi bản vẽ | `references/A_dung-sai/A08_dung-sai-goc-va-con.md` |
| **Dung sai ren hệ mét** 4h…8g, 4H…8H, chiều dài vặn S/N/L, giới hạn d2, d, D1, D2 | `references/A_dung-sai/A09_dung-sai-ren-he-met.md` |
| **Dung sai bánh răng trụ** (TCVN 1067-84): cấp chính xác, dạng đối tiếp, Fr, fpt, ff, Fβ, jn min, fa, W, phôi | `references/A_dung-sai/A10_dung-sai-banh-rang.md` |
| **GD&T**: ký hiệu, khung dung sai, chuẩn, cách chỉ dẫn | `references/B_hinh-hoc-nham/B01_dung-sai-hinh-dang-vi-tri.md` |
| **Trị số dung sai hình học theo cấp 3–12** (phẳng, thẳng, trụ, tròn, song song, vuông góc, đảo, đồng trục, đối xứng…), cấp ↔ IT, vị trí lỗ bu lông | `references/B_hinh-hoc-nham/B02_tri-so-dung-sai-hinh-hoc-theo-cap.md` |
| **Nhám**: Ra/Rz, ký hiệu, cách ghi, chọn Ra theo chức năng và gia công, lớp phủ, nhiệt luyện | `references/B_hinh-hoc-nham/B03_nham-be-mat.md` |
| **Khổ giấy, khung bản vẽ, khung tên**, gấp bản vẽ | `references/C_trinh-bay-ban-ve/C01_kho-giay-khung-ban-ve-khung-ten.md` |
| **Tỉ lệ, nét vẽ, chữ viết**, đường dẫn | `references/C_trinh-bay-ban-ve/C02_ti-le-net-ve-chu-viet.md` |
| **Hình chiếu, hình cắt, mặt cắt, hình trích**, quy ước đơn giản hóa | `references/C_trinh-bay-ban-ve/C03_hinh-chieu-hinh-cat-mat-cat.md` |
| **Ghi kích thước**, ký hiệu Ø R □, chuẩn kích thước, chuỗi kích thước | `references/C_trinh-bay-ban-ve/C04_ghi-kich-thuoc.md` |
| **Ren**: loại ren, vẽ quy ước, ghi ký hiệu M/G/Tr, chiều dài bu lông – vít cấy – vít | `references/C_trinh-bay-ban-ve/C05_ren-va-moi-ghep-ren.md` |
| Vẽ quy ước **then, then hoa, chốt, đinh tán, ký hiệu hàn ISO 2553**, hàn thiếc, dán | `references/C_trinh-bay-ban-ve/C06_then-then-hoa-chot-dinh-tan-han.md` |
| **Bánh răng** (thông số, bảng thông số), đĩa xích, **lò xo**, **ổ lăn ISO 8826**, vòng bít | `references/C_trinh-bay-ban-ve/C07_banh-rang-lo-xo-o-lan.md` |
| **Bản vẽ chi tiết**: nội dung, trình tự, **yêu cầu kỹ thuật mẫu**, ký hiệu vật liệu | `references/C_trinh-bay-ban-ve/C08_ban-ve-chi-tiet.md` |
| **Bản vẽ lắp**: quy ước TCVN 3826, kích thước lắp, **số vị trí**, **bảng kê**, yêu cầu kỹ thuật lắp, vẽ tách chi tiết | `references/C_trinh-bay-ban-ve/C09_ban-ve-lap.md` |
| **Checklist kiểm tra bản vẽ** trước khi xuất | `references/C_trinh-bay-ban-ve/C10_checklist-kiem-tra-ban-ve.md` |
| **Ren hệ mét**: bước lớn/nhỏ, d2, d3, D1, As, mũi khoan lỗ ren | `references/D_tra-cuu/D01_ren-he-met.md` |
| **Bu lông, vít lục giác chìm, đai ốc, vòng đệm, lỗ trơn, khoét trụ, vát côn** | `references/D_tra-cuu/D02_bu-long-dai-oc-vong-dem-lo-lap.md` |
| Tra **then** (t1, t2 then bán nguyệt) | `references/D_tra-cuu/D03_then-tra-cuu.md` |
| **Chốt trụ, chốt côn** | `references/D_tra-cuu/D04_chot.md` |
| **Vòng chặn** trục/lỗ (rãnh d2, m, n) | `references/D_tra-cuu/D05_vong-chan.md` |
| **Ổ bi đỡ** 68/69/160/60/62/63: d × D × B, vai lắp, C; đọc ký hiệu ổ | `references/D_tra-cuu/D06_o-lan.md` |
| **Dãy kích thước ưu tiên** Ra5…Ra40, số Renard, **lỗ tâm ISO 6411**, mép vát, rãnh thoát dao | `references/D_tra-cuu/D07_ket-cau-tieu-chuan-va-day-kich-thuoc.md` |
| **Hệ số an toàn, tiêu chí bền tĩnh** (von Mises, Tresca, Coulomb-Mohr, Mohr sửa đổi) | `references/E_nguyen-ly-thiet-ke/E01_he-so-an-toan-va-ben-tinh.md` |
| **Mỏi**: Se, hệ số Marin, Kf, Goodman/Gerber/ASME/Soderberg, tải tổ hợp | `references/E_nguyen-ly-thiet-ke/E02_moi.md` |
| **Trục**: bố trí, DE-Goodman, kiểm chảy, độ võng – góc xoay ổ, tốc độ tới hạn, then | `references/E_nguyen-ly-thiet-ke/E03_truc.md` |
| **Mối ghép bu lông**: cấp bền, lực xiết, mômen xiết, kb/km/C, tách mối ghép, mỏi | `references/E_nguyen-ly-thiet-ke/E04_moi-ghep-bu-long.md` |
| **Lắp có độ dôi** (ép, nóng): áp suất, ứng suất, mômen truyền | `references/E_nguyen-ly-thiet-ke/E05_lap-ghep-do-doi.md` |
| **Ổ lăn**: tuổi thọ L10, C10 yêu cầu, độ tin cậy, Fe = XVFr + YFa, ổ côn, bôi trơn, bố trí | `references/E_nguyen-ly-thiet-ke/E06_o-lan-tuoi-tho.md` |
| **Bánh răng trụ – bền uốn và tiếp xúc (AGMA)** | `references/E_nguyen-ly-thiet-ke/E07_banh-rang-tinh-ben.md` |
| **Lò xo nén**: ứng suất, độ cứng, vật liệu dây, ổn định, mỏi, tần số riêng | `references/E_nguyen-ly-thiet-ke/E08_lo-xo.md` |
| **Mối hàn**: giáp mối, hàn góc, nhóm mối hàn, que hàn, AISC, cạnh hàn tối thiểu | `references/E_nguyen-ly-thiet-ke/E09_moi-han.md` |
| **Nguyên tắc kết cấu (Orlop)**: danh mục kiểm tra thống nhất hóa, định vị, độ cứng, đúc, gia công, lắp ráp | `references/E_nguyen-ly-thiet-ke/E10_nguyen-tac-ket-cau.md` |
| **Vật liệu**: cơ tính AISI/JIS/gang, tính chất vật lý, quy tắc ký hiệu, đối chiếu mác (⚠️ [KN]) | `references/F_vat-lieu/F01_vat-lieu-co-tinh-va-tuong-duong.md` |
| Thao tác trong **Inventor 2021** | `references/S_phan-mem/S01_ap-dung-inventor-2021.md` |
| Thao tác trong **SolidWorks 2024** | `references/S_phan-mem/S02_ap-dung-solidworks-2024.md` |
| Danh mục đầy đủ, từ khóa, trạng thái từng file | `references/00_index.md` |

## Công cụ
```
python scripts/fit_lookup.py 40 H7          # sai lệch lỗ Ø40H7 (đến 3150 mm)
python scripts/fit_lookup.py 40 H7/g6       # lắp ghép: Smax, Smin / Nmax
python scripts/fit_lookup.py 1200 IT8       # trị số IT
python scripts/geom_tol.py phang 120 7      # dung sai độ phẳng cấp 7, L = 120 mm → 16 µm
python scripts/thread_tol.py M10 6H/6g 15   # giới hạn d, d2, D1, D2; nhóm chiều dài vặn
python scripts/gear_w.py 3 50               # chiều dài pháp tuyến chung W, số răng đo zn
python scripts/design_calc.py se 690 cat 32 # giới hạn mỏi chi tiết (Shigley)
python scripts/design_calc.py shaft_d goodman 1,5 <Se> <Sut> <Sy> <Kf> <Kfs> <Ma> <Mm> <Ta> <Tm>
python scripts/design_calc.py bolt 12 1,75 8.8 30 207000 207000 0,2 1 0 10000
python scripts/design_calc.py press_fit 40 80 50 H7/s6 0 530 310
python scripts/design_calc.py c10 2500 25000 350 1,2 bi 90
python scripts/design_calc.py gear <P_kW> <n1> <m> <b> <z1> <z2> <J1> <J2> <Qv> <HB1> <HB2> <KH>
python scripts/design_calc.py spring 2,5 20 8 150 50 music sg 60
```
`design_calc.py` không kèm tham số in toàn bộ cú pháp (se, shaft_d, shaft_n, key, bolt, press_fit, gear, spring, fe, c10, bearing). Đơn vị SI: N, mm, MPa, N·mm.
Thêm `--json` vào cuối lệnh của `fit_lookup.py`, `geom_tol.py`, `thread_tol.py`, `design_calc.py` để nhận một dòng JSON (cho iLogic/macro/MCP). Khi phối hợp với skill **Inventor Automation / SolidWorks Automation**: đọc `INTEGRATION.md`; đường dẫn template và ánh xạ khung tên của máy nằm trong `config/site.local.json` (mẫu: `config/site.example.json`).
Đường dẫn trong skill này tính từ thư mục chứa SKILL.md (khi nhúng trong skill Automation là `standards/`); thư mục làm việc của agent có thể khác, nên ghép đường dẫn đầy đủ trước khi chạy script. Lệnh Python: `python` trên Windows, `python3` trên Linux. Dùng được trên Claude và Antigravity – cách cài, cách nhúng: `INTEGRATION.md` §2–4; hướng dẫn cho người dùng: `HUONG-DAN-SU-DUNG.md`.

Dữ liệu dung sai (µm): `IT_grades.csv`, `fd_shaft.csv`, `fd_hole.csv` (đến 3150 mm), `delta_hole.csv`, `geom_tol_grade.csv`, `angle_tol_AT.csv` (µrad), `thread_fund_dev.csv`, `thread_tol_Td_TD1.csv`, `thread_tol_d2_D2.csv`, `thread_engagement.csv` (mm), `gear_tol.csv`.

Dữ liệu chi tiết tiêu chuẩn (mm): `metric_thread.csv`, `bolt_hex_iso4014.csv`, `shcs_iso4762.csv`, `nut_hex.csv`, `washer_tcvn2061.csv`, `bolt_holes.csv`, `countersink_holes.csv`, `key_parallel.csv`, `key_woodruff.csv`, `pin_cyl_taper_tcvn.csv`, `retaining_ring_shaft_jisb2804.csv`, `retaining_ring_hole_jisb2804.csv`, `bearing_deep_groove.csv`, `preferred_sizes_Ra.csv`. Vật liệu: `material_props.csv` (MPa). Mỗi dòng có cột `nguon`.

Kiểm tra: `python tests/run_tests.py` (tự chứa, phải ĐẠT). Kiểm đầy đủ với bản trích nguồn: `python _sources/verify_all.py scripts <thư mục _khao-sat>` (17 nhóm; TỔNG SỐ Ô SAI: 0, kèm 3 cảnh báo ren ở A09 §5).

## Chưa có (không tự bịa – báo người dùng nếu cần)
- **Dung sai**: then hoa thân khai; sai lệch cơ bản a, b, c, x…zc (và K > IT8) cho D > 500 mm (tiêu chuẩn không quy định); ren hệ mét d > 90 mm; ren hình thang, ren ống; bánh răng côn, trục vít.
- **Tính bền**: ISO 6336 / TCVN cho bánh răng (chỉ có AGMA), đồ thị hệ số J (nhập tay), lò xo kéo, lò xo xoắn, lò xo đĩa; ổ trượt; khớp nối, phanh, ly hợp, đai, xích (Shigley Ch.12, 16, 17 chưa đưa vào).
- **Vật liệu**: bảng đối chiếu mác có nguồn (F01 §6 chỉ là [KN]); cơ tính mác TCVN theo tiêu chuẩn mác; quy tắc ký hiệu JIS.
- **Chi tiết tiêu chuẩn**: vòng đệm **ISO 7089** (chỉ có TCVN 2061-77), rãnh thoát dao **TCVN 2034-77**, kích thước **lỗ tâm** theo đường kính trục, ổ đũa côn, ổ bi đỡ chặn, ổ 60xx d > 75, mép vát ổ 63xx d ≥ 25 (dùng Content Center/Toolbox hoặc catalog).
