---
id: A06
title: Dung sai lắp ghép ổ lăn – chọn miền dung sai trục và lỗ thân hộp, dung sai hình học, nhám, kích thước lắp ổ
nhom: A – Dung sai lắp ghép
tieu_chuan: TCVN 1481-85 (kích thước ổ), TCVN 1484-85 (cấp chính xác ổ), TCVN 1482-85 (lắp ghép ổ lăn), TCVN 2245-99
nguon:
  - "NĐT: Sổ tay dung sai lắp ghép – Ninh Đức Tốn, Ch.3, Bảng 3.1–3.8, hình 3-1…3-6, tr.119–130"
  - "Misumi Technical Data tr.624 'Bearing Mounting Dimensions' (vai trục, bán kính góc lượn)"
phien_ban: 2026-12 (Đợt 2)
trang_thai: verified
tu_khoa: [ổ lăn, ổ bi, lắp ghép ổ lăn, k6, js6, m6, n6, H7, J7, JS7, K7, M7, N7, P7, tải cục bộ, tải chu kỳ, tải dao động, vai trục, độ đảo, nhám, P0, P6, 6205]
---

# A06 – Dung sai lắp ghép ổ lăn

## 1. Cấp chính xác và ký hiệu ổ [NĐT tr.119]
- Kích thước cơ bản ổ theo TCVN 1481-85. Cấp chính xác theo TCVN 1484-85: **0, 6, 5, 4, 2** (độ chính xác tăng dần). Tương ứng ISO: P0 (Normal), P6, P5, P4, P2.
- Máy thông dụng dùng **cấp 0 và 6**. Trục chính máy mài, động cơ cao tốc dùng cấp 5, 4. Dụng cụ đo, máy siêu chính xác dùng cấp 2.
- Cấp chính xác ghi trước ký hiệu ổ, ví dụ `6-308` (ổ bi đỡ cỡ trung, cấp 6). Cấp 0 thì không ghi, ví dụ `205` (ổ bi đỡ cỡ nhẹ, cấp 0).
- **[KN]** Ký hiệu cũ TCVN/GOST `205` tương ứng ISO **`6205`** (d = 25 mm). `305` ↔ `6305`. Ổ côn `7312`. Catalog quốc tế (SKF, NSK, NTN, Misumi) dùng ký hiệu ISO.

## 2. Nguyên tắc chọn lắp ghép [NĐT tr.119–121]
- Ổ là **chi tiết tiêu chuẩn**. Vòng trong lắp với trục theo **hệ lỗ** (lỗ ổ cố định), vòng ngoài lắp với thân theo **hệ trục** (mặt ngoài ổ cố định). Do đó **chỉ chọn miền dung sai của trục và của lỗ thân hộp**.
- **Ghi trên bản vẽ lắp chỉ ghi miền dung sai của trục và lỗ thân**, không ghi dạng phân số. Ví dụ `Ø40k6` trên ngõng trục, `Ø80H7` trên lỗ thân (NĐT H.3-6: Ø160H7, Ø75k6).
- Chọn theo **dạng tải** tác dụng lên từng vòng:

| Dạng tải | Khi nào | Lắp ghép nên chọn |
|---|---|---|
| **Cục bộ** | Vòng **đứng yên** so với hướng tải (ví dụ vòng ngoài cố định, tải hướng tâm cố định phương; hoặc vòng trong khi tải quay cùng trục) | **Có độ hở nhỏ** (hoặc trung gian lỏng) để vòng xoay dần, mòn đều – Bảng 3.1 |
| **Chu kỳ** | Vòng **quay** so với hướng tải (thường là vòng trong quay cùng trục, tải cố định) | **Có độ dôi** – chọn theo cường độ tải P_R (Bảng 3.2) hoặc theo Bảng 3.5, 3.6 |
| **Dao động** | Tải tổng hợp của lực cố định P_c và lực quay P_q, với P_c > P_q (vòng cố định chịu tải dao động) | Trung gian – Bảng 3.1 phần dưới |

