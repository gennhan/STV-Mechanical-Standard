# -*- coding: utf-8 -*-
"""
fit_lookup.py — Tra sai lệch giới hạn và tính lắp ghép theo TCVN 2244/2245:1999 (ISO 286).

Dữ liệu: ../data/IT_grades.csv, fd_shaft.csv, fd_hole.csv, delta_hole.csv
(chép từ Sổ tay dung sai lắp ghép - Ninh Đức Tốn, Bảng 1.4, 1.5, 1.7; đã kiểm chứng
chéo với Shigley Bảng A-11/A-12 và Misumi/JIS B0401 - xem _sources/bien-ban-kiem-chung.md).

Phạm vi:
  - Cấp dung sai IT1..IT18: kích thước danh nghĩa 0 < D <= 3150 mm.
  - Sai lệch cơ bản (miền dung sai): 0 < D <= 3150 mm.
    Trên 500 mm (NĐT Bảng 1.6, 1.8) chỉ có trục d, e, f, g, h, js, k, m, n, p, r, s, t, u
    và lỗ D, E, F, G, H, JS, K (<= IT8), M, N, P, R, S, T, U; không có Δ (lỗ = −trục).

Cách dùng (dòng lệnh):
  python fit_lookup.py 40 H7          -> sai lệch của lỗ Ø40H7
  python fit_lookup.py 40 g6          -> sai lệch của trục Ø40g6
  python fit_lookup.py 40 H7/g6       -> lắp ghép: sai lệch lỗ, trục, độ hở/độ dôi
  python fit_lookup.py 40 IT7         -> trị số dung sai IT7
  Thêm --json để xuất JSON (dùng cho iLogic/macro/MCP)

Trong Python:
  from fit_lookup import deviation, fit
  deviation(40, "H7") -> {'upper_um': 25, 'lower_um': 0, ...}
"""
import csv, json, os, re, sys

_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data")

def _load(name):
    rows = []
    with open(os.path.join(_DIR, name), encoding="utf-8") as f:
        for r in csv.DictReader(f):
            rows.append({k: (float(v) if v not in ("", None) else None) for k, v in r.items()})
    return rows

IT = _load("IT_grades.csv")
FDS = _load("fd_shaft.csv")
FDH = _load("fd_hole.csv")
DEL = _load("delta_hole.csv")

class ToleranceError(ValueError):
    pass

def _row(table, D):
    """Khoảng kích thước: 'trên' < D <= 'đến và bao gồm'. Dòng đầu: 0 < D <= 3."""
    if D <= 0:
        raise ToleranceError("Kích thước danh nghĩa phải > 0")
    for r in table:
        if r["tren_mm"] < D <= r["den_mm"]:
            return r
    raise ToleranceError("Kích thước %g mm nằm ngoài phạm vi bảng (tối đa %g mm)"
                         % (D, table[-1]["den_mm"]))

def it_value(D, grade):
    """Trị số dung sai ITn (µm)."""
    if not 1 <= grade <= 18:
        raise ToleranceError("Chỉ hỗ trợ IT1..IT18")
    if grade >= 14 and D <= 1:
        raise ToleranceError("IT14..IT18 không dùng cho kích thước <= 1 mm (TCVN 2244/ISO 286)")
    return _row(IT, D)["IT%d" % grade]

def _delta(D, grade):
    if not 3 <= grade <= 8:
        raise ToleranceError("Δ chỉ quy định cho IT3..IT8")
    return _row(DEL, D)["IT%d" % grade]

def _need(v, what):
    if v is None:
        raise ToleranceError("Không có quy định cho %s ở khoảng kích thước này" % what)
    return v

_CLS = re.compile(r"^(?P<l>[A-Za-z]{1,2})(?P<g>\d{1,2})$")

def deviation(D, cls):
    """Trả về dict: upper_um, lower_um, IT_um, type ('lo'|'truc'), cls."""
    m = _CLS.match(cls.strip())
    if not m:
        raise ToleranceError("Ký hiệu miền dung sai không hợp lệ: %r" % cls)
    L, g = m.group("l"), int(m.group("g"))
    T = it_value(D, g)
    if L.islower():                      # ----- TRỤC -----
        r = _row(FDS, D)
        if L in ("a", "b") and D <= 1:
            raise ToleranceError("Sai lệch cơ bản a, b không dùng cho D <= 1 mm")
        if L in ("a","b","c","cd","d","e","ef","f","fg","g","h"):
            es = _need(r[L], L); ei = es - T
        elif L == "js":
            es, ei = T/2.0, -T/2.0
        elif L == "j":
            col = {5:"j5_6", 6:"j5_6", 7:"j7", 8:"j8"}.get(g)
            if not col: raise ToleranceError("Chỉ có j5, j6, j7, j8")
            ei = _need(r[col], "j%d" % g); es = ei + T
        elif L == "k":
            ei = _need(r["k_IT4_7"] if 4 <= g <= 7 else r["k_khac"], "k"); es = ei + T
        elif L in ("m","n","p","r","s","t","u","v","x","y","z","za","zb","zc"):
            ei = _need(r[L], L); es = ei + T
        else:
            raise ToleranceError("Sai lệch cơ bản trục không hỗ trợ: %s" % L)
        return dict(cls=cls, type="truc", upper_um=es, lower_um=ei, IT_um=T)
    else:                                # ----- LỖ -----
        r = _row(FDH, D)
        if L in ("A", "B") and D <= 1:
            raise ToleranceError("Sai lệch cơ bản A, B không dùng cho D <= 1 mm")
        if L in ("A","B","C","CD","D","E","EF","F","FG","G","H"):
            EI = _need(r[L], L); ES = EI + T
        elif L == "JS":
            ES, EI = T/2.0, -T/2.0
        elif L == "J":
            if g not in (6,7,8): raise ToleranceError("Chỉ có J6, J7, J8")
            ES = _need(r["J%d" % g], "J%d" % g); EI = ES - T
        elif L in ("K","M","N"):
            if g <= 8:
                base = _need(r["%s_le8_goc" % L], L)
                ES = base + (_delta(D, g) if 3 < D <= 500 else 0)
                if L == "M" and g == 6 and 250 < D <= 315:
                    ES = -9.0   # trường hợp đặc biệt ISO 286: M6 khoảng 250..315 mm
            else:
                if L == "N" and D <= 1:
                    raise ToleranceError("N cấp > 8 không dùng cho D <= 1 mm")
                ES = _need(r["%s_gt8" % L], "%s cấp > 8" % L)
            EI = ES - T
        elif L in ("P","R","S","T","U","V","X","Y","Z","ZA","ZB","ZC"):
            base = _need(r["%s_gt7" % L], L)
            ES = base + (_delta(D, g) if (g <= 7 and 3 < D <= 500) else 0)
            EI = ES - T
        else:
            raise ToleranceError("Sai lệch cơ bản lỗ không hỗ trợ: %s" % L)
        return dict(cls=cls, type="lo", upper_um=ES, lower_um=EI, IT_um=T)

