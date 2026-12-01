---
id: E07
title: Tính bền bánh răng trụ răng thẳng theo AGMA (Shigley Ch.14) – Lewis sơ bộ, ứng suất uốn chân răng, ứng suất tiếp xúc, hệ số Ko Kv Ks KH KB, độ bền St Sc, YN ZN CH KR, hệ số an toàn SF SH
nhom: E – Nguyên lý thiết kế
tieu_chuan: Không phải tiêu chuẩn Việt Nam – phương pháp ANSI/AGMA 2001-D04 (đơn vị Mỹ) và 2101-D04 (SI) như trình bày trong Shigley 10th ed. Chương 14. Cấp chính xác/dung sai theo TCVN: A10
nguon:
  - "Shigley 10th ed., mục 14–1…14–18 (tr.726–762): Eq.(14–6)…(14–43); Table 14–2 (tr.730), 14–3 (tr.740), 14–4 (tr.741), 14–6 (tr.743), 14–8 (tr.749), 14–9 (tr.752), 14–10 (tr.756); Fig.14–2, 14–5, 14–14, 14–15 (tr.739–755), Fig.14–17/14–18 (tr.758–759); Ex.14–4"
  - "Script: scripts/design_calc.py (hàm kv_agma, st_through, sc_through, kr_agma, ch_agma, zi_spur, gear_agma, gear_si) – kiểm bằng Ex.14–4"
phien_ban: 2026-12 (Đợt 3)
trang_thai: verified
tu_khoa: [bánh răng, tính bền, AGMA, Lewis, uốn chân răng, tiếp xúc, tróc rỗ, pitting, hệ số động Kv, Qv, hệ số tải Ko, phân bố tải KH Km, hệ số hình dạng J YJ, hệ số I ZI, ZE Cp, St, Sc, YN, ZN, CH, KR, SF, SH, mô-đun, bề rộng vành răng]
---

# E07 – Tính bền bánh răng trụ răng thẳng (AGMA theo Shigley Ch.14)

> Dung sai, cấp chính xác, độ hở cạnh răng theo TCVN: **A10**. Biểu diễn: **C07**. Đây là phương pháp AGMA (Mỹ); khi hồ sơ yêu cầu tính theo TCVN/ISO 6336 thì dùng tài liệu tương ứng – bộ này chưa có ISO 6336 ⚠️.
> Ký hiệu: đơn vị Mỹ (SI) – Km (KH), J (YJ), I (ZI), Cp (ZE), Cf (ZR), KT (Yθ), KR (YZ), CH (ZW); F (b) bề rộng vành; m mô-đun; d1 đường kính vòng chia bánh nhỏ.

## 1. Sơ bộ theo Lewis (SI) – Eq.(14–6), (14–8)
- σ = Kv·Wt/(b·m·Y), Y – hệ số dạng răng Lewis (Table 14–2, α = 20°, răng chiều cao đủ):

| z | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 | 22 | 24 | 26 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Y | 0,245 | 0,261 | 0,277 | 0,290 | 0,296 | 0,303 | 0,309 | 0,314 | 0,322 | 0,328 | 0,331 | 0,337 | 0,346 |

| z | 28 | 30 | 34 | 38 | 43 | 50 | 60 | 75 | 100 | 150 | 300 | 400 | Thanh răng |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Y | 0,353 | 0,359 | 0,371 | 0,384 | 0,397 | 0,409 | 0,422 | 0,435 | 0,447 | 0,460 | 0,472 | 0,480 | 0,485 |

- Kv (V m/s): gang, biên dạng đúc (3,05 + V)/3,05; cắt/phay (6,1 + V)/6,1; phay lăn/xọc (3,56 + √V)/3,56; cà/mài (5,56 + √V)/5,56.
- **Bề rộng vành răng trụ răng thẳng: 3p ≤ b ≤ 5p** (p = π·m bước vòng chia) – khuyến nghị chung của Shigley (tr.731).

## 2. Ứng suất theo AGMA (SI) – Eq.(14–15), (14–16)
- **Uốn**: σ = Wt·Ko·Kv·Ks·(1/(b·mt))·(KH·KB/YJ).
- **Tiếp xúc**: σc = ZE·[Wt·Ko·Kv·Ks·KH·ZR/(dw1·b·ZI)]^½.
- Wt = lực vòng (N) = 2T/d hoặc P/V; V = π·d·n/60000 (m/s, d mm).