Nếu P_c < P_q thì vòng quay chịu tải cục bộ, vòng cố định chịu tải chu kỳ.

## 3. Bảng 3.1 – Vòng chịu tải **cục bộ** và **dao động**

**Tải cục bộ** – tải tĩnh hoặc va chạm, rung vừa phải (k_đ < 1,5). Áp dụng cho mọi loại ổ trừ ổ kim dập:

| Đường kính lắp (mm) | Với trục | Vỏ thép/gang – không tháo | Vỏ thép/gang – có tháo |
|---|---|---|---|
| ≤ 80 | h6 | H7 | H7 |
| > 80 … 260 | g6, f7 | G7 | H7 |
| > 260 … 500 | f7 | G7 | H7 |
| > 500 … 1600 | f7 | (F7) | H8 |

**Tải cục bộ** – va đập và rung (k_đ > 1,5). Áp dụng cho mọi loại ổ trừ ổ kim dập và ổ côn hai dãy:

| Đường kính lắp (mm) | Với trục | Vỏ – không tháo | Vỏ – có tháo |
|---|---|---|---|
| ≤ 80 và > 80 … 260 | h6 | H7 | JS7 |
| > 260 … 500 và > 500 … 1600 | g6 | H7 | JS7 |
| Ổ côn hai dãy: ≤ 120 / > 120 … 1600 | h6 / g6 | H7 | JS7 |

**Tải dao động** (vòng không quay):

| Đường kính lắp (mm) | Vòng trong (trục) | Vòng ngoài (lỗ thân) |
|---|---|---|
| ≤ 80 | k6 | K6, K7 |
| > 80 … 260 | js7 | JS6, JS7 |
| > 260 | h6 | – |

## 4. Vòng chịu tải **chu kỳ** – chọn theo cường độ tải P_R (Bảng 3.2)

**P_R = R · k_đ · F · F_A / (B − 2r)** (kN/m) [NĐT tr.120]
- R: phản lực hướng kính lên ổ (N). B: chiều rộng ổ. r: bán kính góc lượn mép vòng ổ.
- k_đ: hệ số động. Va đập, rung vừa phải, quá tải đến 150 % thì k_đ = 1. Va đập, rung mạnh, quá tải đến 300 % thì k_đ = 1,8 **[KN – sách cắt chữ ở trị số này]**.
- F: hệ số giảm độ dôi khi trục rỗng hoặc vỏ mỏng (Bảng 3.3). F_A: hệ số phân bố tải giữa các dãy con lăn khi có lực dọc trục A (Bảng 3.4).

| d vòng trong (mm) | js6 | k6 | m6 | n6 |
|---|---|---|---|---|
| 18 … 80 | ≤ 300 | 300 – 1350 | 1350 – 1600 | 1600 – 3000 |
| 80 … 180 | ≤ 550 | 550 – 2000 | 2000 – 2500 | 2500 – 4000 |
| 180 … 360 | ≤ 700 | 700 – 3000 | 3000 – 3500 | 3500 – 6000 |
| 360 … 630 | ≤ 900 | 900 – 3400 | 3400 – 4500 | 4500 – 8000 |

| D vòng ngoài (mm) | K7 | M7 | N7 | P7 |
|---|---|---|---|---|
| 50 … 180 | ≤ 800 | 800 – 1000 | 1000 – 1300 | 1300 – 2500 |
| 180 … 360 | ≤ 1000 | 1000 – 1500 | 1500 – 2000 | 2000 – 3300 |
| 360 … 630 | ≤ 1200 | 1200 – 2000 | 2000 – 2600 | 2600 – 4000 |
| 630 … 1600 | ≤ 1600 | 1600 – 2500 | 2500 – 3500 | 3500 – 5500 |

**Bảng 3.3 – hệ số F** (d_lỗ/d với trục rỗng, hoặc D/D_vỏ với vỏ):

