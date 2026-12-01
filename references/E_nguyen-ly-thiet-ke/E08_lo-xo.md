---
id: E08
title: Lò xo nén xoắn trụ – ứng suất, độ cứng, kiểu đầu lò xo, vật liệu dây, ứng suất cho phép, ổn định, quy tắc thiết kế, mỏi (Zimmerli), tần số dao động riêng
nhom: E – Nguyên lý thiết kế
tieu_chuan: Không phải tiêu chuẩn – phương pháp theo Shigley (10th ed.) Chương 10, mục 10–1…10–9; vật liệu dây theo ASTM (Shigley Table 10–3…10–6)
nguon:
  - "Shigley 10th ed., tr.510–531: Eq.(10–1)…(10–33); Table 10–1 (tr.513), 10–2 (tr.514), 10–3 (tr.516), 10–4 (tr.517), 10–5, 10–6 (tr.518); Ex.10–1, 10–4"
  - "Script: scripts/design_calc.py (hàm spring) – kiểm bằng Ex.10–4"
phien_ban: 2026-12 (Đợt 3)
trang_thai: verified
tu_khoa: [lò xo nén, lò xo xoắn trụ, chỉ số lò xo C, hệ số Bergsträsser, Wahl, độ cứng lò xo, số vòng làm việc, chiều dài tự do, chiều dài ép sát, mất ổn định, dây đàn, music wire, Cr-Si, Cr-V, Zimmerli, mỏi lò xo, tần số riêng, surge]
---

# E08 – Lò xo nén xoắn trụ (Shigley Ch.10)

> Biểu diễn lò xo trên bản vẽ: **C07**. Lò xo kéo, lò xo xoắn (chịu mômen), đĩa Belleville: Shigley 10–11…10–15 – **chưa đưa vào bộ này** ⚠️.
> Ký hiệu: d – đường kính dây; D – **đường kính trung bình** vòng lò xo (= D_ngoài − d); Na – số vòng làm việc; Nt – tổng số vòng; L0 – chiều dài tự do; Ls – chiều dài ép sát.

## 1. Ứng suất và độ cứng
- Chỉ số lò xo **C = D/d** (Eq.10–1), **khoảng ưu tiên 4 ≤ C ≤ 12**.
- **τ = KB·8FD/(πd³)** (Eq.10–7), hệ số Bergsträsser **KB = (4C + 2)/(4C − 3)** (Eq.10–5) – hiệu chỉnh cả cắt trực tiếp và độ cong (Wahl KW = (4C − 1)/(4C − 4) + 0,615/C cho kết quả lệch khoảng 1 %; Shigley ưu tiên KB).
- Tải tĩnh có thể bỏ qua hiệu ứng cong (dùng Ks = (2C + 1)/(2C)), tải mỏi bắt buộc dùng KB (Shigley 10–2).
- Độ võng y ≈ 8FD³Na/(d⁴G) (Eq.10–8); **độ cứng k = d⁴G/(8D³Na)** (Eq.10–9).
- Dây tiết diện vuông/chữ nhật không khuyến khích; khi thiếu chỗ ưu tiên lò xo lồng nhau dây tròn (Shigley 10–1).

## 2. Kiểu đầu lò xo (Table 10–1)
| Đại lượng | Đầu thường (p) | Đầu thường, mài (pg) | Đầu ép phẳng (sq) | Đầu ép phẳng và mài (sg) |
|---|---|---|---|---|
| Số vòng đầu Ne | 0 | 1 | 2 | 2 |
| Tổng số vòng Nt | Na | Na + 1 | Na + 2 | Na + 2 |
| Chiều dài tự do L0 | p·Na + d | p·(Na + 1) | p·Na + 3d | p·Na + 2d |
| Chiều dài ép sát Ls | d·(Nt + 1) | d·Nt | d·(Nt + 1) | d·Nt |
| Bước p | (L0 − d)/Na | L0/(Na + 1) | (L0 − 3d)/Na | (L0 − 2d)/Na |

- **Ứng dụng quan trọng: dùng đầu ép phẳng và mài** (truyền tải tốt hơn). Ls thực tế với đầu mài có thể nhỏ hơn d·Nt (Forys: Ls = (Nt − a)d, a trung bình 0,75) – kiểm với nhà sản xuất.
- Khử lún (preset): làm lò xo dài hơn rồi ép sát; nên mất 10–30 % chiều dài tự do ban đầu; **không dùng khử lún cho lò xo chịu mỏi** (Shigley 10–4).