## 3. Các hệ số
**Ko – hệ số quá tải** (Fig.14–17):

| Nguồn động lực \ Máy công tác | Đều | Va đập vừa | Va đập mạnh |
|---|---|---|---|
| Đều | 1,00 | 1,25 | 1,75 |
| Va đập nhẹ | 1,25 | 1,50 | 2,00 |
| Va đập vừa | 1,50 | 1,75 | 2,25 |

**Kv – hệ số động** (Eq.14–27, 14–28): Kv = [(A + √(200V))/A]^B (V m/s); B = 0,25·(12 − Qv)^(2/3); A = 50 + 56(1 − B). Qv = số cấp chất lượng AGMA (lớn = chính xác: 3–7 thương mại, 8–12 chính xác). Tốc độ vòng tối đa: (Vt)max = [A + (Qv − 3)]²/200 m/s (Eq.14–29). **Không có quy đổi được kiểm chứng giữa Qv (AGMA) và cấp chính xác TCVN 1067-84 (A10)** ⚠️ – không tự quy đổi.

**Ks – hệ số kích thước**: AGMA đề nghị Ks = 1 khi không có ảnh hưởng kích thước bất lợi (Shigley 14–10 có công thức tùy chọn theo đơn vị Mỹ; script dùng Ks = 1).

**KH (Km) – phân bố tải** (Eq.14–30…14–35, áp dụng khi b/d1 ≤ 2, bánh răng đặt giữa hai ổ, b ≤ 40 in, tiếp xúc toàn chiều rộng):
KH = 1 + Cmc·(Cpf·Cpm + Cma·Ce); Cmc = 1 (răng không sửa đỉnh dọc), 0,8 (có sửa – crowned);
Cpf (F = b tính bằng **inch**): F ≤ 1: F/(10d) − 0,025; 1 < F ≤ 17: F/(10d) − 0,0375 + 0,0125F; 17 < F ≤ 40: F/(10d) − 0,1109 + 0,0207F − 0,000228F² (nếu F/(10d) < 0,05 lấy 0,05);
Cpm = 1 khi bánh nhỏ đặt giữa ổ với S1/S < 0,175; 1,1 khi S1/S ≥ 0,175 (S khoảng cách ổ, S1 độ lệch bánh răng khỏi giữa nhịp);
Cma = A + B·F + C·F² (F inch) – Table 14–9: truyền động hở 0,247 / 0,0167 / −0,765·10⁻⁴; hộp giảm tốc thương mại 0,127 / 0,0158 / −0,930·10⁻⁴; hộp chính xác 0,0675 / 0,0128 / −0,926·10⁻⁴; hộp siêu chính xác 0,00360 / 0,0102 / −0,822·10⁻⁴;
Ce = 0,8 khi điều chỉnh lúc lắp hoặc rà khít; 1 các trường hợp khác.

**KB – độ dày vành**: mB = tR/ht; KB = 1,6·ln(2,242/mB) khi mB < 1,2; KB = 1 khi mB ≥ 1,2 (Eq.14–39, 14–40).

**YJ (J) – hệ số hình học uốn**: tra đồ thị Shigley Fig.14–6 (răng thẳng α = 20°, chiều cao đủ), Fig.14–7/14–8 (răng nghiêng) hoặc AGMA 908-B89. **Bộ này không số hóa đồ thị J** – nhập J từ đồ thị/phần mềm. (Lưu ý: Y trong J không phải hệ số Lewis.)

**ZI (I) – hệ số hình học tiếp xúc** (Eq.14–23): bánh răng ngoài ZI = (cosφt·sinφt/(2mN))·mG/(mG + 1); bánh răng trong thay (mG + 1) bằng (mG − 1); mG = z2/z1 ≥ 1; răng thẳng mN = 1.

**ZE (Cp) – hệ số đàn hồi** (Table 14–8, √MPa, ν = 0,30):

