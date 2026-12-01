---
id: E02
title: Tính mỏi theo phương pháp ứng suất – tuổi thọ (stress-life) – giới hạn mỏi, hệ số Marin, Kf, Goodman/Gerber/ASME-elip/Soderberg, tải tổ hợp, tuổi thọ hữu hạn
nhom: E – Nguyên lý thiết kế
tieu_chuan: Không phải tiêu chuẩn – phương pháp theo Shigley (10th ed.) Chương 6
nguon:
  - "Shigley 10th ed., mục 6–7…6–14 (tr.290–329), Table 6–2 (tr.296), 6–3 (tr.298), 6–4 (tr.299), 6–5 (tr.301); 6–17 Road Maps and Important Design Equations (tr.338–341)"
  - "Script: scripts/design_calc.py (hàm se, fatigue_n, sn_curve)"
phien_ban: 2026-12 (Đợt 3)
trang_thai: verified
tu_khoa: [mỏi, giới hạn mỏi, endurance limit, Se, hệ số Marin, ka, kb, kc, kd, ke, Kf, độ nhạy rãnh q, Goodman, Gerber, ASME elliptic, Soderberg, ứng suất trung bình, biên độ ứng suất, tuổi thọ, đường cong S-N, von Mises]
---

# E02 – Tính mỏi (Shigley Ch.6)

> Mọi chi tiết chịu **tải thay đổi** (trục quay, bu lông chịu tải chu kỳ, lò xo, răng) phải kiểm mỏi. Trình tự dưới đây là "road map" của Shigley 6–17. Hàm tính sẵn: `scripts/design_calc.py`.

## 1. Giới hạn mỏi mẫu thử S′e (thép, uốn quay) – Eq.(6–8)
- **S′e = 0,5·Sut** khi Sut ≤ 1400 MPa; **S′e = 700 MPa** khi Sut > 1400 MPa.
- Gang: tra Shigley Table A–24. **Hợp kim nhôm không có giới hạn mỏi** – dùng độ bền mỏi tại số chu kỳ xác định.
- Khi có số liệu thử nghiệm của vật liệu/cấu trúc cụ thể thì dùng số liệu thử (tin cậy hơn).

## 2. Hiệu chỉnh: Se = ka·kb·kc·kd·ke·kf·S′e – Eq.(6–18)
**ka – bề mặt**: ka = a·Sut^b (Sut tính bằng MPa) – Eq.(6–19), Table 6–2:

| Bề mặt | a (Sut MPa) | b |
|---|---|---|
| Mài | 1,58 | −0,085 |
| Gia công cắt gọt hoặc kéo nguội | 4,51 | −0,265 |
| Cán nóng | 57,7 | −0,718 |
| Rèn (để nguyên bề mặt rèn) | 272 | −0,995 |

**kb – kích thước** (uốn, xoắn; trục quay) – Eq.(6–20): kb = (d/7,62)^−0,107 = 1,24·d^−0,107 khi 2,79 ≤ d ≤ 51 mm; kb = 1,51·d^−0,157 khi 51 < d ≤ 254 mm. **Tải dọc trục kb = 1** – Eq.(6–21).
- **Chi tiết không quay**: dùng đường kính tương đương de thay d: tròn đặc/rỗng **de = 0,370d**; chữ nhật h×b **de = 0,808(hb)^½** (Table 6–3).

**kc – dạng tải** – Eq.(6–26): uốn **1**; dọc trục **0,85**; xoắn thuần túy **0,59**. Tải tổ hợp: kc = 1 và dùng ứng suất von Mises (§5).

**kd – nhiệt độ** (Table 6–4, ST/SRT của thép): 20 °C 1,000; 50 °C 1,010; 100 °C 1,020; 150 °C 1,025; 200 °C 1,020; 250 °C 1,000; 300 °C 0,975; 350 °C 0,943; 400 °C 0,900; 450 °C 0,843; 500 °C 0,768; 550 °C 0,672; 600 °C 0,549. (Dưới nhiệt độ phòng: kiểm gãy giòn trước.)

**ke – độ tin cậy** (Table 6–5): 50 % 1,000; 90 % 0,897; 95 % 0,868; **99 % 0,814**; 99,9 % 0,753; 99,99 % 0,702; 99,999 % 0,659; 99,9999 % 0,620.

**kf – yếu tố khác** (ăn mòn, mạ, phun bi, nhiệt luyện bề mặt…) – mặc định 1 khi không có số liệu.

## 3. Hệ số tập trung ứng suất mỏi Kf – Eq.(6–32), (6–33), (6–35)
- **Kf = 1 + q(Kt − 1)**; **Kfs = 1 + qs(Kts − 1)**. Kt tra Table A–15; q tra Fig. 6–20, 6–21, hoặc công thức Neuber:
- **Kf = 1 + (Kt − 1)/(1 + √a/√r)**, r = bán kính chân rãnh. √a (√in, Sut tính bằng **kpsi**; 1 kpsi = 6,895 MPa):
  - Uốn, dọc trục: √a = 0,246 − 3,08·10⁻³Sut + 1,51·10⁻⁵Sut² − 2,67·10⁻⁸Sut³ (6–35a)
  - Xoắn: √a = 0,190 − 2,51·10⁻³Sut + 1,35·10⁻⁵Sut² − 2,67·10⁻⁸Sut³ (6–35b)