## 3. Vật liệu dây (Table 10–3, 10–4, 10–5)
Giới hạn bền kéo tối thiểu ước lượng **Sut = A/d^m** (Eq.10–14), d mm → Sut MPa:

| Dây | ASTM | m | d (mm) | A (MPa·mm^m) | Giá tương đối | G (GPa) | Giới hạn nhiệt (Table 10–3) |
|---|---|---|---|---|---|---|---|
| Dây đàn (music wire, ~AISI 1085) | A228 | 0,145 | 0,10–6,5 | 2211 | 2,6 | 82,7 (d < 0,8) … 80,0 (d > 3,2) | ≤ 120 °C |
| Dây tôi dầu + ram (~AISI 1065) | A229 | 0,187 | 0,5–12,7 | 1855 | 1,3 | 77,2 (A239 ⚠️) | ≤ 180 °C |
| Dây kéo cứng (~AISI 1066) | A227 | 0,190 | 0,7–12,7 | 1783 | 1,0 | 80,7 … 78,6 | ≤ 120 °C |
| Cr-V (~AISI 6150) | A232 | 0,168 | 0,8–11,1 | 2005 | 3,1 | 77,2 | ≤ 220 °C |
| Cr-Si (~AISI 9254) | A401 | 0,108 | 1,6–9,5 | 1974 | 4,0 | 77,2 | ≤ 250 °C |
| Không gỉ 302 | A313 | 0,146 / 0,263 / 0,478 | 0,3–2,5 / 2,5–5 / 5–10 | 1867 / 2065 / 2911 | 7,6–11 | 69,0 | – |
| Đồng thanh phốt pho | B159 | 0 / 0,028 / 0,064 | 0,1–0,6 / 0,6–2 / 2–7,5 | 1000 / 913 / 932 | 8,0 | 41,4 | – |

- Dây đàn: bền nhất, tốt nhất cho lò xo nhỏ chịu tải lặp. Dây kéo cứng: rẻ nhất, chỉ dùng khi tuổi thọ/độ chính xác không quan trọng. Cr-V: chịu va đập, chịu mỏi tốt. Cr-Si: ứng suất cao, tuổi thọ dài, chịu va đập (Table 10–3). Dây tôi trước không dùng khi C < 4 hoặc d > 1/4 in (≈ 6 mm) (Shigley 10–6).
- G của dây đàn và dây kéo cứng phụ thuộc d (Table 10–5) – script dùng 81,0 / 79,3 GPa (dải d 1,6–3,2 mm); nhập G khác khi d ngoài dải.
- Mác dây tương đương TCVN/JIS: chưa có nguồn đối chiếu trong bộ này → tra F01 hoặc catalog nhà sản xuất ⚠️.

## 4. Ứng suất cho phép tải tĩnh (Table 10–6, % của Sut)
| Vật liệu | Trước khử lún (tính với KB hoặc KW) | Sau khử lún (tính với Ks) |
|---|---|---|
| Dây đàn, thép các-bon kéo nguội | **45** | 60–70 |
| Thép các-bon/hợp kim thấp tôi + ram | **50** | 65–75 |
| Thép không gỉ austenit | 35 | 55–65 |
| Hợp kim màu | 35 | 55–65 |

Phạm vi chung cho thép: 0,35Sut ≤ Ssy ≤ 0,52Sut (Eq.10–15). Script dùng cột "trước khử lún".

## 5. Ổn định (chống mất ổn định dọc trục)
- Điều kiện ổn định tuyệt đối với thép: **L0 < 2,63·D/α** (Eq.10–13); α theo cách tì đầu (Table 10–2): hai đầu tì mặt phẳng song song (ngàm) **0,5**; một đầu tì phẳng, một đầu khớp 0,707; hai đầu khớp 1; một đầu ngàm, một đầu tự do 2. Đầu tì mặt phẳng phải là đầu ép phẳng và mài.
- Hai đầu tì phẳng: L0 < 5,26D. Nếu không đạt: lồng lò xo vào chốt dẫn hoặc ống dẫn hướng.