| Bánh nhỏ \ Bánh lớn | Thép | Gang dẻo (malleable) | Gang cầu | Gang xám | Đồng thanh nhôm | Đồng thanh thiếc |
|---|---|---|---|---|---|---|
| Thép (2·10⁵ MPa) | **191** | 181 | 179 | 174 | 162 | 158 |
| Gang dẻo | 181 | 174 | 172 | 168 | 158 | 154 |
| Gang cầu | 179 | 172 | 170 | 166 | 156 | 152 |
| Gang xám | 174 | 168 | 166 | 163 | 154 | 149 |
| Đồng thanh nhôm | 162 | 158 | 156 | 154 | 145 | 141 |
| Đồng thanh thiếc | 158 | 154 | 152 | 149 | 141 | 137 |

**ZR (Cf)** = 1 khi không có ảnh hưởng bề mặt bất lợi (AGMA chưa chuẩn hóa).

## 4. Độ bền cho phép (10⁷ chu kỳ, độ tin cậy 0,99, tải một chiều)
- **Thép tôi thể tích** (Fig.14–2, 14–5, HB = độ cứng Brinell):
  - St = 0,533HB + 88,3 MPa (cấp 1); 0,703HB + 113 MPa (cấp 2).
  - Sc = 2,22HB + 200 MPa (cấp 1); 2,41HB + 237 MPa (cấp 2).
- Thép thấm nitơ tôi thể tích (4140, 4340 – Fig.14–3): St = 0,568HB + 83,8 (cấp 1), 0,749HB + 110 (cấp 2), HB lõi.
- Thép thấm các-bon và tôi (Table 14–3, 14–6, đổi từ psi; 1 kpsi = 6,895 MPa): St = 55 kpsi ≈ 379 MPa (cấp 1), 65 hoặc 70 kpsi ≈ 448/483 MPa (cấp 2), 75 kpsi ≈ 517 MPa (cấp 3); Sc = 180 kpsi ≈ 1241 MPa (cấp 1), 225 kpsi ≈ 1551 MPa (cấp 2), 275 kpsi ≈ 1896 MPa (cấp 3).
- Tôi cao tần/ngọn lửa kiểu A (Table 14–3): St = 45 kpsi ≈ 310 MPa (cấp 1), 55 kpsi ≈ 379 MPa (cấp 2); kiểu B: 22 kpsi ≈ 152 MPa. Sc (Table 14–6) 50 HRC: 170/190 kpsi ≈ 1172/1310 MPa; 54 HRC: 175/195 kpsi ≈ 1207/1345 MPa.
- Gang/đồng thanh (Table 14–4, St): gang xám ASTM A48 class 20: 5 kpsi ≈ 34 MPa; class 30 (174 HB): 8,5 kpsi ≈ 59 MPa; class 40 (201 HB): 13 kpsi ≈ 90 MPa; đồng thanh đúc khuôn cát (Sut ≥ 40 kpsi): 5,7 kpsi ≈ 39 MPa.
- Cấp vật liệu (grade 1/2/3) gắn với yêu cầu kiểm soát luyện kim theo AGMA 2001 – không có tương đương trực tiếp trong TCVN; nếu không kiểm soát được, dùng **cấp 1**.

**Hiệu chỉnh** (Eq.14–17, 14–18): σall = St·YN/(SF·Yθ·YZ); σc,all = Sc·ZN·ZW/(SH·Yθ·YZ).
- **YN, ZN** – hệ số chu kỳ (Fig.14–14, 14–15), bằng 1 tại 10⁷ chu kỳ:
  - N > 10⁷: **YN = 1,3558·N^−0,0178** (biên trên) đến 1,6831·N^−0,0323 (biên dưới); **ZN = 1,4488·N^−0,023** (Shigley Ex.14–4 dùng các biểu thức in đậm).
  - N < 10⁷ (khoảng 10³…3·10⁶, tùy vật liệu): YN = 9,4518N^−0,148 (400 HB); 6,1514N^−0,1192 (thấm C); 4,9404N^−0,1045 (250 HB); 3,517N^−0,0817 (thấm N); 2,3194N^−0,0538 (160 HB). ZN = 2,466N^−0,056; thấm N: 1,249N^−0,0138.
  - Bánh lớn chịu N2 = N1/mG chu kỳ.
