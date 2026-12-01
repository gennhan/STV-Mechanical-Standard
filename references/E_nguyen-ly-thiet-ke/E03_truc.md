---
id: E03
title: Thiết kế trục – vật liệu, bố trí kết cấu, tính bền mỏi DE (Goodman/Gerber/ASME/Soderberg), kiểm chảy, độ võng/góc xoay, tốc độ tới hạn, then và vít định vị
nhom: E – Nguyên lý thiết kế
tieu_chuan: Không phải tiêu chuẩn – phương pháp theo Shigley (10th ed.) Chương 7
nguon:
  - "Shigley 10th ed., mục 7–2…7–7 (tr.352–387): Eq.(7–1)…(7–23); Table 7–1 (tr.365), Table 7–2 (tr.372); Ex.7–1, Ex.7–6"
  - "Script: scripts/design_calc.py (hàm shaft_n, shaft_d, key_length) – kiểm bằng Shigley Ex.7–1 và Ex.7–6"
phien_ban: 2026-12 (Đợt 3)
trang_thai: verified
tu_khoa: [trục, shaft, DE-Goodman, DE-Gerber, ASME elliptic, Soderberg, von Mises, vai trục, góc lượn, rãnh then, vòng chặn, độ võng, góc xoay ổ, tốc độ tới hạn, Rayleigh, then bằng, vít định vị, bố trí trục]
---

# E03 – Thiết kế trục (Shigley Ch.7)

> Trình tự: **bố trí kết cấu (§2) → tính sơ bộ đường kính theo bền mỏi tại các mặt cắt nguy hiểm (§3–4) → hoàn thiện kích thước theo ổ, then, vòng chặn tiêu chuẩn (D03, D05, D06) → kiểm độ võng/góc xoay (§5) → kiểm tốc độ tới hạn (§6)**. Ứng suất tại một mặt cắt chỉ phụ thuộc hình học lân cận, còn độ võng phụ thuộc toàn trục – vì vậy tính bền trước, kiểm cứng sau (Shigley 7–1).

## 1. Vật liệu trục (Shigley 7–2)
- Phần lớn trục làm bằng **thép các-bon thấp/trung bình kéo nguội hoặc cán nóng**, kiểu AISI 1020–1050. Bắt đầu tính với thép rẻ; chỉ khi bền quyết định (không phải cứng) mới chuyển sang thép bền cao để giảm đường kính – vì **độ võng không phụ thuộc độ bền, chỉ phụ thuộc E** (thép mọi mác E ≈ 207 GPa).
- Thép hợp kim nhiệt luyện khi cần: AISI 1340–50, 3140–50, 4140, 4340, 5140, 8650. Thấm các-bon khi trục làm luôn ngõng ổ trượt: 1020, 4320, 4820, 8620. Mác tương đương TCVN/JIS: **F01**.
- Thép kéo nguội dùng cho đường kính dưới khoảng 3 in (≈ 75 mm); mặt không lắp ghép có thể để nguyên phôi. Thép cán nóng phải gia công toàn bộ bề mặt. Trục lớn cần độ đồng tâm cao: gia công thô → nhiệt luyện khử ứng suất → gia công tinh.

