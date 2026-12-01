---
id: E04
title: Mối ghép bu lông – cấp bền, lực xiết ban đầu, mômen xiết, độ cứng bu lông/chi tiết ghép, hệ số an toàn chảy/tách mối ghép/mỏi, mối ghép chịu cắt
nhom: E – Nguyên lý thiết kế
tieu_chuan: Không phải tiêu chuẩn – phương pháp theo Shigley (10th ed.) Chương 8; cấp bền hệ mét theo ISO (Shigley Table 8–11)
nguon:
  - "Shigley 10th ed., mục 8–4…8–12 (tr.418–447): Eq.(8–15)…(8–54); Table 8–7 (tr.418), 8–8 (tr.422), 8–11 (tr.427), 8–15 (tr.431), 8–16 (tr.436), 8–17 (tr.437)"
  - "MISUMI Technical Data (Key Standard.pdf) tr.616 – trích JIS B 1051:2014 cơ tính bu lông; tr.617 – mômen xiết tối đa vít lục giác chìm 10.9/12.9"
  - "Script: scripts/design_calc.py (hàm bolt)"
phien_ban: 2026-12 (Đợt 3)
trang_thai: verified
tu_khoa: [bu lông, vít, mối ghép ren, cấp bền 8.8, 10.9, 12.9, lực xiết ban đầu, preload, mômen xiết, hệ số K, độ cứng bu lông kb, độ cứng chi tiết km, hệ số C, tách mối ghép, mỏi bu lông, gioăng, mối ghép chịu cắt]
---

# E04 – Mối ghép bu lông (Shigley Ch.8)

> Kích thước bu lông, đai ốc, vòng đệm, lỗ: **D01, D02**. Biểu diễn trên bản vẽ: **C05**. Dung sai ren: **A09**. File này chỉ phần **tính bền**.

## 1. Cấp bền bu lông thép hệ mét (Shigley Table 8–11, theo ISO)
| Cấp bền | Phạm vi cỡ | Sp – bền thử (MPa) | Sut min (MPa) | Sy min (MPa) | Vật liệu |
|---|---|---|---|---|---|
| 4.6 | M5–M36 | 225 | 400 | 240 | Thép C thấp/trung bình |
| 4.8 | M1.6–M16 | 310 | 420 | 340 | Thép C thấp/trung bình |
| 5.8 | M5–M24 | 380 | 520 | 420 | Thép C thấp/trung bình |
| 8.8 | M16–M36 | 600 | 830 | 660 | Thép C trung bình, tôi + ram |
| 9.8 | M1.6–M16 | 650 | 900 | 720 | Thép C trung bình, tôi + ram |
| 10.9 | M5–M36 | 830 | 1040 | 940 | Thép mactenxit C thấp, tôi + ram |
| 12.9 | M1.6–M36 | 970 | 1220 | 1100 | Thép hợp kim, tôi + ram |

- Trị số tối thiểu: 99 % bu lông vượt. **Đai ốc chọn cùng cấp với bu lông** (Shigley 8–6).
- Shigley ghi phạm vi cỡ 8.8 là M16–M36. **Cấp 8.8 với d ≤ 16 mm** theo JIS B 1051:2014 (MISUMI tr.616): Rm min 800 MPa, Rp0,2 min 640 MPa, Sp 580 MPa (d > 16 mm: 830 / 660 / 600 – trùng Shigley). JIS B 1051 cũng cho cấp 5.6 (Sp 280, Rm 500, ReL 300 MPa) và 6.8 (Sp 440, Rm 600 MPa). Script dùng mã cấp `8.8` cho d > 16 và tự chuyển sang trị số d ≤ 16 khi d ≤ 16.
- Vật liệu khác: Sp ≈ 0,85Sy (Shigley 8–8). **Không dùng vật liệu mềm cho chi tiết ren chịu lực.**
- Diện tích chịu kéo At: cột `At_shigley` trong `data/metric_thread.csv` (D01); công thức At = (π/4)·[(dr + dp)/2]², dr = d − 1,226869P, dp = d − 0,649519P.

