---
id: A01
title: Khái niệm dung sai – lắp ghép và cách ghi dung sai kích thước trên bản vẽ
nhom: A – Dung sai lắp ghép
tieu_chuan: TCVN 2244:1999 và TCVN 2245:1999 (tương đương ISO 286-1/-2:1988); TCVN 5706:1993 (tương đương ISO 406:1987)
nguon:
  - "NĐT: Sổ tay dung sai lắp ghép – Ninh Đức Tốn (NXB Giáo dục 2005), Ch.1, tr.5–15, 23, 26"
  - "VK2: Vẽ kỹ thuật cơ khí T2 – Trần Hữu Quế (2002), mục 7.1, tr.5–16"
  - "SH: Shigley's Mechanical Engineering Design 10th ed., mục 7-8, tr.387–390"
phien_ban: 2026-12 (Đợt 1)
trang_thai: verified
tu_khoa: [dung sai, sai lệch, ES, EI, es, ei, IT, lỗ cơ bản, trục cơ bản, hệ lỗ, hệ trục, độ hở, độ dôi, ghi dung sai, bản vẽ chi tiết, bản vẽ lắp, dãy kích thước ưu tiên, Ra40]
---

# A01 – Khái niệm dung sai, lắp ghép và cách ghi trên bản vẽ

## 1. Phạm vi

- Lắp ghép bề mặt trơn (trụ trơn và hai mặt phẳng song song) theo TCVN 2244/2245:1999 [NĐT tr.5, 14].
- Quy tắc ghi sai lệch giới hạn của kích thước dài và kích thước góc trên bản vẽ theo TCVN 5706:1993 [VK2 tr.14].
- Trị số: xem **A02** (cấp IT), **A03** (sai lệch cơ bản), **A04** (lắp ghép ưu tiên, bảng tra nhanh), **A05** (dung sai chung).
- Tính toán tự động: `scripts/fit_lookup.py`.

## 2. Thuật ngữ và ký hiệu

Quy ước chung: **chữ in hoa dùng cho lỗ** (D, ES, EI, H7…), **chữ thường dùng cho trục** (d, es, ei, g6…) [NĐT tr.12; SH tr.387].
"Lỗ" là tên chung của **bề mặt bao** (lỗ, rãnh). "Trục" là tên chung của **bề mặt bị bao** (trục, mặt bên của then…) [NĐT tr.10–12; VK2 tr.9].

| Thuật ngữ | Ký hiệu | Định nghĩa |
|---|---|---|
| Kích thước danh nghĩa | D (lỗ), d (trục) | Kích thước tính từ chức năng chi tiết, rồi quy tròn về dãy kích thước tiêu chuẩn (mục 7). Ghi trên bản vẽ và là gốc để tính sai lệch. Lỗ và trục trong một lắp ghép có chung kích thước danh nghĩa. |
| Kích thước thực | Dth, dth | Kích thước đo được, với sai số đo cho phép. |
| Kích thước giới hạn | Dmax, Dmin; dmax, dmin | Hai kích thước giới hạn. Chi tiết đạt khi Dmin ≤ Dth ≤ Dmax (dmin ≤ dth ≤ dmax). |
| Sai lệch trên | ES (lỗ), es (trục) | ES = Dmax − D ; es = dmax − d |
| Sai lệch dưới | EI (lỗ), ei (trục) | EI = Dmin − D ; ei = dmin − d |
| Đường không | – | Đường ứng với kích thước danh nghĩa. Sai lệch dương nằm trên, sai lệch âm nằm dưới (khi đường không nằm ngang). |
| Dung sai | T, IT | T = Dmax − Dmin = ES − EI (trục: dmax − dmin = es − ei). Luôn dương. |
| Cấp dung sai tiêu chuẩn (cấp chính xác) | IT01, IT0, IT1 … IT18 | 20 cấp. Thông dụng IT1–IT18. Trị số: A02. |
| Sai lệch cơ bản | chữ cái A…ZC / a…zc | Là sai lệch gần đường không nhất. Nó xác định **vị trí** của miền dung sai. Trị số: A03. |
| Miền dung sai (bậc dung sai) | chữ + số, ví dụ H7, g6 | Tổ hợp một sai lệch cơ bản với một cấp dung sai. |
| Lỗ cơ bản | H | EI = 0 |
| Trục cơ bản | h | es = 0 |

Nguồn: [NĐT tr.5–9, 15; VK2 tr.5–6].

## 3. Công thức kích thước giới hạn

