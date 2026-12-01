---
id: E06
title: Ổ lăn – tuổi thọ, tải động định mức C10, độ tin cậy Weibull, tải tương đương (hướng kính + dọc trục), tải thay đổi, ổ côn, bôi trơn và bố trí lắp ổ
nhom: E – Nguyên lý thiết kế
tieu_chuan: Không phải tiêu chuẩn – phương pháp theo Shigley (10th ed.) Chương 11 (tương thích khái niệm L10/C với ISO 281 [KN]); số liệu ổ cụ thể theo catalog hãng (D06)
nguon:
  - "Shigley 10th ed., mục 11–3…11–12 (tr.566–599): Eq.(11–1)…(11–20); Table 11–1 (tr.572), 11–4 (tr.575), 11–5 (tr.576), 11–6 (tr.601); Ex.11–1, 11–3, 11–4"
  - "Script: scripts/design_calc.py (hàm bearing, bearing_c10, bearing_fe) – kiểm bằng Ex.11–1, 11–3, 11–4"
phien_ban: 2026-12 (Đợt 3)
trang_thai: verified
tu_khoa: [ổ lăn, ổ bi, ổ đũa, ổ côn, tuổi thọ L10, tải động định mức C10, C0, độ tin cậy, Weibull, tải tương đương Fe, hệ số X Y, hệ số tải af, tải thay đổi, Palmgren-Miner, Timken, bôi trơn mỡ dầu, lắp ổ, DF DB DT]
---

# E06 – Chọn ổ lăn theo tuổi thọ (Shigley Ch.11)

> Kích thước, C, C0 của ổ bi đỡ: **D06** (`data/bearing_deep_groove.csv`). Lắp ghép ổ với trục/thân hộp, vai trục: **A06**. Biểu diễn: **C07**.

## 1. Quan hệ tải – tuổi thọ
- **F·L^(1/a) = hằng số** (Eq.11–1): **a = 3 ổ bi; a = 10/3 ổ đũa** (đũa trụ và đũa côn).
- C10 (tải động định mức cơ bản) = tải hướng kính làm 10 % số ổ hỏng tại tuổi thọ định mức của hãng (thường 10⁶ vòng; Timken dùng 90·10⁶ vòng – kiểm tra catalog trước khi dùng).
- Tuổi thọ ở R = 0,90: L10 = (C10/Fe)^a (triệu vòng, khi định mức 10⁶ vòng); giờ: L10h = L10·10⁶/(60n).
- Chọn ổ – Eq.(11–3): C10 = F_D·(L_D/L_R)^(1/a) = F_D·[ℓ_D·n_D·60/(ℓ_R·n_R·60)]^(1/a).

## 2. Độ tin cậy khác 0,90 (Weibull 3 tham số)
- x = L/L10; R = exp{−[(x − x0)/(θ − x0)]^b} (Eq.11–4) → x = x0 + (θ − x0)·[ln(1/R)]^(1/b) (Eq.11–8).
- **Tham số điển hình (Table 11–6)**: hãng 1 (định mức 90·10⁶ vòng): x0 = 0; θ = 4,48; b = 1,5. **Hãng 2 (định mức 10⁶ vòng): x0 = 0,02; θ = 4,459; b = 1,483** (bảng ổ trong Shigley dựa trên hãng 2). Dùng tham số do hãng ổ cung cấp nếu có.
- C10 yêu cầu – Eq.(11–9): **C10 = af·F_D·{x_D / [x0 + (θ − x0)·(ln(1/R_D))^(1/b)]}^(1/a)**, x_D = L_D/L_R. Dạng gần đúng R ≥ 0,90 (Eq.11–10): thay ln(1/R_D) bằng (1 − R_D).
- Trục có hai ổ: R = R_A·R_B (Shigley Eq.1–9) → mỗi ổ phải có độ tin cậy cao hơn R của cụm (Shigley: bắt đầu với R_A = R_B = √R, vd. R = 0,99 → mỗi ổ 0,995).