| d_lỗ/d hoặc D/D_vỏ | Trục, D/d ≤ 1,5 | Trục, D/d = 1,5…2 | Trục, D/d > 2…3 | Vỏ (mọi ổ) |
|---|---|---|---|---|
| ≤ 0,4 | 1 | 1 | 1 | 1 |
| > 0,4 … 0,7 | 1,2 | 1,4 | 1,6 | 1,1 |
| > 0,7 … 0,8 | 1,5 | 1,7 | 2 | 1,4 |
| > 0,8 | 2 | 2,3 | 3 | 1,8 |

**Bảng 3.4 – hệ số F_A** theo (A/R)·cotgβ: ≤ 0,2 → 1; 0,2…0,4 → 1,2; 0,4…0,6 → 1,4; 0,6…1 → 1,6; > 1 → 2. Ổ một dãy không có A thì F_A = 1.

## 5. Chọn theo chế độ làm việc (TCVN 1482-85 – NĐT Bảng 3.5, 3.6)
Ký hiệu: **P** = tải trọng tương đương, **C** = khả năng tải động của ổ. Chế độ: nhẹ/bình thường **P ≤ 0,07C**; bình thường/nặng **0,07C < P ≤ 0,15C**; nặng **P > 0,15C**. Miền trong ngoặc là hạn chế dùng.

### 5.1 Trục (Bảng 3.5) – cột P0, P6 (cấp 0 và 6)
| Dạng tải vòng trong | Chế độ | Đường kính lỗ ổ d (mm) | Miền dung sai trục (P0, P6) | Cấp P5/P4 | Ví dụ |
|---|---|---|---|---|---|
| **Cục bộ** (thân quay) | Nhẹ/bình thường, cần vòng trong dịch được trên trục, P < 0,07C | Mọi d | g6, (h6) | (g5), h5, g4 | Con lăn băng tải, tang máy tự ghi |
| | | Mọi d | g6, f6, js6, (j6), h6 | – | Bánh trước, bánh sau ô tô, máy kéo, máy bay; trục máy cán nhỏ |
| | Nặng/bình thường, không cần dịch chuyển, 0,07C < P ≤ 0,15C | Mọi d | h6 | – | Puli, ròng rọc máy trục; con lăn băng lăn |
| **Chu kỳ** (trục quay) | Nhẹ hoặc bình thường, 0,07C < P ≤ 0,15C | ổ bi ≤ 18 | – (h5 cho P5/P4) | h5 | Động cơ, khí cụ điện nhỏ; trục chính máy mài tròn trong, máy điện, máy nông nghiệp, bơm ly tâm; hộp tốc độ máy công cụ; hộp giảm tốc; truyền động xích; quạt, turbine |
| | | ổ bi > 18…100; ổ đũa ≤ 40 | k6, js6 | k5, js5, (j5) | |
| | | ổ bi > 100…140; ổ đũa > 40…140 | h6, k6, js6, (j6) | k5 | |
| | | > 140…250 | m6 | – | |
| **Chu kỳ hoặc dao động** | Bình thường hoặc nặng, 0,07C < P ≤ 0,15C | ổ bi ≤ 18 | – | js5, (j5) | Máy gia công gỗ; động cơ điện đến 100 kW; cơ cấu thanh truyền – tay quay; hộp truyền động ô tô, máy kéo; trục chính máy cắt kim loại; hộp giảm tốc lớn; động cơ điện kéo nhỏ; quạt; máy nén, turbine |
| | | ổ bi > 18…100; ổ đũa ≤ 40 | k6, js6 | k5 | |
| | | ổ bi > 100…140; ổ đũa trụ/côn > 40…100, đũa cầu > 40…100 | m6 | m5 | |
| | | ổ bi > 140…200; ổ đũa > 100…200 (cầu > 100…140) | n6 | n5 | |
| | | > 200…250 (đũa cầu > 140…250) | n6, p6 | – | |
| **Chu kỳ hoặc dao động** | Nặng, có va đập, P > 0,15C | ổ đũa trụ > 50…140; đũa cầu > 50…100 | n6 | – | Hộp ổ trục xe lửa, tàu điện; trục khuỷu động cơ; động cơ điện > 100 kW; bánh xe cầu lăn; máy công cụ hạng nặng; máy nghiền; máy xúc; máy cán; máy rung, máy sàng |
| | | ổ đũa trụ > 140…200; đũa cầu > 100…140 | p6 | – | |
| | | ổ đũa cầu > 140…250 | r6, r7 | – | |
| **Ổ chặn** – chỉ tải dọc trục | – | Mọi d (chặn đơn / chặn kép) | js6, (j6) / js6, (j6), (k6) | – | Mọi bộ phận lắp ổ |
| Ổ đũa cầu chặn – tải dọc + hướng tâm, dao động | – | ≤ 200 / > 200…250 | k6 / m6 | – | |