- **YZ (KR)** – độ tin cậy (Table 14–10): 0,9999 → 1,50; 0,999 → 1,25; 0,99 → 1,00; 0,90 → 0,85; 0,50 → 0,70. Trung gian: KR = 0,658 − 0,0759·ln(1 − R) (0,5 < R < 0,99); 0,50 − 0,109·ln(1 − R) (0,99 ≤ R ≤ 0,9999) (Eq.14–38).
- **Yθ (KT)** = 1 khi nhiệt độ dầu/phôi đến 120 °C.
- **ZW (CH)** – tỷ số độ cứng, **chỉ áp dụng cho bánh lớn** (bánh nhỏ CH = 1): CH = 1 + A′(mG − 1); A′ = 8,98·10⁻³·(HBP/HBG) − 8,29·10⁻³ với 1,2 ≤ HBP/HBG ≤ 1,7; A′ = 0 khi < 1,2; A′ = 0,00698 khi > 1,7 (Eq.14–36). Bánh nhỏ tôi bề mặt ≥ 48 HRC ăn khớp bánh lớn tôi thể tích: Eq.(14–37), Fig.14–13.

## 5. Hệ số an toàn (Eq.14–41…14–43)
- **SF = [St·YN/(Yθ·YZ)]/σ** (uốn, tỷ lệ bậc nhất với tải).
- **SH = [Sc·ZN·ZW/(Yθ·YZ)]/σc** (tiếp xúc, tỷ lệ với căn bậc hai của tải).
- **So sánh nguy cơ: so SF với SH²** (răng có sửa đỉnh dọc: SH³). Giá trị nhỏ hơn cho biết dạng hỏng chi phối.
- Ko đã tính quá tải dự báo được; SF, SH dành cho yếu tố không định lượng được. Giá trị SF, SH yêu cầu theo quy định của cơ quan/ngành – bộ này không ấn định.
- Bánh răng chịu tải đảo chiều (bánh răng trung gian): AGMA khuyến nghị dùng 70 % trị số St (Shigley tr.743, 757).

## 6. Kiểm bằng script
Shigley Ex.14–4 (đơn vị Mỹ, truyền đúng các hệ số của sách: Wt = 164,8 lbf; m = 1/Pd = 0,1 in; b = 1,5 in; d1 = 1,7 in; J = 0,30/0,40; Kv = 1,377; Ks = 1,043/1,052; KH = 1,22; ZE = 2300; HB 240/200; N = 10⁸; R = 0,90):

| Đại lượng | Script | Sách |
|---|---|---|
| σ bánh nhỏ / lớn (psi) | 6417 / 4854 | 6417 / 4854 ✓ |
| SF bánh nhỏ / lớn | 5,62 / 6,82 | 5,62 / 6,82 ✓ |
| σc bánh nhỏ / lớn (psi) | 70 331 / 70 633 | 70 360 / 70 660 (làm tròn I = 0,121) ✓ |
| SH bánh nhỏ / lớn | 1,69 / 1,52 | 1,69 / 1,52 ✓ |
| CH; ZI | 1,005; 0,121 | 1,005; 0,121 ✓ |

CLI SI (thép–thép tôi thể tích cấp 1, Ks = 1, KB = 1, ZE = 191):
`python scripts/design_calc.py gear <P_kW> <n1> <m> <b> <z1> <z2> <J1> <J2> <Qv> <HB1> <HB2> <KH> [Ko] [N1] [R]`. Với N2 < 10⁷ script báo lỗi – khi đó gọi `gear_agma` với YN, ZN tự chọn theo §4.

## 7. Lưu ý thiết kế và bản vẽ
- Bánh nhỏ nên cứng hơn bánh lớn (HBP/HBG khoảng 1,2–1,7 tạo CH > 1 cho bánh lớn) – để bền bề mặt đồng đều vì bánh nhỏ chịu nhiều chu kỳ hơn (Shigley 14–12).
- Độ võng trục tại bánh răng và góc xoay tương đối: E03 §5; ảnh hưởng trực tiếp KH và vết tiếp xúc (A10).
- Bảng thông số bánh răng trên bản vẽ (m, z, α, x, cấp chính xác, W, độ cứng, …): **C07/A10**. Ghi độ cứng mặt răng/lõi và phương pháp nhiệt luyện trong yêu cầu kỹ thuật.
- Inventor 2021: *Design Accelerator → Spur Gears* (tính theo ISO 6336, DIN 3990, ANSI/AGMA 2001 – chọn phương pháp trong hộp thoại [KN]); SolidWorks 2024: Toolbox Gears chỉ dựng hình, tính bền làm tay theo file này hoặc phần mềm chuyên dụng.