## 2. Lực xiết ban đầu và mômen xiết
- **Fi = 0,75·Fp** – mối ghép tháo được, bu lông dùng lại; **Fi = 0,90·Fp** – mối ghép cố định; Fp = At·Sp (Eq.8–31, 8–32).
- **T = K·Fi·d** (Eq.8–27). Hệ số K – Table 8–15 (Bowman Distribution):

| Tình trạng bu lông | K |
|---|---|
| Không mạ, nhuộm đen | 0,30 |
| Mạ kẽm | 0,20 |
| Có bôi trơn | 0,18 |
| Mạ cađimi | 0,16 |
| Dùng chất chống kẹt Bowman Anti-Seize | 0,12 |
| Dùng đai ốc Bowman-Grip | 0,09 |

- Không rõ tình trạng: **K = 0,2** (Shigley). Hệ số ma sát trung bình ren và mặt tì ≈ 0,15 cho K ≈ 0,20 với mọi cỡ, ren bước lớn hay bước nhỏ.
- Phân tán thực nghiệm lực xiết khi xiết bằng cờ lê lực khá lớn (Blake & Kurtz, Shigley 8–8): cần kiểm theo cả lực xiết thấp nhất (tách mối ghép) và cao nhất (chảy).

## 2a. Mômen xiết vít lục giác chìm cấp 10.9/12.9 ren bước lớn (MISUMI tr.617, theo JIS B 1051-2000)
Tf max = K·F·d, F = lực dọc cho phép lớn nhất ≈ 0,7 × tải chảy (tải chảy = giới hạn chảy × diện tích chịu kéo). K = 0,17: bôi dầu, chi tiết kẹp và ren trong SS400; K = 0,25: mạ kẽm điện phân, chi tiết kẹp SS400, ren trong SCM (ren trong SS400 thì K = 0,35).

| Ren | As (mm²) | F max 10.9 / 12.9 (N) | Tf max K = 0,17 (N·m) 10.9 / 12.9 | Tf max K = 0,25 (N·m) 10.9 / 12.9 |
|---|---|---|---|---|
| M3 | 5,03 | 3 300 / 3 870 | 1,68 / 1,97 | 2,47 / 2,90 |
| M4 | 8,78 | 5 750 / 6 750 | 3,91 / 4,59 | 5,75 / 6,75 |
| M5 | 14,2 | 9 300 / 10 900 | 7,91 / 9,28 | 11,6 / 13,6 |
| M6 | 20,1 | 13 200 / 15 400 | 13,4 / 15,8 | 19,8 / 23,2 |
| M8 | 36,6 | 24 000 / 28 100 | 32,6 / 38,3 | 48 / 56,3 |
| M10 | 58,0 | 38 000 / 44 600 | 64,6 / 75,8 | 95 / 111 |
| M12 | 84,3 | 55 200 / 64 800 | 113 / 132 | 166 / 194 |
| M14 | 115 | 75 300 / 88 400 | 179 / 210 | 264 / 309 |
| M16 | 157 | 103 000 / 121 000 | 280 / 328 | 411 / 483 |
| M18 | 192 | 126 000 / 148 000 | 385 / 452 | 566 / 664 |
| M20 | 245 | 161 000 / 188 000 | 546 / 640 | 803 / 942 |
| M22 | 303 | 199 000 / 233 000 | 742 / 871 | 1 090 / 1 280 |
| M24 | 353 | 231 000 / 271 000 | 944 / 1 110 | 1 390 / 1 630 |
| M27 | 459 | 301 000 / 353 000 | 1 380 / 1 620 | 2 030 / 2 380 |
| M30 | 561 | 368 000 / 431 000 | 1 870 / 2 200 | 2 760 / 3 230 |

- **Mômen xiết khuyến nghị Tf = hệ số dụng cụ × Tf max**: xiết tay 0,65; súng vặn/máy vặn 0,75; cờ lê lực hoặc cờ lê giới hạn lực 0,85; cờ lê lực (loại chính xác) 0,9 (MISUMI tr.617). Đây là trị số tham khảo – MISUMI dẫn JIS B 1083, 1084 để xác định chính xác.
- Trị số MISUMI dựa trên F ≈ 0,7 tải chảy, thấp hơn Fi = 0,75…0,90Fp của Shigley §2 – hai phương pháp khác nhau; chọn **một** phương pháp và ghi rõ trong thuyết minh.