Cấp **P2**: xem NĐT Bảng 3.5 (js4, js3, h3, h4, k4, m4, n4…).

### 5.2 Lỗ thân hộp (Bảng 3.6) – cột P0, P6
| Kiểu thân | Dạng tải vòng ngoài | Điều kiện | Miền dung sai lỗ (P0, P6) | P5/P4 | Ví dụ |
|---|---|---|---|---|---|
| Thân liền | **Chu kỳ** (thân quay), vòng ngoài không dịch dọc trục | Nặng, thành mỏng, P > 0,15C | **P7** | P6 | Bánh xe máy bay; bánh xe ô tô lắp ổ côn; tang dẫn máy xích; bánh cần cẩu |
| | | Bình thường/nặng 0,07C < P ≤ 0,15C | **N7** | N6 | Bánh trước ô tô, máy kéo lắp ổ bi; trục khuỷu; puli kéo cáp, puli căng |
| | | Bình thường, tải thay đổi P ≤ 0,15C | **M7** | – | Con lăn băng tải; bánh xe cầu lăn |
| | | Nặng, tải động P > 0,15C | **M7** | – | Động cơ điện; động cơ điện kéo |
| Thân liền | **Dao động** (thân quay hoặc quay liên hợp), vòng ngoài không dịch | Bình thường/nặng | **K7** | – | Động cơ điện; bơm; hộp truyền động; cầu sau ô tô, máy kéo |
| | | Bình thường/nặng, bộ phận chính xác | M6, JS6, (J6) | M6, JS6, (J6), M5 | Trục chính máy công cụ hạng nặng |
| Thân liền hoặc ghép | **Cục bộ** (trục quay), vòng ngoài có thể dịch dọc trục | Nặng hoặc bình thường | **JS7**, (J7) | JS6, (J6) | Động cơ điện; máy bơm; trục chính máy cắt kim loại |
| | | Tải động, trị số khác nhau P > 0,15C | **JS7**, (J7), **H7** | – | Cặp bánh xe lửa, tàu điện; **đa số bộ phận lắp ổ của máy thông dụng** |
| | | Bình thường/nhẹ, thoát nhiệt qua trục | G7 | – | Xi lanh sấy máy xeo giấy |
| | | | H8 | – | Trục truyền chung máy nông nghiệp |
| Thân liền | Dao động, vòng ngoài không dịch | Tải hướng thay đổi, chính xác hành trình cao | K6 (ổ đũa trụ) / H6 (ổ bi) | K5, M5 / JS6, JS5 | Trục chính máy cắt kim loại; trục chính máy mài, mô tơ nhỏ |
| Thân liền | Dao động, vòng ngoài dịch nhẹ | Nhẹ, P ≤ 0,07C, chính xác cao | H7, H6 | H5, H6 | Động cơ điện tốc độ cao cho thiết bị chính xác |
| **Ổ chặn** – chỉ tải dọc trục, vòng ngoài dịch được | Bình thường / nặng | Mọi kiểu ổ chặn: H8. Nặng: ổ bi H8, H9; ổ đũa côn G7 | (P5/P4: H6; G6) | – | |
| Ổ đũa cầu chặn | Cục bộ, có dịch / Chu kỳ, không dịch | Nặng và bình thường / Nặng | JS7, (J7) / H7 (máy tiện đứng), M7 (trục đứng turbine) | – | |

