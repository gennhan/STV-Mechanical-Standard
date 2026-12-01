---
id: D03
title: Tra cứu then – then bằng, then bán nguyệt (kích thước then, chiều sâu rãnh t1/t2, dải đường kính trục, dãy chiều dài)
nhom: D – Tra cứu kích thước tiêu chuẩn
tieu_chuan: TCVN 4216-86 / TCVN 2261-77 (then bằng ≈ ISO R773, JIS B1301), TCVN 4217-86 (then bán nguyệt ≈ DIN 6888)
nguon:
  - "A07 (NĐT Bảng 4.1, 4.2, 4.4, 4.5) – kích thước và dung sai then bằng, then bán nguyệt"
  - "VK1 Phụ lục PL-18, PL-19 (then bằng, then vát), PL-20 (then bán nguyệt – t1, t2), tr.157–159 – PL-20 đối chiếu ảnh 220 dpi"
  - "Dữ liệu máy đọc: data/key_parallel.csv, data/key_woodruff.csv"
phien_ban: 2026-12 (Đợt 2)
trang_thai: verified (then bán nguyệt có 3 hàng ⚠️)
tu_khoa: [then bằng, then bán nguyệt, rãnh then, t1, t2, chiều sâu rãnh, chọn then theo đường kính trục, Woodruff]
---

# D03 – Tra cứu then

## 1. Then bằng
- Bảng đầy đủ (dải d, b × h, mép vát, chiều dài, t1, t2, góc lượn rãnh) và **miền dung sai** (N9/JS9, H9/D10, P9; h9/h11/h14; sai lệch t1, t2): **A07 §1**.
- Máy đọc: `data/key_parallel.csv` (26 cỡ, d 6…500). Phạm vi trục: **d_tren < d ≤ d_den**.
- Tra nhanh: d = 25 → then **8 × 7**, t1 = 4,0, t2 = 3,3; rãnh trục ghi **d − t1 = 21⁰₋₀,₂**, rãnh bạc **d + t2 = 28,3⁺⁰,²₀** (A07 §1.3).
- Chiều dài then chọn theo dãy (A07): ngắn hơn may ơ 5–10 mm **[KN]**, nằm trong khoảng l_min…l_max của cỡ then.

## 2. Then bán nguyệt – rãnh then (VK1 PL-20, TCVN 4217-86)
Then: b h9, h h11, D h12 (A07 §2). Rãnh trục sâu **t1**, rãnh bạc sâu **t2**. Cột "Khe đỉnh" là kiểm tra hình học của bộ biên soạn: h − t1 là phần then nhô khỏi trục, phải **nhỏ hơn t2** khoảng 0,2–0,3 mm.

| d trục (truyền mômen) | d trục (định vị) | b × h × D | t1 trục | t2 bạc | h − t1 | Khe đỉnh t2 − (h − t1) | Ghi chú |
|---|---|---|---|---|---|---|---|
| 3 – 4 | 3 – 4 | 1,0 × 1,4 × 4 | 1,0 | 0,6 | 0,4 | 0,2 |  |
| 4 – 5 | 4 – 6 | 1,5 × 2,6 × 7 | 2,0 | 0,8 | 0,6 | 0,2 |  |
| 5 – 6 | 6 – 8 | 2 × 2,6 × 7 | 1,8 | 1,0 | 0,8 | 0,2 |  |
| 6 – 7 | 8 – 10 | 2 × 3,7 × 10 | 2,9 | 1,0 | 0,8 | 0,2 |  |
| 7 – 8 | 10 – 12 | 2,5 × 3,7 × 10 | 3,7 | 1,2 | 0,0 | 1,2 | ⚠️ h−t1=0 < t2: t1 (hoặc kích thước then) in sai trong VK1 |
| 8 – 10 | 12 – 15 | 3 × 5 × 13 | 3,8 | 1,4 | 1,2 | 0,2 | VK1 in "1 × 5 × 13" – sửa thành 3 × 5 × 13 (t1, t2 và NĐT Bảng 4.2 xác nhận b = 3) |
| 10 – 12 | 15 – 18 | 3 × 6,5 × 16 | 5,3 | 1,4 | 1,2 | 0,2 |  |
| 12 – 14 | 18 – 20 | 4 × 6,5 × 16 | 5,0 | 1,8 | 1,5 | 0,3 |  |
| 14 – 16 | 20 – 22 | 4 × 7,5 × 19 | 6,0 | 1,8 | 1,5 | 0,3 | VK1 in dải định vị "20 − 20", hiểu là 20 − 22 |
| 16 – 18 | 22 – 25 | 5 × 6,5 × 16 | 4,5 | 2,3 | 2,0 | 0,3 |  |
| 18 – 20 | 25 – 28 | 5 × 7,5 × 19 | 5,5 | 2,3 | 2,0 | 0,3 |  |
| 20 – 22 | 28 – 32 | 5 × 9 × 22 | 7,0 | 2,3 | 2,0 | 0,3 |  |
| 22 – 25 | 32 – 36 | 6 × 9 × 22 | 7,5 | 2,8 | 1,5 | 1,3 | ⚠️ h−t1=1,5 thiếu 1,3 so với t2: t1 nghi in sai (theo quy luật khe 0,2–0,3 thì t1 ≈ 6,5) |
| 25 – 28 | 36 – 40 | 6 × 10 × 25 | 7,5 | 2,8 | 2,5 | 0,3 |  |
| 28 – 32 | >40 | 8 × 11 × 25 | 8,0 | 2,8 | 3,0 | -0,2 | ⚠️ VK1 ghi D = 25, NĐT ghi 8 × 11 × 28; h−t1 = 3,0 > t2 = 2,8 (then cấn đáy rãnh bạc): t2 nghi in sai (≈ 3,3) |
| 32 – 38 | >40 | 10 × 13 × 32 | 10,0 | 3,3 | 3,0 | 0,3 |  |

- Bán kính/mép vát: then 1…3 mm: r hay s = 0,16…0,25, r1 hay s2 = 0,08…0,16. Then 4…6: 0,25…0,40 / 0,16…0,25. Then 8, 10: 0,40…0,60 / 0,25…0,40.
- Then kiểu 2 (vát phẳng đỉnh): h1 = 0,8h.
- **Ba hàng ⚠️ (2,5 × 3,7 × 10; 6 × 9 × 22; 8 × 11 × 25)** không thỏa kiểm tra hình học → bản in VK1 có lỗi. **Không dùng các hàng này** khi chưa tra lại TCVN 4217-86 hoặc catalog. Mô hình dùng then bán nguyệt từ Content Center (DIN 6888/ISO 3912) và lấy t1, t2 của thư viện.
- NĐT Bảng 4.2 có thêm cỡ 1,5 × 2,6 × 7; 2 × 2,6 × 7; 4 × 6,5 × 16… (A07 §2) nhưng không có t1, t2.

## 3. Áp dụng trong phần mềm
- Rãnh then bằng: Inventor *Design Accelerator → Parallel Key Connection* (chọn chuẩn ISO/DIN 6885 hoặc GB/JIS tương đương có cùng b × h, t1, t2) hoặc sketch + cut theo bảng. SolidWorks: *Toolbox → Keys* hoặc cut theo bảng.
- Luôn ghi kích thước rãnh theo **d − t1** (trục) và **d + t2** (lỗ) với sai lệch A07, chiều rộng rãnh với miền dung sai đã chọn (ví dụ `8N9`, `8JS9`).