## 3. Độ cứng
- **Bu lông** (Eq.8–17): kb = Ad·At·E / (Ad·lt + At·ld); Ad = πd²/4, ld = chiều dài thân trơn trong vùng kẹp, lt = l − ld.
- **Chiều dài kẹp l** (Table 8–7): bu lông + đai ốc: l = tổng chiều dày các chi tiết và vòng đệm bị kẹp; vít cấy vào lỗ ren chi tiết dày t2: l = h + t2/2 khi t2 < d, l = h + d/2 khi t2 ≥ d (h = chiều dày chi tiết trên + đệm).
- **Chiều dài ren LT của bu lông hệ mét** (Table 8–7): LT = 2d + 6 mm (L ≤ 125 mm, d ≤ 48 mm); 2d + 12 mm (125 < L ≤ 200); 2d + 25 mm (L > 200). Chiều dài bu lông: L > l + H (H = chiều cao đai ốc); vít cấy L > h + 1,5d.
- **Chi tiết ghép** cùng vật liệu, mặt tì đầu bu lông dw = 1,5d, góc nón 30° (Eq.8–22):
  km = 0,5774·π·E·d / {2·ln[5·(0,5774l + 0,5d)/(0,5774l + 2,5d)]}.
  Chi tiết khác vật liệu: tính từng nón cụt theo Eq.(8–20) rồi 1/km = Σ1/ki (Eq.8–18). Có gioăng mềm: km ≈ độ cứng gioăng.
  Dạng hàm mũ (Wileman, Eq.8–23, cùng vật liệu): km/(E·d) = A·exp(B·d/l) – Table 8–8: thép A = 0,78715, B = 0,62873 (E = 207 GPa); nhôm 0,79670/0,63816 (71 GPa); đồng 0,79568/0,63553 (119 GPa); gang xám 0,77871/0,61616 (100 GPa).
- **Hệ số độ cứng mối ghép C = kb/(kb + km)**. Thường kb < km nên C < 0,5: bu lông chỉ nhận phần nhỏ của tải ngoài (Shigley Ex.8–3: C = 0,32; ví dụ §7: C = 0,19).

## 4. Mối ghép chịu kéo – tải ngoài P trên mỗi bu lông
- Lực trong bu lông Fb = C·P + Fi; lực trên chi tiết ghép Fm = (1 − C)·P − Fi (chỉ đúng khi Fm < 0, tức còn ép) – Eq.(8–24), (8–25).
- **Hệ số an toàn chảy (theo bền thử)**: np = Sp·At / (C·P + Fi) – Eq.(8–28). Vì Fi thường ≈ 0,75–0,9Fp nên np chỉ hơi lớn hơn 1 – đây là bình thường.
- **Hệ số tải**: nL = (Sp·At − Fi)/(C·P) – Eq.(8–29).
- **Hệ số chống tách mối ghép**: n0 = Fi / [P·(1 − C)] – Eq.(8–30). Phải > 1 với lực xiết nhỏ nhất có thể xảy ra.
- **Gioăng kín toàn mặt**: áp suất gioăng p = N·[Fi − nP(1 − C)]/Ag (Eq.8–33); bước bu lông trên vòng tròn Db: **3 ≤ π·Db/(N·d) ≤ 6** (Eq.8–34) để áp suất gioăng đều.

## 5. Mỏi bu lông
- Hệ số tập trung ứng suất ren Kf – Table 8–16: cấp 3.6–5.8: ren cán 2,2; ren cắt 2,8; góc lượn dưới đầu 2,1. Cấp 6.6–10.9: ren cán 3,0; ren cắt 3,8; góc lượn 2,3.
- **Giới hạn mỏi đã hiệu chỉnh đầy đủ (gồm Kf) cho ren cán** – Table 8–17: 8.8 (M16–M36) **129 MPa**; 9.8 (M1.6–M16) **140 MPa**; 10.9 (M5–M36) **162 MPa**; 12.9 (M1.6–M36) **190 MPa**. Dùng các trị số này thì **không nhân Kf vào ứng suất nữa**. Ren cắt: tính theo E02 (giới hạn mỏi thấp hơn đáng kể).
- Tải dao động 0 → P (bình chịu áp…): σa = C·P/(2At), σm = σa + Fi/At (Eq.8–39…8–41).
- **Goodman**: nf = Se·(Sut − σi)/[Sut·σa + Se·(σm − σi)] (Eq.8–38); dạng gọn khi 0 → P: **nf = 2Se·(Sut·At − Fi) / [C·P·(Sut + Se)]** (Eq.8–48). Gerber, ASME-elip: Eq.(8–46), (8–47).
- Lực xiết ban đầu cao là biện pháp chính chống mỏi (giữ σa nhỏ qua hệ số C) – không nới lỏng để "giảm tải bu lông".