def fit(D, hole_cls, shaft_cls):
    """Tính lắp ghép. Độ hở S dương; độ dôi N = -S."""
    h = deviation(D, hole_cls); s = deviation(D, shaft_cls)
    if h["type"] != "lo" or s["type"] != "truc":
        raise ToleranceError("Lắp ghép phải ghi dạng LỖ/TRỤC, ví dụ H7/g6")
    Smax = h["upper_um"] - s["lower_um"]
    Smin = h["lower_um"] - s["upper_um"]
    if Smin >= 0:   kind = "Lắp lỏng (có độ hở)"
    elif Smax <= 0: kind = "Lắp chặt (có độ dôi)"
    else:           kind = "Lắp trung gian"
    return dict(hole=h, shaft=s, Smax_um=Smax, Smin_um=Smin,
                Nmax_um=-Smin, Nmin_um=-Smax, kind=kind)

def _mm(um):
    """µm -> chuỗi mm có dấu, 3 chữ số thập phân (4 nếu có 0,5 µm). Sai lệch = 0 ghi '0'."""
    if abs(um) < 1e-9: return "0"
    return "%+.4f" % (um/1000.0) if abs(um*10) % 10 else "%+.3f" % (um/1000.0)

def _fmt_dev(D, d):
    return "Ø%g%s  sai lệch trên %s / dưới %s mm  (IT = %g µm)  →  giới hạn %.4f … %.4f mm" % (
        D, d["cls"], _mm(d["upper_um"]), _mm(d["lower_um"]), d["IT_um"],
        D + d["lower_um"]/1000.0, D + d["upper_um"]/1000.0)

def _vn(t):
    """Hiển thị theo TCVN: dấu phẩy thập phân (A01 §6.1)."""
    return t.replace(".", ",")

if __name__ == "__main__":
    try: sys.stdout.reconfigure(encoding="utf-8")  # Windows: pipe (iLogic/MCP) không lỗi tiếng Việt
    except Exception: pass
    args = [a for a in sys.argv[1:] if a != "--json"]; as_json = "--json" in sys.argv
    if len(args) != 2:
        print(__doc__); sys.exit(1)
    D = float(args[0].replace(",", ".")); c = args[1]
    try:
        if c.upper().startswith("IT") and c[2:].isdigit():
            v = it_value(D, int(c[2:]))
            if as_json: print(json.dumps(dict(D=D, grade=c.upper(), IT_um=v), ensure_ascii=False)); sys.exit(0)
            print(_vn("IT%s cho Ø%g: %g µm" % (c[2:], D, v)))
        elif "/" in c:
            hc, sc = c.split("/")
            r = fit(D, hc, sc)
            if as_json: print(json.dumps(dict(D=D, fit=c, **r), ensure_ascii=False)); sys.exit(0)
            print(_vn(_fmt_dev(D, r["hole"]))); print(_vn(_fmt_dev(D, r["shaft"])))
            print(_vn("Lắp ghép Ø%g %s: %s" % (D, c, r["kind"])))
            if r["Smin_um"] >= 0:     # lắp lỏng
                print(_vn("  Độ hở: Smax = %g µm ; Smin = %g µm" % (r["Smax_um"], r["Smin_um"])))
            elif r["Smax_um"] <= 0:   # lắp chặt
                print(_vn("  Độ dôi: Nmax = %g µm ; Nmin = %g µm" % (r["Nmax_um"], r["Nmin_um"])))
            else:                     # trung gian
                print(_vn("  Độ hở lớn nhất Smax = %g µm ; độ dôi lớn nhất Nmax = %g µm"
                      % (r["Smax_um"], r["Nmax_um"])))
        else:
            d = deviation(D, c)
            if as_json: print(json.dumps(dict(D=D, **d), ensure_ascii=False)); sys.exit(0)
            print(_vn(_fmt_dev(D, d)))
    except ToleranceError as e:
        if as_json: print(json.dumps(dict(error=str(e)), ensure_ascii=False)); sys.exit(2)
        print("LỖI:", e); sys.exit(2)