## 2. Bố trí kết cấu trục (Shigley 7–3)
| Vấn đề | Hướng dẫn |
|---|---|
| Vị trí chi tiết | Đặt chi tiết chịu tải **giữa hai ổ**; nếu phải công-xôn (puli, đĩa xích) thì giữ đoạn công-xôn ngắn. Chi tiết chịu tải đặt **gần ổ**. Trục càng ngắn càng tốt; để khe hở dọc trục cho dầu bôi trơn và vam tháo |
| Số ổ | **Thường chỉ dùng 2 ổ**; trục rất dài nhiều ổ phải chú ý độ đồng trục ổ |
| Định vị dọc trục | Chủ yếu bằng **vai trục**; tải nhỏ dùng vòng chặn (D05), bạc chặn, vòng kẹp; tải rất nhỏ có thể dùng lắp ép, chốt, vít định vị |
| Tải dọc trục | **Chỉ một ổ nhận tải dọc trục** (ổ cố định), ổ kia tùy động – cho phép dung sai chiều dài lớn hơn và tránh kẹt khi trục giãn nở nhiệt |
| Truyền mômen | Then (phổ biến, kinh tế, lắp lỏng dễ tháo), then hoa (mômen lớn, cho phép trượt dọc), vít định vị, chốt, lắp ép/lắp nóng, mối ghép côn (đầu trục công-xôn, có thể tháo nhưng định vị dọc kém) |
| Lắp ráp | **Đường kính lớn nhất ở giữa**, nhỏ dần về hai đầu để luồn chi tiết; nếu cần vai ở cả hai phía của một chi tiết thì một phía phải là vòng chặn hoặc bạc |

## 3. Tập trung ứng suất – ước lượng sơ bộ khi chưa có kích thước (Shigley Table 7–1)
| Kết cấu | Kt uốn | Kts xoắn | Kt kéo |
|---|---|---|---|
| Vai trục, góc lượn sắc (r/d = 0,02) | 2,7 | 2,2 | 3,0 |
| Vai trục, góc lượn tròn tốt (r/d = 0,1) | 1,7 | 1,5 | 1,9 |
| Rãnh then dao phay ngón (r/d = 0,02) | 2,14 | 3,0 | – |
| Rãnh then dao phay đĩa (sled runner) | 1,7 | – | – |
| Rãnh vòng chặn | 5,0 | 3,0 | 5,0 |

- Lấy Kf = Kt (thiên an toàn) ở vòng tính đầu; khi đã có r, d thực thì tra Kt theo biểu đồ (Shigley A–15) và tính Kf = 1 + q(Kt − 1) (E02 §3).
- Rãnh then gần vai trục: Shigley gợi ý **giữ đầu rãnh then cách điểm bắt đầu góc lượn vai trục ít nhất d/10** để hai vùng tập trung ứng suất không chồng nhau.

## 4. Tính bền trục chịu uốn quay + xoắn (Shigley 7–4)
Ứng suất danh nghĩa trục đặc: σa = Kf·32Ma/(πd³), σm = Kf·32Mm/(πd³), τa = Kfs·16Ta/(πd³), τm = Kfs·16Tm/(πd³) (Eq.7–1, 7–2). Bỏ qua lực dọc trục (thường nhỏ). Von Mises: σ′a = (σa² + 3τa²)^½, σ′m = (σm² + 3τm²)^½ (Eq.7–5, 7–6).

Trục quay chịu mômen uốn cố định và mômen xoắn không đổi là trường hợp phổ biến: **Ma ≠ 0, Mm = 0; Ta = 0, Tm ≠ 0**.

Đặt A = [4(KfMa)² + 3(KfsTa)²]^½, B = [4(KfMm)² + 3(KfsTm)²]^½:

| Tiêu chí | Hệ số an toàn n | Đường kính d |
|---|---|---|
| **DE-Goodman** (Eq.7–7, 7–8) | 1/n = 16/(πd³)·(A/Se + B/Sut) | d = [16n/π·(A/Se + B/Sut)]^(1/3) |
| DE-Gerber (Eq.7–9, 7–10) | 1/n = 8A/(πd³Se)·{1 + [1 + (2BSe/(ASut))²]^½} | d = (8nA/(πSe)·{1 + [1 + (2BSe/(ASut))²]^½})^(1/3) |
| DE-ASME elip (Eq.7–11, 7–12) | 1/n = 16/(πd³)·[4(KfMa/Se)² + 3(KfsTa/Se)² + 4(KfMm/Sy)² + 3(KfsTm/Sy)²]^½ | tương tự, lũy thừa 1/3 |
| DE-Soderberg (Eq.7–13, 7–14) | 1/n = 16/(πd³)·(A/Se + B/Sy) | d = [16n/π·(A/Se + B/Sy)]^(1/3) |