## 6. Quy tắc thiết kế lò xo tải tĩnh (Eq.10–17…10–21)
| Điều kiện | Giá trị |
|---|---|
| Chỉ số lò xo | 4 ≤ C ≤ 12 (C nhỏ khó cuốn, dễ nứt; C lớn dễ rối) |
| Số vòng làm việc | 3 ≤ Na ≤ 15 |
| Độ dư đến ép sát ξ, với Fs = (1 + ξ)·Fmax | ξ ≥ 0,15 (làm việc trong 75 % giữa đặc tính, Fmax ≤ 7/8·Fs) |
| Hệ số an toàn khi ép sát ns = Ssy/τs | ns ≥ 1,2 |

## 7. Mỏi
- Fa = (Fmax − Fmin)/2; Fm = (Fmax + Fmin)/2; τa = KB·8FaD/(πd³); τm = KB·8FmD/(πd³) (Eq.10–31…10–33). Lò xo thường lắp có tải ban đầu; trường hợp xấu nhất τmin = 0.
- **Số liệu Zimmerli** (thép lò xo d < 10 mm, tuổi thọ vô hạn, không phụ thuộc cỡ, vật liệu, độ bền):
  - Không phun bi: **Ssa = 241 MPa; Ssm = 379 MPa** (Eq.10–28).
  - Có phun bi: **Ssa = 398 MPa; Ssm = 534 MPa** (Eq.10–29).
- Ssu = 0,67Sut (Eq.10–30). Giao điểm trục tung: Gerber Sse = Ssa/[1 − (Ssm/Ssu)²]; Goodman Sse = Ssa/(1 − Ssm/Ssu). Với đường tải r = τa/τm: Goodman Ssa = r·Sse·Ssu/(r·Ssu + Sse); Gerber theo Table 6–7. **nf = Ssa/τa**. Sines (bỏ qua τm): nf = 241/τa (thiên an toàn nhất).
- Kiểm thêm chảy: τmax ≤ Ssy/n.

## 8. Dao động riêng (surge)
- Trọng lượng phần làm việc W = π²d²D·Na·γ/4 (Eq.10–27); tần số riêng cơ bản **f = ½·√(k·g/W)** khi hai đầu tì lên mặt phẳng (Eq.10–25); một đầu tì, một đầu tự do: f = ¼·√(k·g/W) (Eq.10–26).
- **f riêng phải lớn hơn 15–20 lần tần số lực/chuyển động kích thích** (Shigley tr.528).

## 9. Kiểm bằng script
`spring` với số liệu Shigley Ex.10–4 (đổi sang SI: d = 2,337 mm, D = 11,95 mm, Na = 21, F = 22,2…155,7 N, dây đàn, G = 81,0 GPa, γ của sách):

| Đại lượng | Script | Sách |
|---|---|---|
| KB | 1,286 | 1,287 ✓ |
| Sut | 1955 MPa (283,5 kpsi) | 284,1 kpsi (hằng số A hệ SI/Mỹ làm tròn khác nhau, 0,2 %) |
| k | 48,1 lbf/in | 48,1 ✓ |
| nf Gerber / Sines / Goodman | 1,20 / 1,18 / 1,23 | 1,21 / 1,18 / 1,23 ✓ |
| f riêng | 281 Hz | 281 Hz ✓ |

CLI: `python scripts/design_calc.py spring <d> <D_tb> <Na> <Fmax> [Fmin] [day] [dau] [L0]` (N, mm; dây: music, oqt, hd, crv, crsi; đầu: sg, sq, p, pg). Có L0 thì script tính thêm Fs, ns khi ép sát, ξ và L0 tối đa để ổn định (α = 0,5).

## 10. Bản vẽ lò xo (liên kết C07)
- Ghi trên bản vẽ: d, D (hoặc D ngoài/D trong), Na, Nt, chiều xoắn, kiểu đầu, L0, Ls; **biểu đồ/bảng lực – chiều dài** (F1 tại L1, F2 tại L2); vật liệu dây; xử lý bề mặt (phun bi, mạ, khử lún) trong yêu cầu kỹ thuật.
- Inventor 2021: *Design Accelerator → Compression Spring* (tính và dựng lò xo); SolidWorks 2024: Helix/Spiral + Sweep hoặc Toolbox; bản vẽ lò xo vẽ quy ước theo C07.
