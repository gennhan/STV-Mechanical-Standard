---
id: E09
title: Mối hàn – ứng suất mối hàn giáp mối và hàn góc, nhóm mối hàn chịu xoắn/uốn (xem mối hàn như đường), độ bền que hàn, ứng suất cho phép AISC, cạnh hàn tối thiểu, mỏi mối hàn
nhom: E – Nguyên lý thiết kế
tieu_chuan: Không phải tiêu chuẩn Việt Nam – phương pháp theo Shigley (10th ed.) Chương 9; ứng suất cho phép theo AISC, que hàn theo AWS (như trích trong Shigley)
nguon:
  - "Shigley 10th ed., mục 9–2…9–7 (tr.470–490): Eq.(9–1)…(9–6); Table 9–1 (tr.476), 9–2 (tr.480–481), 9–3, 9–4, 9–5 (tr.482), 9–6 (tr.483); Ex.9–1"
phien_ban: 2026-12 (Đợt 3)
trang_thai: verified
tu_khoa: [mối hàn, hàn giáp mối, hàn góc, chiều cao cạnh hàn, tiết diện tính toán, throat, 0,707h, nhóm mối hàn, mômen cực đơn vị Ju, mômen quán tính đơn vị Iu, que hàn E70, AWS, AISC, ứng suất cho phép, cạnh hàn tối thiểu, mỏi mối hàn, Kfs]
---

# E09 – Tính mối hàn (Shigley Ch.9)

> Ký hiệu mối hàn trên bản vẽ: **C06**. Mối hàn kết cấu chịu lực liên quan an toàn con người (nồi hơi, cầu, nhà, thiết bị nâng) phải theo **quy phạm chuyên ngành** – Shigley chỉ trích dẫn AISC/AWS để tham khảo.
> h – chiều cao cạnh hàn (cạnh góc vuông của mối hàn góc); l – chiều dài mối hàn; tiết diện tính toán (throat) của mối hàn góc = 0,707h.

## 1. Mối hàn giáp mối (Eq.9–1, 9–2)
- Kéo/nén: **σ = F/(h·l)**; cắt: **τ = F/(h·l)**; h = chiều dày tính toán của mối hàn, **không tính phần lồi gia cường**.
- Phần lồi gia cường gây tập trung ứng suất ở chân mối hàn – **mối hàn chịu tải mỏi nên mài/gia công phẳng phần lồi** (Shigley 9–2).

## 2. Mối hàn góc – mô hình tính (Eq.9–3)
- Toàn bộ lực coi như ứng suất cắt trên tiết diện tính toán nhỏ nhất: **τ = F/(0,707h·l) = 1,414F/(h·l)**.
- Mô hình này thiên an toàn (cao hơn ứng suất cắt lớn nhất thực khoảng 1,17 lần với mối hàn ngang) và được thực nghiệm xác nhận là đủ; áp dụng cho cả mối hàn dọc và ngang.

## 3. Nhóm mối hàn chịu xoắn – lực lệch tâm trong mặt phẳng (Eq.9–4…9–6, Table 9–1)
- Cắt sơ cấp: τ′ = V/A (A = tổng tiết diện tính toán). Cắt thứ cấp: τ″ = M·r/J, r = khoảng cách từ trọng tâm nhóm mối hàn tới điểm xét (thường điểm xa nhất). **Cộng véc-tơ τ′ và τ″** tại từng góc/đầu mối hàn, lấy giá trị lớn nhất.
- Xem mối hàn như đường: **J = 0,707h·Ju** (Eq.9–6); Ju – mômen quán tính cực đơn vị (Table 9–1, G = trọng tâm):