- **Mặc định cho skill: DE-Goodman** (thiên an toàn, đơn giản); Gerber/ASME sát thực nghiệm hơn – dùng khi cần tối ưu.
- Se tính theo E02 §2 với kb theo d (vòng đầu giả định kb ≈ 0,9 rồi lặp lại khi đã có d).
- **Kiểm chảy (bắt buộc)** – Eq.(7–15), (7–16): σ′max = {[32Kf(Mm + Ma)/(πd³)]² + 3[16Kfs(Tm + Ta)/(πd³)]²}^½; **ny = Sy/σ′max**. Tiêu chí Goodman không tự bảo vệ chống chảy.
- Mặt cắt cần kiểm: nơi mômen lớn **và** có tập trung ứng suất (vai trục, rãnh then, rãnh vòng chặn, lỗ ngang). Mặt cắt có mômen lớn nhất chưa chắc là mặt cắt nguy hiểm nhất.

**Kiểm bằng script** (Shigley Ex.7–1, đơn vị Mỹ dùng nhất quán): `shaft_n("goodman", 1.1, 29300, 105000, 82000, 1.58, 1.37, 1260, 0, 0, 1100)` → n = 1,63 (sách 1,63); Gerber 1,86 (1,87); ASME 1,87 (1,88); Soderberg 1,56 (1,56); ny = 4,50 (4,50). Sai khác ≤ 0,01 do làm tròn trong sách.

CLI (SI: N·mm, MPa, mm): `python scripts/design_calc.py shaft_d goodman 1,5 <Se> <Sut> <Sy> <Kf> <Kfs> <Ma> <Mm> <Ta> <Tm>` → d tối thiểu; `shaft_n …` với d thay cho n → n và ny.

## 5. Độ võng và góc xoay (Shigley 7–5)
Giới hạn điển hình – Table 7–2 (quy đổi mm/mô-đun do bộ này tính từ giá trị inch, P = bước răng đường kính, m = 25,4/P):

| Vị trí | Giới hạn |
|---|---|
| Góc xoay tại ổ côn | 0,0005–0,0012 rad |
| Ổ đũa trụ | 0,0008–0,0012 rad |
| Ổ bi đỡ (rãnh sâu) | 0,001–0,003 rad |
| Ổ bi tự lựa / ổ cầu | 0,026–0,052 rad |
| Bánh răng trụ răng thẳng không vát đỉnh (góc xoay tương đối) | < 0,0005 rad |
| Độ võng ngang tại bánh răng, P < 10 (m > 2,54) | 0,010 in ≈ 0,25 mm |
| P = 11–19 (m ≈ 1,3–2,3) | 0,005 in ≈ 0,13 mm |
| P = 20–50 (m ≈ 0,5–1,27) | 0,003 in ≈ 0,08 mm |

- Ưu tiên số liệu của hãng ổ/bánh răng khi có. Góc xoay ổ ảnh hưởng tuổi thọ ổ; độ võng tại bánh răng ảnh hưởng vết tiếp xúc (A10 Bảng 7.13).
- Nếu vượt giới hạn, đường kính mới (I ∝ d⁴) – Eq.(7–17), (7–18): **d_mới = d_cũ·|nd·y_cũ/y_cp|^(1/4)**; với góc xoay thay y bằng dy/dx.
- Góc xoắn trục bậc: θ = Σ Ti·li/(Gi·Ji) (Eq.7–19); thực nghiệm cho θ thực lớn hơn tính toán – coi là ước lượng. Độ cứng xoắn: 1/k = Σ 1/ki (Eq.7–21).
- Tính võng trục bậc: phần mềm (Inventor *Shaft Generator*, SolidWorks Simulation dạng dầm) hoặc tích phân số; kết quả chỉ tin cậy khi mô hình gối đỡ đúng vị trí tâm ổ.