## 6. Dung sai hình học và nhám bề mặt lắp ổ [NĐT tr.130, Bảng 3.7, 3.8]
- **Sai lệch độ tròn và prôfin mặt cắt dọc** của ngõng trục và lỗ thân lắp ổ **không quá ½ dung sai đường kính** (ổ cấp 0, 6) và **¼ dung sai đường kính** (ổ cấp 5, 4).
- **Độ đảo mặt mút vai trục** (µm, không lớn hơn):

| d (mm) | Cấp 0 | 6 | 5 | 4 |
|---|---|---|---|---|
| ≤ 50 | 20 | 10 | 7 | 4 |
| > 50…120 | 25 | 12 | 8 | 6 |
| > 120…250 | 30 | 15 | 10 | 8 |
| > 250…315 | 35 | 17 | 12 | – |
| > 315…400 | 40 | 20 | 13 | – |

- **Độ đảo mặt mút vành tì lỗ thân hộp** (µm):

| D (mm) | Cấp 0 | 6 | 5 | 4 |
|---|---|---|---|---|
| ≤ 80 | 40 | 20 | 13 | 8 |
| > 80…120 | 45 | 22 | 15 | 9 |
| > 120…150 | 50 | 25 | 18 | 10 |
| > 150…180 | 60 | 30 | 20 | 12 |
| > 180…250 | 70 | 35 | 23 | 14 |
| > 250…315 | 80 | 40 | 27 | 16 |
| > 315…400 | 90 | 45 | 30 | – |
| > 400…500 | 100 | 50 | 33 | – |

- **Nhám Ra (µm, không lớn hơn)**:

| d hoặc D (mm) | Trục – cấp 0 | Trục – 6, 5 | Trục – 4 | Lỗ thân – cấp 0 | Lỗ thân – 6, 5, 4 | Mặt mút vai/vành tì – cấp 0 | Mặt mút – 6, 5, 4 |
|---|---|---|---|---|---|---|---|
| ≤ 80 | 1,25 | 0,63 | 0,32 | 1,25 | 0,63 | 2,5 | 1,25 |
| > 80…500 | 2,5 | 1,25 | 0,63 | 2,5 | 1,25 | 2,5 | 2,5 |

## 7. Kích thước lắp ổ bi đỡ – vai trục, góc lượn (Misumi tr.624)
d, D, B: kích thước ổ. rs min: mép vát nhỏ nhất của ổ. **ds min**: đường kính vai trục nhỏ nhất. **DH max**: đường kính vai lỗ thân lớn nhất. **R max**: bán kính góc lượn lớn nhất ở chân vai (phải nhỏ hơn mép vát ổ để ổ áp sát vai).

