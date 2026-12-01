---
id: E05
title: Mối ghép có độ dôi (lắp ép, lắp nóng) – áp suất tiếp xúc, ứng suất trục/moay-ơ, kiểm chảy, mômen và lực dọc truyền được, lực ép, nhiệt độ lắp nóng
nhom: E – Nguyên lý thiết kế
tieu_chuan: Không phải tiêu chuẩn – phương pháp theo Shigley (10th ed.) mục 3–16, 3–17 và 7–8; miền dung sai theo A03/A04
nguon:
  - "Shigley 10th ed., mục 3–16 (tr.130–131) Eq.(3–56)…(3–59); 3–17 Table 3–3 (tr.131); 7–8 (tr.387–392) Eq.(7–36)…(7–49), Table 7–9; Table A–5 (tr.1015)"
  - "Script: scripts/design_calc.py (hàm press_fit, dùng fit_lookup.py để lấy độ dôi từ ký hiệu lắp ghép)"
phien_ban: 2026-12 (Đợt 3)
trang_thai: verified
tu_khoa: [lắp có độ dôi, lắp ép, lắp nóng, press fit, shrink fit, áp suất tiếp xúc, ứng suất tiếp tuyến, moay-ơ, mômen truyền, hệ số ma sát, lực ép, H7/s6, H7/u6, H7/p6, giãn nở nhiệt]
---

# E05 – Mối ghép có độ dôi (Shigley 3–16, 7–8)

> Chọn lắp ghép: **A04** (Shigley Table 7–9 dùng cùng dãy lắp ghép ưu tiên ISO hệ lỗ). Tra sai lệch: `scripts/fit_lookup.py`. File này tính **bền và khả năng truyền tải** của lắp ghép có độ dôi.

## 1. Chọn kiểu lắp có độ dôi (Shigley Table 7–9, hệ lỗ)
| Lắp ghép | Mô tả (Shigley) |
|---|---|
| H7/p6 | Lắp chặt định vị: chi tiết cần cứng vững, đồng tâm chính xác nhưng không yêu cầu đặc biệt về áp suất lỗ |
| H7/s6 | Lắp ép trung bình: chi tiết thép thông thường hoặc lắp nóng với tiết diện mỏng; **chặt nhất dùng được với gang** |
| H7/u6 | Lắp ép mạnh: chi tiết chịu ứng suất cao, hoặc lắp nóng khi lực ép quá lớn không thực hiện được |

Lắp trung gian H7/k6, H7/n6 – định vị chính xác, **không dùng để truyền mômen bằng ma sát** (độ dôi nhỏ nhất có thể âm).

## 2. Độ dôi tính toán
- δ = d_trục − d_lỗ (theo đường kính) – Eq.(7–41). **δmin = dmin − Dmax** (Eq.7–42) dùng kiểm **khả năng truyền tải**; **δmax = dmax − Dmin** (Eq.7–43) dùng kiểm **bền (chảy)**.
- Lấy từ `python scripts/fit_lookup.py 40 H7/s6` → Nmin = 18 µm, Nmax = 59 µm.
- Nhấp nhô bề mặt bị san phẳng khi ép làm giảm độ dôi hữu hiệu ⚠️ – Shigley không đưa trị số hiệu chỉnh; nếu yêu cầu cao, áp dụng tiêu chuẩn chuyên ngành/sổ tay có số liệu [KN].

## 3. Áp suất và ứng suất (d = đường kính danh nghĩa, do = đường kính ngoài moay-ơ, di = lỗ trong trục rỗng)
- Khác vật liệu – Eq.(7–39): p = δ / { (d/Eo)·[(do² + d²)/(do² − d²) + νo] + (d/Ei)·[(d² + di²)/(d² − di²) − νi] }.
- Cùng vật liệu – Eq.(7–40): **p = (E·δ/(2d³))·[(do² − d²)(d² − di²)/(do² − di²)]**; trục đặc di = 0.
- Ứng suất tiếp tuyến tại mặt tiếp xúc (lớn nhất): trục σt = −p·(d² + di²)/(d² − di²) (Eq.7–44); **moay-ơ σt = p·(do² + d²)/(do² − d²)** (Eq.7–45). Ứng suất hướng kính σr = −p ở cả hai (Eq.7–46, 7–47).
- Kết hợp σt, σr theo tiêu chí bền (E01, von Mises) và so với Sy. Nếu trục hoặc moay-ơ **chảy khi lắp** thì không đạt áp suất thiết kế → mômen truyền giảm.
- Moay-ơ ngắn hơn trục: áp suất tăng ở hai đầu moay-ơ – dùng hệ số tập trung ứng suất, **lý thuyết hiếm khi lớn hơn 2** (Shigley 3–16, 7–8). Ứng suất do lắp ép là nén nên trường hợp mỏi thường lại được cải thiện; có thể bỏ qua ứng suất nén tĩnh khi tính mỏi trục nhưng phải xét tập trung ứng suất uốn gần đầu moay-ơ (ước lượng ban đầu ≤ 2).

