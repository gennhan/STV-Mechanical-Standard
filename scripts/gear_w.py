# -*- coding: utf-8 -*-
"""gear_w.py — Khoảng pháp tuyến chung W (đo qua zn răng) của bánh răng trụ thân khai.

Công thức (NĐT Bảng 7.29 dùng cho m = 1, α = 20°, χ = 0; đã kiểm khớp 5 chữ số):
  W = m·cosα·[π(zn − 0,5) + z·invα] + 2·x·m·sinα ,  invα = tgα − α
Bánh răng nghiêng: dùng z' = z·invαt/invα và m = mn (công thức thông dụng – [KN]).
Số răng đo zn khuyên dùng [KN]: zn = z·α/180° + 0,5 (làm tròn) khi x = 0.

Cách dùng:
  python gear_w.py <m> <z> [x=0] [zn] [alpha=20] [beta=0]
  python gear_w.py 3 50            -> W và zn khuyên dùng
  python gear_w.py 3 50 0,3 7
  python gear_w.py 2 40 0 5 20 15  -> răng nghiêng β = 15°
"""
import math, sys
def inv(a): return math.tan(a) - a
def W(m, z, x=0.0, zn=None, alpha=20.0, beta=0.0):
    a = math.radians(alpha); b = math.radians(beta)
    if beta:
        at = math.atan(math.tan(a) / math.cos(b)); zp = z * inv(at) / inv(a)
    else:
        zp = z
    if zn is None:
        zn = max(1, int(round(zp * alpha / 180.0 + 0.5)))
    w = m * math.cos(a) * (math.pi * (zn - 0.5) + zp * inv(a)) + 2 * x * m * math.sin(a)
    return w, zn
if __name__ == "__main__":
    try: sys.stdout.reconfigure(encoding="utf-8")  # Windows: pipe (iLogic/MCP) không lỗi tiếng Việt
    except Exception: pass
    a = [float(s.replace(",", ".")) for s in sys.argv[1:]]
    if len(a) < 2: print(__doc__); sys.exit(1)
    m, z = a[0], int(a[1]); x = a[2] if len(a) > 2 else 0.0
    zn = int(a[3]) if len(a) > 3 else None; al = a[4] if len(a) > 4 else 20.0; be = a[5] if len(a) > 5 else 0.0
    w, zn = W(m, z, x, zn, al, be)
    print(("m = %g, z = %d, x = %g, α = %g°, β = %g° → zn = %d, W = %.4f mm" % (m, z, x, al, be, zn, w)).replace(".", ","))