```
Lỗ :  Dmax = D + ES      Dmin = D + EI      TD = ES − EI
Trục: dmax = d + es      dmin = d + ei      Td = es − ei
```
- Sai lệch cơ bản a…h (trục) là **sai lệch trên es**: ei = es − IT.
- Sai lệch cơ bản k…zc (trục) là **sai lệch dưới ei**: es = ei + IT.
- Sai lệch cơ bản A…H (lỗ) là **sai lệch dưới EI**: ES = EI + IT.
- Sai lệch cơ bản K…ZC (lỗ) là **sai lệch trên ES**: EI = ES − IT.
- js / JS: sai lệch đối xứng ±IT/2.

[NĐT tr.15; SH tr.388–389]

## 4. Lắp ghép – ba nhóm và các chỉ tiêu

Hiệu kích thước lỗ và trục quyết định đặc tính lắp ghép. Độ hở ký hiệu S, độ dôi ký hiệu N. Có thể coi độ hở là độ dôi âm và ngược lại (S = −N) [NĐT tr.12; VK2 tr.9].

| Nhóm | Điều kiện | Chỉ tiêu |
|---|---|---|
| **Lắp lỏng** (có độ hở) | Miền dung sai lỗ nằm trên miền dung sai trục | Smax = Dmax − dmin = ES − ei ; Smin = Dmin − dmax = EI − es ; TS = Smax − Smin |
| **Lắp chặt** (có độ dôi) | Miền dung sai lỗ nằm dưới miền dung sai trục | Nmax = dmax − Dmin = es − EI ; Nmin = dmin − Dmax = ei − ES ; TN = Nmax − Nmin |
| **Lắp trung gian** | Hai miền dung sai giao nhau | Đặc trưng bằng Smax và Nmax |

Dung sai lắp ghép luôn bằng tổng dung sai lỗ và trục: **TS (TN) = TD + Td** [NĐT tr.12–14].

Vùng sai lệch cơ bản theo nhóm lắp [VK2 tr.9]:
- a…h (A…H): lắp có độ hở.
- j…zc (J…ZC): lắp trung gian và lắp có độ dôi. Lắp trung gian thường dùng j…n (J…N).

## 5. Hai hệ thống lắp ghép

| Hệ | Định nghĩa | Ký hiệu |
|---|---|---|
| **Hệ lỗ** (lỗ cơ bản) | Giữ một miền dung sai lỗ **H** (EI = 0), thay đổi miền dung sai trục để có độ hở/độ dôi khác nhau | Ø40 H7/g6, Ø40 H7/k6 |
| **Hệ trục** (trục cơ bản) | Giữ một miền dung sai trục **h** (es = 0), thay đổi miền dung sai lỗ | Ø40 F8/h6, Ø40 K7/h6 |

[NĐT tr.14–15; VK2 tr.9–10]

Lưu ý khi chọn hệ:
- Bảng lắp ghép tiêu chuẩn có cả hai hệ, mỗi hệ có danh sách lắp ghép ưu tiên riêng (A04) [NĐT Bảng 1.9, 1.10].
- **[KN – kinh nghiệm thiết kế thông dụng, không trích từ tài liệu nguồn]**: mặc định dùng **hệ lỗ**, vì gia công và kiểm tra lỗ cần dao doa và calip cố định cho từng miền dung sai, còn trục dễ đạt nhiều miền dung sai khác nhau. Dùng **hệ trục** khi một trục trơn suốt lắp với nhiều chi tiết có đặc tính lắp khác nhau, khi dùng thép thanh chuẩn h, hoặc khi chi tiết tiêu chuẩn có mặt ngoài cố định (ví dụ vòng ngoài ổ lăn lắp vào lỗ thân hộp). Chi tiết lắp ổ lăn: xem A06 (Đợt 2).

## 6. Ghi dung sai kích thước trên bản vẽ (TCVN 5706:1993)

### 6.1 Quy tắc chung [VK2 tr.14]
1. Sai lệch giới hạn có **cùng đơn vị** với kích thước danh nghĩa (mm).
2. Hai sai lệch của cùng một kích thước có **cùng số chữ số thập phân**. Riêng sai lệch bằng không thì chỉ ghi "0".
3. Việc ghi dung sai không phụ thuộc phương pháp gia công, đo hay kiểm tra.
4. Trên bản vẽ Việt Nam dùng **dấu phẩy thập phân** (0,025). Các con số trong file này giữ dấu phẩy khi trình bày trên bản vẽ.

### 6.2 Bản vẽ chi tiết – ba cách ghi [VK2 tr.14–15]

| Cách | Ví dụ | Ghi chú |
|---|---|---|
| a) Ký hiệu miền dung sai | `Ø30f7` | Ký hiệu miền ghi sau kích thước danh nghĩa |
| b) Ký hiệu kèm trị số sai lệch hoặc kích thước giới hạn, **trong ngoặc đơn** | `Ø30f7(−0,020 / −0,041)` hoặc `Ø30f7(29,980 / 29,959)` | Trị số sai lệch ghi chồng: sai lệch trên ở trên, sai lệch dưới ở dưới |
| c) Chỉ ghi trị số sai lệch giới hạn | `32 +0,1/−0,2` ; `32 0/−0,2` ; `32 ±0,1` | Chiều cao chữ số sai lệch **≤** chiều cao chữ số kích thước. Riêng dung sai đối xứng (±) thì chữ số **bằng** chiều cao chữ số kích thước |