## 3. Hệ số tải af (Table 11–5) và tuổi thọ khuyến nghị (Table 11–4)
| Ứng dụng | af |
|---|---|
| Truyền động bánh răng chính xác | 1,0–1,1 |
| Truyền động bánh răng thương mại | 1,1–1,3 |
| Ổ có làm kín kém | 1,2 |
| Máy không va đập | 1,0–1,2 |
| Máy va đập nhẹ | 1,2–1,5 |
| Máy va đập trung bình | 1,5–3,0 |

| Loại máy | Tuổi thọ, nghìn giờ |
|---|---|
| Thiết bị, dụng cụ dùng không thường xuyên | đến 0,5 |
| Động cơ máy bay | 0,5–2 |
| Máy làm việc ngắn hạn/gián đoạn, dừng máy ít quan trọng | 4–8 |
| Máy làm việc gián đoạn, yêu cầu tin cậy cao | 8–14 |
| Máy làm 8 h/ngày, không tận dụng hết công suất | 14–20 |
| Máy làm 8 h/ngày, tận dụng hết | 20–30 |
| Máy làm liên tục 24 h | 50–60 |
| Máy làm liên tục 24 h, tin cậy đặc biệt quan trọng | 100–200 |

## 4. Tải tương đương – ổ bi đỡ chịu tải hướng kính + dọc trục (Eq.11–11, 11–12, Table 11–1)
**Fe = Xi·V·Fr + Yi·Fa**; V = 1 khi vòng trong quay, V = 1,2 khi vòng ngoài quay. i = 1 khi Fa/(V·Fr) ≤ e (X1 = 1, Y1 = 0 → Fe = V·Fr); i = 2 khi Fa/(V·Fr) > e (X2 = 0,56, Y2 theo bảng):

| Fa/C0 | 0,014* | 0,021 | 0,028 | 0,042 | 0,056 | 0,070 | 0,084 | 0,110 | 0,17 | 0,28 | 0,42 | 0,56 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e | 0,19 | 0,21 | 0,22 | 0,24 | 0,26 | 0,27 | 0,28 | 0,30 | 0,34 | 0,38 | 0,42 | 0,44 |
| Y2 | 2,30 | 2,15 | 1,99 | 1,85 | 1,71 | 1,63 | 1,55 | 1,45 | 1,31 | 1,15 | 1,04 | 1,00 |

\* Dùng 0,014 khi Fa/C0 < 0,014. Nội suy tuyến tính (cách làm của Shigley Ex.11–4). Shigley ghi đây là trị số đại diện – ưu tiên X, Y của catalog hãng.

## 5. Tải thay đổi theo chu kỳ (Eq.11–13…11–17)
- **Feq = [Σ fi·(afi·Fei)^a]^(1/a)**, fi = tỷ lệ số vòng quay chạy ở tải Fei; hoặc Feq = [Σ ni·ti·Fei^a / Σ ni·ti]^(1/a).
- Tải biến thiên liên tục theo góc quay: Feq = [(1/φ)∫F^a dθ]^(1/a), thường φ = 2π.
- Tích lũy hư hỏng Palmgren–Miner: Σ li/Li = 1 (Eq.11–16).

## 6. Ổ đũa côn (theo phương pháp Timken trong Shigley 11–9)
- Lực dọc trục cảm ứng: **Fi = 0,47·Fr/K** (Eq.11–18); K = tỷ số tải hướng kính/tải dọc trục định mức – sơ bộ **K ≈ 1,5 (ổ côn thường), 0,75 (ổ côn góc dốc)**, chính xác tra catalog.
- Fe = 0,4·Fr + K·Fa (X = 0,4, V = 1). Hai ổ A, B lắp đối nhau, lực dọc ngoài Fae:
  - Nếu FiA ≤ FiB + Fae: FeA = 0,4FrA + KA(FiB + Fae); FeB = FrB (Eq.11–19).
  - Nếu FiA > FiB + Fae: FeB = 0,4FrB + KB(FiA − Fae); FeA = FrA (Eq.11–20).
  - Nếu Fe tính ra < Fr thì dùng Fr.
- Ổ côn và ổ bi đỡ chặn luôn lắp thành cặp (hoặc cùng ổ chặn) vì sinh lực dọc trục cảm ứng.

