# -*- coding: utf-8 -*-
"""thread_tol.py — Kích thước giới hạn ren hệ mét theo TCVN 1917-93 (≈ ISO 965-1).

Dữ liệu (NĐT – Sổ tay dung sai lắp ghép, Ch.6, đã hiệu chỉnh lỗi in – xem A09):
  data/thread_tol_Td_TD1.csv   (Bảng 6.4: Td cấp 4,6,8; TD1 cấp 4…8)
  data/thread_tol_d2_D2.csv    (Bảng 6.5, 6.6: Td2 cấp 3…10; TD2 cấp 4…9; d = 2,8…90 mm)
  data/thread_fund_dev.csv     (Bảng 6.7: es d,e,f,g,h; EI E,F,G,H)
  data/thread_engagement.csv   (Bảng 6.9: nhóm chiều dài vặn S, N, L)
  data/metric_thread.csv       (bước lớn – D01)

Cách dùng:
  python thread_tol.py M10 6g          (bước lớn tự lấy)
  python thread_tol.py M10x1,25 6H
  python thread_tol.py M12 6H/6g       (mối ghép)
  python thread_tol.py M16 5g6g        (cấp d2 = 5g, cấp d = 6g)
  python thread_tol.py M20 7H 30       (kèm chiều dài vặn ren 30 mm → báo nhóm S/N/L)
Phạm vi: 2,8 < d <= 90 mm.
"""
import csv, os, re, sys
_D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data")
def _rd(n): return list(csv.DictReader(open(os.path.join(_D, n), encoding="utf-8")))
TD = {float(r["P"]): r for r in _rd("thread_tol_Td_TD1.csv")}
FD = {float(r["P"]): r for r in _rd("thread_fund_dev.csv")}
D2T = _rd("thread_tol_d2_D2.csv"); ENG = _rd("thread_engagement.csv"); MT = _rd("metric_thread.csv")

class ThreadError(ValueError): pass

def _num(s): return float(s.replace(",", "."))
def parse(desig):
    m = re.match(r"^M(\d+(?:[.,]\d+)?)(?:[xX×](\d+(?:[.,]\d+)?))?$", desig.strip())
    if not m: raise ThreadError("Ký hiệu ren không hợp lệ: %s" % desig)
    d = _num(m.group(1))
    if m.group(2): return d, _num(m.group(2))
    for r in MT:
        if float(r["d"]) == d and r["buoc_tho"]: return d, float(r["buoc_tho"])
    raise ThreadError("Không có bước lớn cho M%g trong D01" % d)

def _row(d, P):
    for r in D2T:
        if float(r["d_tren"]) < d <= float(r["d_den"]) and abs(float(r["P"]) - P) < 1e-9: return r
    raise ThreadError("Không có dung sai d2/D2 cho d = %g, P = %g trong bảng (2,8 < d <= 90)" % (d, P))

def _v(r, k, what):
    v = r.get(k, "")
    if v in ("", None): raise ThreadError("Không quy định %s" % what)
    return float(v)

def _split(cls):
    m = re.match(r"^(\d)([a-hA-H])(?:(\d)([a-hA-H]))?$", cls.strip())
    if not m: raise ThreadError("Miền dung sai không hợp lệ: %s" % cls)
    g1, l1 = int(m.group(1)), m.group(2)
    g2, l2 = (int(m.group(3)), m.group(4)) if m.group(3) else (g1, l1)
    return g1, l1, g2, l2