Các trường hợp khác:
- **Kích thước giới hạn**: ghi kích thước giới hạn lớn nhất ở trên, nhỏ nhất ở dưới (ví dụ `32,198 / 32,195`).
- **Giới hạn một phía**: ghi "min" hoặc "max" sau con số (ví dụ `30,5 min`).
- **Bảng dung sai riêng**: cho phép lập bảng gồm kích thước–ký hiệu và trị số sai lệch (ví dụ `Ø18H7 │ +0,018 / 0` ; `12e8 │ −0,032 / −0,059`).
- **Kích thước độ chính xác thấp**: cho phép ghi chung trị số và dấu sai lệch trong phần yêu cầu kỹ thuật (xem A05).
- **Một bề mặt có hai phần cùng kích thước danh nghĩa nhưng khác dung sai**: kẻ **nét liền mảnh** phân cách hai phần và ghi kích thước riêng cho từng phần. **Không** kẻ đường phân cách qua vùng gạch gạch của mặt cắt (VK2 hình 7-8: `Ø20F7` dài 25 và `Ø20 +0,2` phần còn lại).

### 6.3 Bản vẽ lắp [VK2 tr.15]
- Gồm: kích thước danh nghĩa chung + ký hiệu miền dung sai lỗ + ký hiệu miền dung sai trục.
- **Ký hiệu của lỗ ghi trước** (`Ø12H7/h6`) **hoặc ghi phía trên** ký hiệu của trục (dạng phân số H7 trên h6) [VK2 hình 7-9]. Ví dụ khác: Ø52 H7/g6, Ø62 K7/h6 [NĐT tr.23].
- Cần ghi thêm trị số sai lệch thì ghi trong ngoặc đơn, ví dụ `Ø30F7(+0,041/+0,020)` trên kích thước lỗ và `Ø30h6(0/−0,013)` trên kích thước trục [VK2 hình 7-10].
- Cho phép ghi kích thước từng thành phần sau tên gọi hoặc sau số vị trí của thành phần đó. Kích thước lỗ ở trên, kích thước trục ở dưới [VK2 hình 7-11].

### 6.4 Dung sai kích thước góc [VK2 tr.16]
- Áp dụng các quy tắc như kích thước dài. Đơn vị của kích thước danh nghĩa và sai lệch là độ, phút, giây.
- Sai lệch chỉ có phút: phải ghi "0°" trước số phút, ví dụ `60° ±0°30′`.
- Sai lệch chỉ có giây: ghi "0°0′" trước số giây, ví dụ `0°0′30″`.
- Cho phép dùng số thập phân của độ.

### 6.5 Kích thước không tham gia lắp ghép [NĐT tr.23, 26]
- Chế tạo theo cấp chính xác phù hợp chức năng, thường **IT12–IT17**.
- Miền dung sai bố trí một phía như lỗ cơ bản **H** (kích thước dạng lỗ) hoặc trục cơ bản **h** (kích thước dạng trục), ví dụ H9, h14.
- Kích thước không thuộc dạng lỗ/trục (ví dụ khoảng cách tâm lỗ) có thể bố trí đối xứng: JS, js, ví dụ JS14, js9.
- Kích thước không ghi sai lệch → ghi chung trong yêu cầu kỹ thuật (A05).

## 7. Dãy kích thước thẳng tiêu chuẩn (chọn kích thước danh nghĩa)

Dãy kích thước tiêu chuẩn **Ra5, Ra10, Ra20, Ra40** lập từ dãy số ưu tiên R5, R10, R20, R40. Đó là các cấp số nhân có công bội lần lượt ≈ 1,6; 1,25; 1,12; 1,06 [NĐT tr.5, Bảng 1.1 tr.6–7].
Quy tắc: kích thước tính toán được **quy tròn về số gần nhất (lớn hơn hoặc nhỏ hơn) trong dãy**. Ví dụ đường kính trục tính theo bền ra 24,742 mm thì quy tròn lên 25 mm [NĐT tr.5]. **Ưu tiên chọn theo thứ tự Ra5 → Ra10 → Ra20 → Ra40.**

Khoảng 10–100 mm (theo NĐT Bảng 1.1; nhân hoặc chia cho 10 để có các khoảng khác, **trừ ngoại lệ ở khoảng 100–1000 nêu dưới bảng**):