- Áp dụng Kf **hoặc** chia Se cho Kf, **hoặc** nhân vào ứng suất – **không làm cả hai**. Khuyến nghị: nhân Kf vào ứng suất (cả σa và σm khi tải thay đổi).

## 4. Đường cong S-N (tuổi thọ hữu hạn 10³ … 10⁶ chu kỳ) – Eq.(6–13…6–16)
- Sf = a·N^b; a = (f·Sut)²/Se; b = −log(f·Sut/Se)/3; N = (σrev/a)^(1/b).
- f: Fig. 6–18; khi Sut < 490 MPa lấy f = 0,9. Công thức gốc của f: f = (σ′F/Sut)(2·10³)^b′, σ′F = Sut + 345 MPa, b′ = −log(σ′F/S′e)/log(2·10⁶) – Eq.(6–10…6–12) (script dùng công thức này).

## 5. Ứng suất thay đổi và tiêu chí phá hủy mỏi
- σm = (σmax + σmin)/2; σa = |σmax − σmin|/2 – Eq.(6–36). Nhân Kf vào cả hai.
- **σm ≥ 0** (Eq.6–45…6–48):

| Tiêu chí | Công thức | Ghi chú |
|---|---|---|
| Soderberg | σa/Se + σm/Sy = 1/n | Rất thiên an toàn |
| **Goodman sửa đổi** | σa/Se + σm/Sut = 1/n | **Mặc định cho skill** – đơn giản, thiên an toàn |
| Gerber | n·σa/Se + (n·σm/Sut)² = 1 | Sát số liệu thực nghiệm |
| ASME-elip | (n·σa/Se)² + (n·σm/Sy)² = 1 | Sát thực nghiệm; dùng trong tính trục |

- **σm < 0**: σa = Se/n (Shigley tr.313).
- **Xoắn thuần túy**: thay σ bằng τ, kc = 0,59, Sut → Ssu = 0,67Sut (Eq.6–54), Sy → Ssy = 0,577Sy.
- **Kiểm chảy cục bộ** (Langer): σa + σm = Sy/n – Eq.(6–49).
- **Tuổi thọ hữu hạn với σm ≠ 0**: ứng suất đối xứng tương đương σrev = σa/(1 − σm/Sut) (Goodman) hoặc σa/(1 − (σm/Sut)²) (Gerber), rồi N = (σrev/(n·a))^(1/b).

## 6. Tải tổ hợp (uốn + xoắn + dọc trục) – Eq.(6–55), (6–56)
- σ′a = {[(Kf)u(σa)u + (Kf)k(σa)k/0,85]² + 3[(Kfs)x(τa)x]²}^½; σ′m = {[(Kf)u(σm)u + (Kf)k(σm)k]² + 3[(Kfs)x(τm)x]²}^½ (u = uốn, k = kéo/nén, x = xoắn).
- Khi tính Se cho trường hợp này: **kc = 1** và không chia Kf vào Se. Áp dụng σ′a, σ′m vào tiêu chí §5; kiểm chảy σ′a + σ′m = Sy/n.

## 7. Ví dụ chạy script
`python scripts/design_calc.py se 690 cat 32` → Se cho thép Sut = 690 MPa, gia công cắt gọt (`cat`; các mã khác: `mai`, `can_nong`, `ren` = rèn), trục quay d = 32 mm; tham số tùy chọn tiếp theo: tải (`uon`/`doc`/`xoan`), quay (1/0), nhiệt độ °C, độ tin cậy %. Script in kèm hằng số đường S-N a, b (ka = 4,51·690^−0,265; kb = (32/7,62)^−0,107 = 0,858 – khớp Shigley Ex.6–4).

## 8. Lưu ý cho thiết kế và bản vẽ
- Giảm Kt bằng **góc lượn lớn** ở vai trục, rãnh thoát dao thay cho góc nhọn, **không đặt rãnh then, lỗ ngang tại mặt cắt mômen lớn**. Ghi bán kính góc lượn trên bản vẽ là kích thước chức năng (C04).
- Bề mặt chịu mỏi: chỉ định **nhám thấp** (B03: Ra 0,8–1,6 cho trục quay chịu mỏi) và phương pháp gia công tinh trong yêu cầu kỹ thuật; phun bi, lăn ép là biện pháp tăng bền (kf > 1, cần số liệu).
- FEA (Inventor/SolidWorks *Fatigue*): kiểm tra đường S-N phần mềm dùng có hiệu chỉnh bề mặt/kích thước như §2 không; nếu không, tính tay.