## 4. Khả năng truyền tải (tính với p_min từ δmin)
- Lực ma sát dọc trục: **F = π·f·p·l·d** (Eq.7–48) – cũng là ước lượng lực ép khi lắp (tính với p_max).
- Mômen truyền: **T = (π/2)·f·p·l·d²** (Eq.7–49), l = chiều dài moay-ơ.
- **Hệ số ma sát f**: Shigley không cho trị số trong mục này → bộ này **không cấp giá trị mặc định**; người thiết kế nhập f theo tài liệu có nguồn (sổ tay, tiêu chuẩn lắp ghép, thí nghiệm). Script in kết quả dưới dạng T/f, F/f.
- Hệ số an toàn trượt: n = T_truyền_được/T_làm_việc (E01).

## 5. Lắp nóng (lắp bằng nhiệt)
- Biến dạng nhiệt tự do ε = α·ΔT (Eq.3–60) → nung moay-ơ đến ΔT ≥ (δmax + khe hở lắp)/(α·d) [suy ra từ Eq.3–60; khe hở lắp do người thiết kế chọn].
- Hệ số giãn nở dài trung bình 0–100 °C (Shigley Table 3–3, 10⁻⁶/°C): nhôm 23,9; đồng thau đúc 18,7; **thép các-bon 10,8**; gang 10,6; magie 25,2; thép niken 13,1; thép không gỉ 17,3; vonfram 4,3.
- Nhiệt độ nung không được làm thay đổi tổ chức/độ cứng đã nhiệt luyện của moay-ơ ⚠️ (giới hạn nhiệt độ tra theo vật liệu – F01/tài liệu nhiệt luyện).

## 6. Hằng số vật liệu (Shigley Table A–5)
| Vật liệu | E (GPa) | G (GPa) | ν |
|---|---|---|---|
| Thép các-bon | 207 | 79,3 | 0,292 |
| Thép không gỉ 18-8 | 190 | 73,1 | 0,305 |
| Gang xám | 100 | 41,4 | 0,211 |
| Nhôm (mọi hợp kim) | 71,7 | 26,9 | 0,333 |
| Đồng thau | 106 | 40,1 | 0,324 |
| Đồng thanh phốt pho | 111 | 41,4 | 0,349 |
| Đồng | 119 | 44,7 | 0,326 |
| Hợp kim titan | 114 | 42,4 | 0,340 |

## 7. Ví dụ chạy script
`python scripts/design_calc.py press_fit 40 80 50 H7/s6 0 530 310`
→ Ø40 H7/s6, moay-ơ thép Ø80 dài 50, trục đặc thép Sy = 530 MPa (AISI 1045 CD), moay-ơ Sy = 310 MPa (1045 HR) – Shigley Table A–20:
Nmin = 18 µm, Nmax = 59 µm; p_min = 34,9 MPa; p_max = 114,5 MPa; σt moay-ơ = 190,8 MPa; von Mises moay-ơ = 267 MPa → **ny moay-ơ = 1,16** (sát giới hạn – cân nhắc tăng do hoặc vật liệu moay-ơ bền hơn); T/f = 4,39·10⁶ N·mm (nhân với f có nguồn để ra mômen truyền được); F/f lực ép lớn nhất = 7,19·10⁵ N.
Kiểm tay Eq.(7–40): p_max = 207000·0,059/(2·40³)·(80² − 40²)·40²/80² = 114,5 MPa ✓.

## 8. Ghi bản vẽ
- Ghi ký hiệu lắp ghép trên bản vẽ lắp (Ø40 H7/s6) và miền dung sai trên bản vẽ chi tiết (C04, A01).
- Yêu cầu kỹ thuật bản vẽ lắp: phương pháp lắp ("Lắp nóng moay-ơ đến … °C" hoặc "Ép bằng máy ép, bôi dầu"), vát mép dẫn hướng đầu trục/lỗ [KN].
- Nhám mặt lắp ghép có độ dôi theo B03; dung sai độ trụ theo B02.
- Inventor 2021: *Design Accelerator → Cylindrical Press Fit / Shrink Fit Calculator*; SolidWorks Simulation: tiếp xúc *Shrink fit*. Kiểm lại p, σ theo §3.