## 6. Mối ghép chịu cắt (Shigley 8–12)
- Mối ghép bu lông xiết chặt truyền lực cắt bằng **ma sát** giữa các mặt kẹp; khi mất lực xiết, bu lông chịu cắt và dập. Phân tích bảo thủ (giả định mất lực xiết) gồm: dập thân bu lông, dập lỗ chi tiết, cắt bu lông (phân biệt cắt qua phần ren hay thân trơn), cắt/xé mép chi tiết, chảy kéo tiết diện qua lỗ, khả năng chịu lực chi tiết.
- Cắt: τ = F/A (Eq.8–53, A = tổng diện tích tiết diện các bu lông); kéo đứt chi tiết: σ = F/A_net (Eq.8–54, A_net = diện tích thực trừ lỗ – chọn tổ hợp lỗ cho A nhỏ nhất).
- Chống xé mép: kết cấu thép đặt tâm lỗ cách mép **≥ 1,5d**; mối ghép bu lông thường lấy lớn hơn (Shigley tr.445). Bố trí lỗ cụ thể theo D02 (lỗ lắp) và kinh nghiệm cơ quan.
- Kết cấu liên quan an toàn con người (nồi hơi, cầu, nhà) phải theo quy phạm chuyên ngành, không chỉ theo Shigley.

## 7. Ví dụ chạy script (SI)
`python scripts/design_calc.py bolt 12 1,75 8.8 30 207000 207000 0,2 1 0 10000`
→ M12×1,75 cấp 8.8 (d ≤ 16 → Sp = 580 MPa theo JIS B 1051), kẹp thép 30 mm, ren suốt vùng kẹp (ld = 0), bu lông dùng lại, tải ngoài 10 kN/bu lông:
At = 84,27 mm²; Fp = 48,9 kN; Fi = 36,7 kN; T = 88 N·m; kb = 5,81·10⁵ N/mm; km = 2,50·10⁶ N/mm; C = 0,189; np = 1,27; nL = 6,5; n0 = 4,5. **nf không tính** vì Table 8–17 không có giới hạn mỏi cho 8.8 cỡ < M16 (script chỉ in nf khi có số liệu).
Tham số: `bolt <d> <P> <cấp> <l_kẹp> <E_bl> <E_ct> [K] [dùng lại 0/1] [ld] [P_ngoài]`; cấp: 4.6, 4.8, 5.6, 5.8, 6.8, 8.8, 9.8, 10.9, 12.9.

## 8. Ghi bản vẽ / thuyết minh
- Ghi **cấp bền** trong ký hiệu bu lông của bảng kê (vd. "Bu lông M12×40 – 8.8 – TCVN …", D02) và **mômen xiết** trong yêu cầu kỹ thuật bản vẽ lắp: "Xiết bu lông vị trí 5 đạt mômen 90 ± 9 N·m, theo thứ tự chéo" [KN cách ghi; trị số lấy từ tính toán §2 theo tình trạng bề mặt thực].
- Mối ghép chịu tải động: yêu cầu bu lông **ren cán**, ghi biện pháp chống tự tháo (vòng đệm vênh, keo khóa ren, đai ốc hãm – D02).
- Inventor 2021: *Design Accelerator → Bolted Connection* (chọn chi tiết ghép + tính bền); SolidWorks 2024: Toolbox (chọn chi tiết) và Simulation *Bolt connector* (khai báo lực xiết hoặc mômen + K). Kiểm lại np, n0, nf theo §4–5.
