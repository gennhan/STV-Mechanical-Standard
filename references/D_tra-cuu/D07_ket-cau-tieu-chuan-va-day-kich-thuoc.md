---
id: D07
title: Kết cấu tiêu chuẩn và dãy kích thước ưu tiên – dãy Ra5/Ra10/Ra20/Ra40, số Renard, lỗ tâm ISO 6411, mép vát và góc lượn, rãnh thoát dao
nhom: D – Tra cứu kích thước tiêu chuẩn
tieu_chuan: TCVN 192 / GOST 6636 (dãy kích thước thẳng – theo NĐT), ISO 3 / ISO 497 (số ưu tiên Renard), ISO 6411-1:1982 (ký hiệu lỗ tâm), TCVN 2034-77 (rãnh thoát dao ren – chưa có bảng)
nguon:
  - "NĐT: Sổ tay dung sai lắp ghép – Ninh Đức Tốn, Bảng 1.1 'Dãy kích thước thẳng tiêu chuẩn', tr.5–7 (đối chiếu ảnh tr.7)"
  - "Shigley Table A-17 'Preferred Sizes and Renard (R-Series) Numbers'"
  - "VQT mục 10.1 (ISO 6411), Bảng 10.1, 10.2, tr.190–191"
  - "VK1 tr.91 (mép vát ren, rãnh thoát dao); VK2 tr.73 (góc lượn mặt tiếp xúc)"
  - "Dữ liệu máy đọc: data/preferred_sizes_Ra.csv"
phien_ban: 2026-12 (Đợt 2)
trang_thai: verified (mục 4, 5 có phần [KN])
tu_khoa: [dãy kích thước ưu tiên, Ra40, Ra20, Ra10, Ra5, số Renard, R10, R20, lỗ tâm, center hole, ISO 6411, mép vát, góc lượn, rãnh thoát dao, kích thước danh nghĩa]
---

# D07 – Kết cấu tiêu chuẩn và dãy kích thước ưu tiên

## 1. Dãy kích thước thẳng tiêu chuẩn (NĐT Bảng 1.1)
- Lập từ 4 dãy số ưu tiên R5, R10, R20, R40 (công bội ≈ 1,6; 1,25; 1,12; 1,06), làm tròn thành **Ra5, Ra10, Ra20, Ra40**. Ưu tiên **Ra5 → Ra10 → Ra20 → Ra40**.
- **Quy tắc cho skill**: kích thước danh nghĩa tính được (bền, công nghệ) **làm tròn đến giá trị gần nhất của dãy**, thường lấy lớn hơn. Ví dụ NĐT: đường kính tính bền 24,742 → **25**.
- Không áp dụng cho kích thước phụ thuộc chi tiết tiêu chuẩn (lỗ lắp ổ, ren, then…) – các kích thước đó theo D01–D06.

| Thập kỷ 10–100 (Ra40) | Ra20 | Ra10 | Ra5 |
|---|---|---|---|
| 10; 10,5; 11; 11,5; 12; 13; 14; 15; 16; 17; 18; 19; 20; 21; 22; 24; 25; 26; 28; 30; 32; 34; 36; 38; 40; 42; 45; 48; 50; 53; 56; 60; 63; 67; 71; 75; 80; 85; 90; 95 | 10; 11; 12; 14; 16; 18; 20; 22; 25; 28; 32; 36; 40; 45; 50; 56; 63; 71; 80; 90 | 10; 12; 16; 20; 25; 32; 40; 50; 63; 80 | 10; 16; 25; 40; 63 |

| Thập kỷ 100–1000 (Ra40) | Ra20 | Ra10 | Ra5 |
|---|---|---|---|
| 100; 105; 110; 120; 125; 130; 140; 150; 160; 170; 180; 190; 200; 210; 220; 240; 250; 260; 280; 300; 320; 340; 360; 380; 400; 420; 450; 480; 500; 530; 560; 600; 630; 670; 710; 750; 800; 850; 900; 950 | 100; 110; 125; 140; 160; 180; 200; 220; 250; 280; 320; 360; 400; 450; 500; 560; 630; 710; 800; 900 | 100; 125; 160; 200; 250; 320; 400; 500; 630; 800 | 100; 160; 250; 400; 630 |

- **Không nhân 10 máy móc**: thập kỷ 100–1000 có **120, 125** (không có 115), Ra10 có **125** (thập kỷ 10–100 là 12). Thập kỷ 1000–10000 dùng trị số R40 gần như không làm tròn (1060; 1120; 1180; 1250; 1320; 2120; 2360; 2650; 3350; 3750; 4250; 4750…) – xem CSV.
- Thập kỷ 1–10 bằng thập kỷ 10–100 chia 10 (đối chiếu NĐT tr.5).
- `data/preferred_sizes_Ra.csv`: 120 giá trị 10…9500, cột Ra5/Ra10/Ra20/Ra40 = 1 nếu thuộc dãy (đã kiểm Ra5 ⊂ Ra10 ⊂ Ra20 ⊂ Ra40).