def limits(desig, cls):
    d, P = parse(desig); g1, l1, g2, l2 = _split(cls)
    r = _row(d, P); f = FD.get(P); t = TD.get(P)
    if f is None or t is None: raise ThreadError("Không có số liệu cho bước %g" % P)
    d2 = d - 0.649519 * P; D1 = d - 1.082532 * P
    if l1.islower():
        es = _v(f, l1, "sai lệch cơ bản %s cho P = %g" % (l1, P))
        es2 = _v(f, l2, "sai lệch cơ bản %s cho P = %g" % (l2, P))
        Td2 = _v(r, "Td2_%d" % g1, "Td2 cấp %d" % g1); Td = _v(t, "Td%d" % g2, "Td cấp %d (chỉ có 4, 6, 8)" % g2)
        return dict(kind="ren ngoài", d=d, P=P, cls=cls,
                    d2=(d2 + (es - Td2) / 1000, d2 + es / 1000, es, es - Td2),
                    dmaj=(d + (es2 - Td) / 1000, d + es2 / 1000, es2, es2 - Td))
    EI = _v(f, l1, "sai lệch cơ bản %s cho P = %g" % (l1, P))
    EI1 = _v(f, l2, "sai lệch cơ bản %s cho P = %g" % (l2, P))
    TD2 = _v(r, "TD2_%d" % g1, "TD2 cấp %d" % g1); TD1 = _v(t, "TD1_%d" % g2, "TD1 cấp %d" % g2)
    return dict(kind="ren trong", d=d, P=P, cls=cls,
                D2=(d2 + EI / 1000, d2 + (EI + TD2) / 1000, EI + TD2, EI),
                D1=(D1 + EI1 / 1000, D1 + (EI1 + TD1) / 1000, EI1 + TD1, EI1))

def engagement(d, P, L):
    for r in ENG:
        if float(r["d_tren"]) < d <= float(r["d_den"]) and abs(float(r["P"]) - P) < 1e-9:
            S, N = float(r["S_den"]), float(r["N_den"])
            return "S (ngắn)" if L <= S else ("N (bình thường)" if L <= N else "L (dài)"), S, N
    raise ThreadError("Không có số liệu chiều dài vặn cho d = %g, P = %g" % (d, P))

def _p(x): return ("%.3f" % x).replace(".", ",")
def _show(res):
    print("%s M%g×%g – %s" % (res["kind"], res["d"], res["P"], res["cls"]))
    for k, name in (("d2", "Đường kính trung bình d2"), ("dmaj", "Đường kính ngoài d"),
                    ("D2", "Đường kính trung bình D2"), ("D1", "Đường kính trong D1")):
        if k in res:
            lo, hi, up, dn = res[k]
            print("  %-26s %s … %s mm  (sai lệch %+g / %+g µm)" % (name, _p(lo), _p(hi), up, dn))
    if res["kind"] == "ren ngoài": print("  (d3 chỉ giới hạn trên, kiểm bằng prôfin – không ghi dung sai)")
    else: print("  (D chỉ giới hạn dưới = d danh nghĩa)")

if __name__ == "__main__":
    try: sys.stdout.reconfigure(encoding="utf-8")  # Windows: pipe (iLogic/MCP) không lỗi tiếng Việt
    except Exception: pass
    as_json = "--json" in sys.argv; a = [x for x in sys.argv[1:] if x != "--json"]
    if len(a) < 2: print(__doc__); sys.exit(1)
    try:
        if as_json:
            import json
            out = dict(designation=a[0], classes=[limits(a[0], c) for c in a[1].split("/")])
            if len(a) > 2:
                d, P = parse(a[0]); grp, S, N = engagement(d, P, _num(a[2])); out["engagement"] = dict(L=_num(a[2]), group=grp, S_max=S, N_max=N)
            print(json.dumps(out, ensure_ascii=False, default=str)); sys.exit(0)
        for c in a[1].split("/"): _show(limits(a[0], c))
        if len(a) > 2:
            d, P = parse(a[0]); grp, S, N = engagement(d, P, _num(a[2]))
            print("Chiều dài vặn %s mm → nhóm %s (S <= %s; N <= %s)" % (a[2], grp, _p(S), _p(N)))
    except ThreadError as e:
        if as_json:
            import json; print(json.dumps(dict(error=str(e)), ensure_ascii=False)); sys.exit(2)
        print("LỖI:", e); sys.exit(2)