## 7. Bôi trơn (Shigley 11–11)
| Dùng mỡ khi | Dùng dầu khi |
|---|---|
| Nhiệt độ không quá 200 °F (≈ 93 °C) | Tốc độ cao |
| Tốc độ thấp | Nhiệt độ cao |
| Cần bảo vệ đặc biệt chống bụi bẩn lọt vào | Dễ bố trí làm kín dầu |
| Muốn kết cấu vỏ ổ đơn giản | Loại ổ không phù hợp bôi trơn mỡ |
| Cần làm việc lâu không bảo dưỡng | Ổ được bôi trơn từ hệ thống dầu chung với các chi tiết khác |

## 8. Bố trí lắp ổ (Shigley 11–12)
- Phương án phổ biến: mỗi đầu trục một ổ; **một ổ cố định (chặn hai chiều dọc trục), ổ kia tùy động** (vòng ngoài trượt tự do trong thân) – tránh kẹt khi trục giãn nở nhiệt. Phương án hai ổ chặn ngược chiều nhau (không cần chi tiết hãm) đòi hỏi chính xác kích thước dọc trục hoặc cơ cấu điều chỉnh; khoảng cách ổ lớn thì giãn nở nhiệt có thể phá hỏng ổ.
- Cặp ổ bi đỡ chặn ghép đôi (có dự ứng lực sẵn): **DF** (mặt đối mặt) – tải hướng kính lớn và dọc trục hai chiều; **DB** (lưng đối lưng) – độ cứng chống nghiêng lớn nhất, tải dọc trục hai chiều; **DT** (nối tiếp) – tải dọc trục một chiều.
- **Vòng quay lắp có độ dôi, vòng đứng yên lắp lỏng (lắp đẩy)** để vòng đứng yên xoay dần, phân bố mòn – chọn miền dung sai cụ thể theo A06.
- Đường kính vai trục ≥ dS, vai thân hộp ≤ dH theo catalog (D06 có cột dS, dH của Shigley và ds_min, DH_max của Misumi); vai không được chạm vòng cách/vòng làm kín. Ổ côn: vai thân ≤ Db, vai trục ≥ db theo catalog.
- Chi tiết hãm vòng trong: đai ốc tròn + đệm hãm, vòng chặn (D05), đệm + vít; vòng ngoài: vai thân, vòng chặn lỗ, nắp ổ.

## 9. Kiểm bằng script
| Lệnh | Kết quả | Shigley |
|---|---|---|
| `c10 400 5000 1725` (Ex.11–1: 400 lbf, 5 kh, 1725 vg/ph, R = 0,9) | C10 = 3211 lbf | 3211 lbf ✓ |
| `c10 413 30000 300 1,2 bi 99` (Ex.11–3) | C10 = 6689 lbf | 6696 lbf (sách dùng dạng gần đúng Eq.11–10; script dùng Eq.11–9 chính xác, chênh 0,1 %) |
| `fe 500 400 4450` (Ex.11–4, V = 1) | e = 0,285; Y2 = 1,527; Fe = 890,9 lbf | 0,285; 1,527; 890,8 ✓ |
| `bearing 7,9 0,8908 720 bi 90` (Ex.11–4, C10 = 7900 lbf) | L10h = 16 150 h | 16 150 h ✓ |

Đơn vị: script không đổi đơn vị – lực vào đơn vị nào ra đơn vị đó; L10h tính từ n (vg/ph).

## 10. Áp dụng phần mềm
- **Inventor 2021**: *Design Accelerator → Bearing Generator* (chọn ổ từ Content Center, tính tuổi thọ theo ISO 281 [KN]); đối chiếu tải tương đương và độ tin cậy với §2–4.
- **SolidWorks 2024**: Toolbox → Bearings (mô hình ổ), *Bearing Calculator* trong Toolbox cho tuổi thọ cơ bản; Simulation *Bearing connector* cho phản lực gối.
- Ghi vào thuyết minh: Fr, Fa, Fe, af, R, L_D yêu cầu, C10 yêu cầu, ổ chọn (ký hiệu + C10 catalog), tuổi thọ dự kiến.