## 2. Số Renard và kích thước ưu tiên hệ mét (Shigley Table A-17)
- **R5** (lựa chọn 1): 1; 1,6; 2,5; 4; 6,3; 10. **R10** (thêm): 1,25; 2; 3,15; 5; 8. **R20** (thêm): 1,12; 1,4; 1,8; 2,24; 2,8; 3,55; 4,5; 5,6; 7,1; 9. **R40** (thêm): 1,06; 1,18; 1,32; 1,5; 1,7; 1,9; 2,12; 2,36; 2,65; 3; 3,35; 3,75; 4,25; 4,75; 5,3; 6; 6,7; 7,5; 8,5; 9,5. Nhân/chia 10ⁿ.
- **Kích thước ưu tiên (mm) của Shigley**: 0,05 … 1,0; 1,1; 1,2; 1,4; 1,5; 1,6; 1,8; 2,0; 2,2; 2,5; 2,8; 3,0; 3,5; 4,0; 4,5; 5,0; 5,5; 6,0; 6,5; 7,0; 8,0; 9,0; 10; 11; 12; 14; 16; 18; 20; 22; 25; 28; 30; 32; 35; 40; 45; 50; 60; 80; 100; 120; 140; 160; 180; 200; 250; 300.
- Dùng số Renard cho **thông số** (công suất, tải, số vòng quay, môđun, dãy cỡ sản phẩm). Kích thước thẳng thì ưu tiên dãy §1.

## 3. Lỗ tâm – ký hiệu đơn giản theo ISO 6411 (VQT Bảng 10.1, 10.2)
| Yêu cầu | Ký hiệu trên đường dẫn chỉ vào mặt đầu trục |
|---|---|
| **Phải có** lỗ tâm trên chi tiết hoàn thành | Dấu góc **"<"** ở đầu đường dẫn + ký hiệu, ví dụ `ISO 6411 – B 2,5/8` |
| **Có thể còn** lỗ tâm | Chỉ có ký hiệu, **không có dấu** |
| **Không được có** lỗ tâm | Dấu "<" **có gạch cắt ngang** + ký hiệu |

- Ký hiệu = `ISO 6411 –` + **kiểu (R, A, B)** + **d / D1** (d: đường kính phần định tâm; D1: đường kính miệng lỗ).
- **Kiểu R**: prôfin cong (VQT ghi mũi khoan theo ISO 2549; **[KN]** tiêu chuẩn mũi khoan kiểu R hiện hành là ISO 2541), ví dụ `R 3,15/6,7`. **Kiểu A**: côn 60°, không có mép bảo vệ (ISO 866), ví dụ `A 4/8,5`. **Kiểu B**: côn 60° có mép bảo vệ 120° (ISO 2540), ví dụ `B 2,5/8`.
- Kích thước lỗ tâm theo đường kính trục **chưa có bảng trong nguồn** → dùng thư viện phần mềm hoặc catalog mũi khoan tâm. Không tự đặt cỡ lỗ tâm từ trí nhớ.

## 4. Mép vát và góc lượn
- **Mép vát ren**: mặt mút ren làm mép vát 45° đến đường kính chân ren (VK1 tr.91, C05 §5).
- **Mặt tiếp xúc trục – lỗ** (VK2 tr.73, C09 §7): góc lượn chân vai trục phải **nhỏ hơn** mép vát/góc lượn của lỗ (bạc, ổ) để mặt tựa áp sát. Với ổ lăn: **R chân vai ≤ rs min của ổ** (D06, A06 §7).
- **[KN]** Giá trị mép vát và góc lượn chọn theo dãy: 0,2; 0,3; 0,5; 0,8; 1; 1,6; 2; 2,5; 3; 4; 5 (tương ứng Ra-dãy). Mép vát mặc định không ghi kích thước ghi chung trong yêu cầu kỹ thuật ("Mép vát không chỉ dẫn 0,5 × 45°; góc lượn không chỉ dẫn R0,5", C08 §4).

## 5. Rãnh thoát dao
- Ren ngoài/trong: rãnh thoát dao bỏ đoạn ren cạn, kích thước theo **TCVN 2034-77** (VK1 tr.91). **Bảng TCVN 2034-77 chưa có trong tài liệu nguồn** của bộ – không tự đặt số. Dùng chức năng *Thread relief/Undercut* của phần mềm theo DIN 76 / ISO 4755 **[KN]** và ghi chú nguồn trên bản vẽ hoặc báo người dùng.
- Rãnh thoát đá mài (mặt trụ + mặt đầu) **[KN]**: dùng *Undercut* DIN 509 của thư viện; ghi bằng hình trích.

## 6. Áp dụng trong phần mềm
- Inventor: tham số hóa kích thước theo dãy §1 bằng *Parameters* (multi-value list Ra20/Ra40). *Design Accelerator → Shaft Generator* có Chamfer, Fillet, Relief (DIN 509, DIN 76), Center hole (ISO 6411 A/B/R). SolidWorks: *Hole Wizard → Legacy/Center drill*, *Feature: Chamfer/Fillet*; lỗ tâm thường chỉ ghi ký hiệu trên bản vẽ, không cần dựng 3D.
- Trên bản vẽ, ghi ký hiệu lỗ tâm bằng *Leader Text* đúng §3 (Inventor có *Centermark*, không phải ký hiệu ISO 6411 – không dùng thay).