| # | Dạng nhóm mối hàn | A | Trọng tâm G | Ju |
|---|---|---|---|---|
| 1 | Một đường thẳng đứng dài d | 0,707hd | x = 0; y = d/2 | d³/12 |
| 2 | Hai đường thẳng đứng dài d, cách nhau b | 1,414hd | x = b/2; y = d/2 | d(3b² + d²)/6 |
| 3 | Chữ L: ngang b + đứng d | 0,707h(b + d) | x = b²/[2(b + d)]; y = d²/[2(b + d)] | [(b + d)⁴ − 6b²d²]/[12(b + d)] |
| 4 | Chữ U (chữ C): hai ngang b + một đứng d | 0,707h(2b + d) | x = b²/(2b + d); y = d/2 | (8b³ + 6bd² + d³)/12 − b⁴/(2b + d) |
| 5 | Hàn kín chu vi chữ nhật b × d | 1,414h(b + d) | x = b/2; y = d/2 | (b + d)³/6 |
| 6 | Hàn kín chu vi tròn bán kính r | 1,414πhr | tâm | 2πr³ |

## 4. Nhóm mối hàn chịu uốn – mômen vuông góc mặt phẳng hàn (Table 9–2)
- Cắt sơ cấp τ′ = V/A; ứng suất do mômen τ″ = M·c/I với **I = 0,707h·Iu**; τ = (τ′² + τ″²)^½.
- Ví dụ hai mối hàn ngang dài b cách nhau d (dầm chữ nhật hàn ở cạnh trên và dưới): τ″ = 1,414M/(b·d·h).
- Iu – mômen quán tính đơn vị lấy với trục nằm ngang qua G, mặt phẳng mômen song song trục y:

| # | Dạng nhóm mối hàn | A | Trọng tâm G | Iu |
|---|---|---|---|---|
| 1 | Một đường đứng dài d | 0,707hd | x = 0; y = d/2 | d³/12 |
| 2 | Hai đường đứng dài d, cách nhau b | 1,414hd | x = b/2; y = d/2 | d³/6 |
| 3 | Hai đường ngang dài b, cách nhau d | 1,414hb | x = b/2; y = d/2 | bd²/2 |
| 4 | Chữ U: hai ngang b + một đứng d | 0,707h(2b + d) | x = b²/(2b + d); y = d/2 | d²(6b + d)/12 |
| 5 | Một đường ngang b ở trên + hai đường đứng d (dạng ∏), ȳ đo từ đường ngang | 0,707h(b + 2d) | x = b/2; y = d²/(b + 2d) | 2d³/3 − 2d²ȳ + (b + 2d)ȳ² |
| 6 | Hàn kín chu vi chữ nhật b × d | 1,414h(b + d) | x = b/2; y = d/2 | d²(3b + d)/6 |
| 7 | Dạng khác (xem hình Table 9–2), cùng công thức #5 | 0,707h(b + 2d) | x = b/2; y = d²/(b + 2d) | 2d³/3 − 2d²ȳ + (b + 2d)ȳ² |
| 8 | Dạng khác (xem hình Table 9–2), cùng công thức #6 | 1,414h(b + d) | x = b/2; y = d/2 | d²(3b + d)/6 |
| 9 | Hàn kín chu vi tròn bán kính r | 1,414πhr | tâm | πr³ |