## 6. Tốc độ tới hạn (Shigley 7–6)
- Trục tiết diện đều gối tựa đơn: ω1 = (π/l)²·(EI/m)^½ = (π/l)²·(gEI/(Aγ))^½ (Eq.7–22), m = khối lượng trên đơn vị dài.
- Trục mang các khối lượng tập trung – **Rayleigh**: ω1 ≈ [g·Σ wi·yi / Σ wi·yi²]^½ (Eq.7–23), wi = trọng lượng, yi = độ võng tĩnh tại vị trí i do toàn bộ tải trọng lượng (ước lượng hơi cao hơn thực).
- **Yêu cầu: tốc độ tới hạn thứ nhất ít nhất gấp 2 lần tốc độ làm việc** (Shigley tr.375–376).

## 7. Then bằng và vít định vị (Shigley 7–7)
- Lực trên then F = 2T/d. **Cắt**: τ = F/(b·l) ≤ Ssy/n với Ssy = 0,577Sy; **dập** (nửa chiều cao then): σ = F/(l·h/2) ≤ Sy/n (dùng Sy của vật liệu yếu hơn giữa then, trục, moay-ơ). Kích thước b × h theo d: **D03 / A07**.
- Kiểm bằng script (Shigley Ex.7–6): T = 4200 lbf·in, d = 1,4375 in, then vuông 3/8 in, Sy = 54 kpsi, n = 1,5 → l_cắt = 0,75 in, l_dập = 0,87 in (khớp sách). CLI: `python scripts/design_calc.py key <T N·mm> <d> <b> <h> <Sy> <n>`.
- Chiều dài then **không vượt chiều dài moay-ơ và thường ≤ khoảng 1,5d** (tránh xoắn lệch theo góc xoắn trục). Tải lớn: dùng 2 then lệch 90° (Shigley) – hoặc then hoa.
- **Không chọn hệ số an toàn then quá lớn**: khi quá tải, then nên hỏng trước các chi tiết đắt tiền. Thép then thường là thép các-bon thấp cán/kéo nguội (Shigley dùng UNS G10180, Sy = 54 kpsi ≈ 370 MPa trong Ex.7–6).
- Vít định vị: chiều dài khoảng ½ đường kính trục – đây cũng là quy tắc thô cho chiều dày hướng kính của moay-ơ/vòng kẹp [Shigley 7–7]; hệ số an toàn 1,5–2 tải tĩnh, 4–8 tải động [Shigley 7–7]. Chỉ dùng cho mômen nhỏ.

## 8. Ghi bản vẽ trục (liên kết nhóm C và A)
- Ghi **bán kính góc lượn** vai trục là kích thước chức năng; nhỏ hơn bán kính/vát mép của ổ lắp (D06) nhưng càng lớn càng tốt.
- Ngõng lắp ổ: miền dung sai theo **A06**; dung sai độ trụ/độ đảo theo yêu cầu của ổ trong **A06**, trị số theo cấp ở **B02**; nhám B03.
- Rãnh then: kích thước và dung sai theo **A07/D03**; ghi dung sai đối xứng rãnh then so với đường tâm (B01).
- Tâm hai ngõng ổ là **chuẩn chung A–B** cho các dung sai đảo (C08).

## 9. Áp dụng phần mềm
- **Inventor 2021**: *Design Accelerator → Shaft Generator* dựng trục bậc, rãnh then, rãnh vòng chặn, gán gối; tab *Calculation* cho mômen, độ võng, góc xoay, tốc độ tới hạn. Đối chiếu kết quả bền với §4 (Inventor dùng phương pháp riêng, cần kiểm hệ số an toàn theo DE-Goodman).
- **SolidWorks 2024**: dựng bằng Revolve; kiểm tĩnh/mỏi bằng Simulation (mô hình dầm hoặc khối), rãnh then theo Toolbox; nhập Kf thủ công khi dùng mô hình dầm.
- Ghi kết quả tính (d, n, ny, y, θ, ωc/ω) vào thuyết minh; skill không tự chọn đường kính khi chưa có tải trọng thực.
