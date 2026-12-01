---
id: E01
title: Hệ số thiết kế, hệ số an toàn và tiêu chí bền tĩnh – Tresca, von Mises, Coulomb-Mohr, Mohr cải tiến; tập trung ứng suất khi tải tĩnh; trình tự kiểm bền
nhom: E – Nguyên lý thiết kế
tieu_chuan: Không phải tiêu chuẩn – phương pháp tính theo Shigley (10th ed.)
nguon:
  - "Shigley's Mechanical Engineering Design 10th ed., mục 1–11 (tr.18–20), 5–2 (tr.231–232), 5–4…5–11 (tr.233–253), 5–13 Important Design Equations (tr.262–264)"
phien_ban: 2026-12 (Đợt 3)
trang_thai: verified
tu_khoa: [hệ số an toàn, hệ số thiết kế, design factor, factor of safety, bền tĩnh, von Mises, Tresca, ứng suất tương đương, Coulomb-Mohr, Mohr cải tiến, vật liệu giòn, vật liệu dẻo, tập trung ứng suất, Kt, giới hạn chảy]
---

# E01 – Hệ số an toàn và tiêu chí bền tĩnh

## 1. Hệ số thiết kế và hệ số an toàn [Shigley 1–11, tr.18–20]
- **Hệ số thiết kế** nd = (độ bền mất chức năng) / (ứng suất cho phép) = **S / σ** (hoặc S / τ) – Eq.(1–3). Ứng suất và độ bền phải **cùng loại, cùng đơn vị, cùng vị trí nguy hiểm**.
- Mọi dạng mất chức năng đều phải tính; **dạng cho hệ số nhỏ nhất quyết định**.
- Sau khi làm tròn kích thước theo dãy ưu tiên (D07), hệ số thực tế gọi là **hệ số an toàn n** (thường ≥ nd). Ví dụ Shigley: thanh kéo P = 2000 lbf, S = 24 kpsi, nd = 3 → d = 0,564 in → chọn 0,625 in → n = 3,68.
- **Lập hệ số thiết kế từ các nguồn bất định** (Shigley Ex.1–3): nd = Π ni của từng yếu tố, ví dụ dung sai hình học 1,05; tải đặt đột ngột 2,0; uốn lệch tâm 1,1; độ bền vật liệu 1/0,965… Cách làm này minh bạch hơn chọn một con số chung.
- Tải **đặt đột ngột** (không rơi, h = 0) gây lực gấp **2 lần** tải tĩnh (Shigley Eq.(4–59)).

## 2. Tiêu chí bền tĩnh [Shigley 5–13, tr.262–264]
σ1 ≥ σ2 ≥ σ3 là ứng suất chính; σA, σB là hai ứng suất chính khác 0 trong trạng thái phẳng.

| Tiêu chí | Công thức | Dùng cho |
|---|---|---|
| **Ứng suất tiếp lớn nhất (Tresca)** | τmax = (σ1 − σ3)/2 = Sy/(2n) – Eq.(5–3) | Vật liệu dẻo; đơn giản, thiên an toàn |
| **Năng lượng biến dạng (von Mises)** – **ưu tiên cho vật liệu dẻo** | σ′ = [((σ1−σ2)² + (σ2−σ3)² + (σ3−σ1)²)/2]^½ – Eq.(5–12); phẳng: σ′ = (σA² − σAσB + σB²)^½ = (σx² − σxσy + σy² + 3τxy²)^½ – Eq.(5–13), (5–15); **σ′ = Sy/n** – Eq.(5–19) | Vật liệu dẻo |
| Độ bền cắt khi chảy | **Ssy = 0,577 Sy** – Eq.(5–21) | Chốt, then, mối hàn, trục xoắn |
| **Coulomb-Mohr** | σ1/St − σ3/Sc = 1/n – Eq.(5–26) | Dẻo khi Syt ≠ Syc; giòn (St = Sut, Sc = Suc) |
| **Mohr cải tiến** (trạng thái phẳng) – **ưu tiên cho vật liệu giòn** | σA ≥ σB ≥ 0: σA = Sut/n; σA ≥ 0 ≥ σB và −σB/σA ≤ 1: σA = Sut/n; σA ≥ 0 ≥ σB và −σB/σA > 1: (Suc − Sut)σA/(Suc·Sut) − σB/Suc = 1/n; 0 ≥ σA ≥ σB: σB = −Suc/n – Eq.(5–32a…c) | Gang, vật liệu giòn |

- **Phân loại** [Shigley 5–10]: vật liệu **giòn** khi biến dạng thật khi đứt **εf ≤ 0,05**. Vật liệu dẻo vẫn có thể gãy giòn dưới **nhiệt độ chuyển tiếp** hoặc có vết nứt (cơ học phá hủy, mục 5–12).
- **Chọn tiêu chí** [5–11]: dẻo → **von Mises** (Tresca nếu muốn đơn giản, an toàn); dẻo với Syt ≠ Syc → Coulomb-Mohr; giòn → **Mohr cải tiến** (hoặc Coulomb-Mohr – thiên an toàn).
- Ví dụ cách viết trong thuyết minh: "Ứng suất tương đương von Mises tại vai trục σ′ = 182 MPa; thép AISI 1045 cán nóng Sy = 310 MPa (Shigley Table A–20, trị số ASTM tối thiểu) → n = 310/182 = 1,70". Mác tương đương TCVN/JIS: tra F01.

## 3. Tập trung ứng suất khi tải tĩnh [Shigley 5–2, tr.231–232]
- σmax = Kt·σnom; τmax = Kts·τnom (Kt tra đồ thị Shigley **Table A–15**, định nghĩa σnom theo chú thích của đồ thị).
- **Vật liệu dẻo, tải tĩnh**: lấy **Kt = 1** (chảy cục bộ ở chân rãnh rồi hóa bền, chi tiết vẫn chịu tải). Điều kiện: vật liệu **không có nguy cơ gãy giòn** trong môi trường làm việc.
- **Vật liệu giòn**: luôn áp dụng Kt. **Tải thay đổi**: dùng Kf (E02).

## 4. Trình tự kiểm bền tĩnh cho skill
1. Lập sơ đồ lực, tìm mặt cắt nguy hiểm (mômen lớn nhất, chỗ thay đổi tiết diện, rãnh then, lỗ).
2. Tính σ (uốn M·c/I, kéo F/A), τ (xoắn T·r/J, cắt) danh nghĩa; nhân Kt nếu vật liệu giòn.
3. Tính ứng suất tương đương theo tiêu chí §2, tính n = S/σ′.
4. So với hệ số yêu cầu (§1). Nếu chi tiết chịu tải thay đổi → bắt buộc kiểm mỏi (E02).
5. Ghi kết quả và giả thiết (tải, vật liệu, Kt) vào thuyết minh; **không đưa con số chưa kiểm vào bản vẽ**.

## 5. Áp dụng trong phần mềm
- Inventor *Stress Analysis* / SolidWorks *Simulation*: kết quả **von Mises** dùng trực tiếp cho §2 (dẻo). Kiểm *Safety Factor* plot với tiêu chí *Max von Mises*; với gang chọn *Mohr-Coulomb* (SolidWorks) – Inventor chỉ có tiêu chí cho vật liệu dẻo/giòn đơn giản → tính tay theo §2.
- Ứng suất tại góc nhọn trong FEA là giả (vô hạn): mô hình góc lượn thật trước khi đọc σmax; với vật liệu dẻo tải tĩnh đánh giá theo ứng suất danh nghĩa (§3).