| Ổ | d | D | B | rs min | ds min | DH max | R max |
|---|---|---|---|---|---|---|---|
| 6000 | 10 | 26 | 8 | 0,3 | 12,5 | 23,5 | 0,3 |
| 6001 | 12 | 28 | 8 | 0,3 | 14,5 | 25,5 | 0,3 |
| 6002 | 15 | 32 | 9 | 0,3 | 17,5 | 29,5 | 0,3 |
| 6003 | 17 | 35 | 10 | 0,3 | 19,5 | 32,5 | 0,3 |
| 6004 | 20 | 42 | 12 | 0,6 | 25 | 37 | 0,6 |
| 6005 | 25 | 47 | 12 | 0,6 | 30 | 42 | 0,6 |
| 6006 | 30 | 55 | 13 | 1 | 36 | 49 | 1 |
| 6007 | 35 | 62 | 14 | 1 | 41 | 56 | 1 |
| 6008 | 40 | 68 | 15 | 1 | 46 | 62 | 1 |
| 6010 | 50 | 80 | 16 | 1 | 56 | 74 | 1 |
| 6011 | 55 | 90 | 18 | 1,1 | 62 | 83 | 1 |
| 6012 | 60 | 95 | 18 | 1,1 | 67 | 88 | 1 |
| 6013 | 65 | 100 | 18 | 1,1 | 72 | 93 | 1 |
| 6014 | 70 | 110 | 20 | 1,1 | 77 | 103 | 1 |
| 6015 | 75 | 115 | 20 | 1,1 | 82 | 108 | 1 |
| 6201 | 12 | 32 | 10 | 0,6 | 17 | 27 | 0,6 |
| 6202 | 15 | 35 | 11 | 0,6 | 20 | 30 | 0,6 |
| 6203 | 17 | 40 | 12 | 0,6 | 22 | 35 | 0,6 |
| 6204 | 20 | 47 | 14 | 1 | 26 | 41 | 1 |
| 6205 | 25 | 52 | 15 | 1 | 31 | 46 | 1 |
| 6206 | 30 | 62 | 16 | 1 | 36 | 56 | 1 |
| 6208 | 40 | 80 | 18 | 1,1 | 47 | 73 | 1 |
| 6210 | 50 | 90 | 20 | 1,1 | 57 | 83 | 1 |
| 6211 | 55 | 100 | 21 | 1,5 | 63,5 | 91,5 | 1,5 |
| 6212 | 60 | 110 | 22 | 1,5 | 68,5 | 101,5 | 1,5 |
| 6214 | 70 | 125 | 24 | 1,5 | 78,5 | 116,5 | 1,5 |
| 6302 | 15 | 42 | 13 | 1 | 21 | 36 | 1 |
| 6303 | 17 | 47 | 14 | 1 | 23 | 41 | 1 |
| 6304 | 20 | 52 | 15 | 1,1 | 27 | 45 | 1 |
| 6305 | 25 | 62 | 17 | 1,1 | 32 | 55 | 1 |
| 6306 | 30 | 72 | 19 | 1,1 | 37 | 65 | 1 |
| 6307 | 35 | 80 | 21 | 1,5 | 43,5 | 71,5 | 1,5 |

Ổ khác (6009, 6207, 6209, 6213…) và kích thước đầy đủ: xem D06 hoặc catalog nhà sản xuất.

## 8. Ví dụ
Ổ 6205 (cấp 0) trên trục quay của hộp giảm tốc, tải bình thường 0,07C < P ≤ 0,15C, vỏ liền cố định:
- Vòng trong quay → tải **chu kỳ**. d = 25 (ổ bi 18…100) → trục **k6**: `Ø25k6` = +0,015/+0,002 (`fit_lookup.py 25 k6`).
- Vòng ngoài cố định → tải **cục bộ**, máy thông dụng → lỗ thân **H7** (hoặc JS7): `Ø52H7` = +0,030/0.
- Vai trục ≥ Ø31. Góc lượn chân vai ≤ R1. Độ đảo mặt mút vai ≤ 20 µm. Nhám ngõng trục Ra ≤ 1,25, lỗ thân Ra ≤ 1,25, mặt vai Ra ≤ 2,5.
- Ngõng trục: độ tròn ≤ ½ × IT6(25) = ½ × 13 = 6,5 µm → ghi `○ 0,006` **[KN – làm tròn xuống]**.

## 9. Áp dụng trong phần mềm
- Inventor: ổ lấy từ *Content Center → Bearings* (ISO 15/6205). Kích thước ngõng và lỗ thân vẽ danh nghĩa. Trên bản vẽ lắp ghi `Ø25k6`, `Ø52H7` bằng *Limits/Fits – Show Tolerance* cho **từng mặt riêng**, không dùng dạng phân số.
- SolidWorks: *Toolbox → Bearings → Ball bearings*. Ghi dung sai như trên.
- Kiểm tra ds min/DH max để vai trục **không chạm vòng cách và phớt** của ổ.