| Ra5 | Ra10 | Ra20 | Ra40 |
|---|---|---|---|
| 10 | 10 | 10 | 10 · 10,5 |
| | | 11 | 11 · 11,5 |
| | 12* | 12** | 12 · 13 |
| | | 14 | 14 · 15 |
| 16 | 16 | 16 | 16 · 17 |
| | | 18 | 18 · 19 |
| | 20 | 20 | 20 · 21 |
| | | 22 | 22 · 24 |
| 25 | 25 | 25 | 25 · 26 |
| | | 28 | 28 · 30 |
| | 32 | 32 | 32 · 34 |
| | | 36 | 36 · 38 |
| 40 | 40 | 40 | 40 · 42 |
| | | 45 | 45 · 48 |
| | 50 | 50 | 50 · 53 |
| | | 56 | 56 · 60 |
| 63 | 63 | 63 | 63 · 67 |
| | | 71 | 71 · 75 |
| | 80 | 80 | 80 · 85 |
| | | 90 | 90 · 95 |

\* , \*\* : giá trị quy tròn (12 thay cho 12,5) [NĐT Bảng 1.1].

Khoảng 100–1000 mm, Ra40 theo NĐT là: 100, 105, 110, **120, 125**, 130, 140, 150, 160, 170, 180, 190, 200, 210, 220, 240, 250, 260, 280, 300, 320, 340, 360, 380, 400, 420, 450, 480, 500, 530, 560, 600, 630, 670, 710, 750, 800, 850, 900, 950. Khoảng này **không có 115** và có cả 120, 125. Ra20 khoảng 100–1000: 100, 110, 125, 140, 160, 180, 200, 220, 250, 280, 320, 360, 400, 450, 500, 560, 630, 710, 800, 900.
Khoảng 1000–10000 mm dùng giá trị chính xác của R40: 1000, 1060, 1120, 1180, 1250, 1320, 1400, 1500, 1600, 1700, 1800, 1900, 2000, 2120, 2240, 2360, 2500, 2650, 2800, 3000, 3150, 3350, 3550, 3750, 4000, 4250, 4500, 4750, 5000, 5300, 5600, 6000, 6300, 6700, 7100, 7500, 8000, 8500, 9000, 9500.

## 8. Ví dụ áp dụng

**Ví dụ 1 – kiểm lại ví dụ của VK2 tr.14**: Ø30f7 → khoảng 18–30, es(f) = −20 µm, IT7 = 21 µm → ei = −41 µm → ghi `Ø30f7(−0,020/−0,041)`, giới hạn 29,959…29,980 mm. Kiểm bằng `python fit_lookup.py 30 f7`.

**Ví dụ 2 – lắp lỏng (SH Ví dụ 7-7)**: Ø34 H11/c11. Lỗ: 0…+0,160. Trục: es = −0,120; ei = −0,280. Smax = 0,160 − (−0,280) = 0,440 mm; Smin = 0 − (−0,120) = 0,120 mm.

**Ví dụ 3 – lắp trung gian**: Ø50 H7/k6. Lỗ 0…+0,025; trục +0,002…+0,018. Smax = 0,025 − 0,002 = 0,023 mm; Nmax = 0,018 − 0 = 0,018 mm.

## 9. Áp dụng trong phần mềm (tóm tắt – chi tiết ở file áp dụng của từng skill)
- **Inventor 2021**: kích thước → *Edit Dimension → Precision and Tolerance*. Kiểu *Limits/Fits* (Stacked/Linear/Show Size Limits) dùng ký hiệu miền dung sai. Kiểu *Deviation/Symmetric/Limits* dùng trị số. Đặt *Decimal Marker* là dấu phẩy trong Style.
- **SolidWorks 2024**: *Dimension PropertyManager → Tolerance/Precision → Fit / Fit with tolerance / Bilateral / Symmetric / Limit*. Chọn Hole fit/Shaft fit. *Document Properties → Drafting Standard* chọn ISO, ký hiệu thập phân dấu phẩy.
- Luôn kiểm trị số phần mềm hiển thị bằng `fit_lookup.py`. Thư viện dung sai của phần mềm có thể có ngoại lệ khác, ví dụ M6 khoảng 250–315 (xem A03 mục 5).

## 10. Lỗi thường gặp
- Ghi hai sai lệch khác số chữ số thập phân (`+0,1/−0,05`) → sai quy tắc 6.1-2. Đúng là `+0,10/−0,05`.
- Ghi "±0" hoặc "+0" cho sai lệch bằng không → chỉ ghi "0".
- Ghi lắp ghép trên bản vẽ chi tiết (Ø40H7/g6 trên bản vẽ trục) → bản vẽ chi tiết chỉ ghi miền dung sai của chính chi tiết đó.
- Nhầm sai lệch cơ bản của trục a…h là sai lệch dưới → thực tế là **sai lệch trên**.