(ȳ = khoảng cách trọng tâm như cột G. Hình dạng #7, #8 trong Shigley là bố trí đường hàn trên tiết diện định hình – khi dùng phải đối chiếu hình gốc Table 9–2, tr.480–481, không suy theo tên gọi.)

## 5. Độ bền que hàn (Table 9–3, AWS – trị số tối thiểu của kim loại mối hàn)
| Que hàn | Sut (MPa) | Sy (MPa) | Độ giãn dài % |
|---|---|---|---|
| E60xx | 427 | 345 | 17–25 |
| E70xx | 482 | 393 | 22 |
| E80xx | 551 | 462 | 19 |
| E90xx | 620 | 531 | 14–17 |
| E100xx | 689 | 600 | 13–16 |
| E120xx | 827 | 737 | 14 |

- Hai hoặc ba chữ số đầu sau E ≈ Sut (kpsi); chữ số áp chót – tư thế hàn; chữ số cuối – kỹ thuật hàn (dòng điện…).
- Kim loại que hàn thường bền nhất trong mối ghép → **luôn kiểm ứng suất trong kim loại cơ bản**. Vùng hàn của thép kéo nguội trở về tính chất của thép cán nóng (Shigley 9–5).
- Thép dễ hàn nhất: UNS G10140…G10230 (AISI 1014–1023), Sut cán nóng 60–70 kpsi (≈ 414–483 MPa).

## 6. Ứng suất cho phép theo AISC (Table 9–4) – kết cấu thép xây dựng
| Tải | Kiểu mối hàn | Ứng suất cho phép | n ngầm định (von Mises) |
|---|---|---|---|
| Kéo | Giáp mối | 0,60Sy | 1,67 |
| Dập (ép mặt) | Giáp mối | 0,90Sy | 1,11 |
| Uốn | Giáp mối | 0,60–0,66Sy | 1,52–1,67 |
| Nén đơn | Giáp mối | 0,60Sy | 1,67 |
| **Cắt** | **Giáp mối hoặc hàn góc** | **0,30Sut (của que hàn)** | – |

- Ứng suất cắt trong kim loại cơ bản không vượt **0,40Sy** của kim loại cơ bản.
- Lực cho phép trên đơn vị dài mối hàn góc: f = 0,707h·τcp (Table 9–6). Ví dụ E70: τcp = 0,30·482 ≈ 145 MPa (Table 9–6 ghi 21,0 ksi ≈ 145 MPa) → f = 0,707·144,8·h ≈ 102,4·h N/mm (h mm) [quy đổi của bộ này từ 14,85h kip/in].

## 7. Chiều cao cạnh hàn góc tối thiểu (Table 9–6, Schedule B; quy đổi mm của bộ này)
| Chiều dày chi tiết dày hơn | h tối thiểu |
|---|---|
| ≤ 1/4 in (≤ 6,4 mm) | 1/8 in (3,2 mm) |
| > 1/4 đến 1/2 in (6,4–12,7 mm) | 3/16 in (4,8 mm) |
| > 1/2 đến 3/4 in (12,7–19,1 mm) | 1/4 in (6,4 mm) |
| > 3/4 đến 1½ in (19,1–38,1 mm) | 5/16 in (7,9 mm) |
| > 1½ đến 2¼ in (38,1–57,2 mm) | 3/8 in (9,5 mm) |
| > 2¼ đến 6 in (57,2–152 mm) | 1/2 in (12,7 mm) |
| > 6 in (> 152 mm) | 5/8 in (15,9 mm) |

h không vượt quá chiều dày chi tiết mỏng hơn (ghi chú Table 9–6).

## 8. Mỏi mối hàn (Shigley 9–5, 9–7)
- Hệ số tập trung ứng suất mỏi Kfs (Table 9–5) – áp dụng cho **cả kim loại cơ bản và kim loại mối hàn**:

| Kiểu mối hàn | Kfs |
|---|---|
| Hàn giáp mối có gia cường | 1,2 |
| Chân mối hàn góc ngang | 1,5 |
| Đầu mối hàn góc dọc | 2,7 |
| Mối ghép chữ T giáp mối góc sắc | 2,0 |

- Hệ số bề mặt ka (E02): **luôn giả định bề mặt "rèn" (as-forged)** cho kết cấu hàn trừ khi chỉ định và đạt được bề mặt tốt hơn. Tiêu chí: Gerber phù hợp nhất, Goodman sửa đổi được dùng phổ biến (E02 §5).

## 9. Lưu ý thiết kế và bản vẽ
- Chọn h theo §7 và tính toán; ghi trên bản vẽ bằng ký hiệu hàn (C06): kiểu mối hàn, chiều cao cạnh (TCVN/ISO ghi theo cạnh z hoặc chiều dày tính toán a = 0,707z – ghi rõ quy ước dùng), chiều dài, hàn kín chu vi, phương pháp hàn, que hàn trong yêu cầu kỹ thuật.
- Kết cấu hàn chịu mỏi: tránh đặt mối hàn ở vùng ứng suất lớn, tránh đầu mối hàn dọc (Kfs = 2,7) tại vùng chịu kéo chu kỳ; mài phẳng mối hàn giáp mối.
- Inventor 2021: môi trường *Weldment* (mô hình mối hàn, ký hiệu hàn tự động trên bản vẽ) và *Design Accelerator → Weld Calculator*; SolidWorks 2024: *Weldments* + *Weld Bead*, ký hiệu hàn trên bản vẽ; Simulation có *Edge weld connector*.
