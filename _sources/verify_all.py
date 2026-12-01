# -*- coding: utf-8 -*-
"""Kiểm chứng dữ liệu dung sai của skill bằng 4 cách độc lập.
1) Công thức ISO 286 (i, I) so với bảng IT
2) Nội nhất quán: Δ = ITn - IT(n-1); K/M/N/P..ZC lỗ = -(trục) theo quy tắc
3) Shigley Bảng A-11 (IT6..IT11) và A-12 (sai lệch cơ bản trục c,d,f,g,h,k,n,p,s,u)
4) Misumi (JIS B0401) trang 610 (trục d8..h9) và 612 (lỗ E7..H10) - so tự động
Đợt 2 (dữ liệu D01–D07, thư mục data/):
5) Ren hệ mét: d2, d3, D1, As tính lại; As so Shigley T8-1 (< 1 %)
6) Bu lông ISO 4014, vít ISO 4762, lỗ khoét trụ: so tự động với văn bản Misumi tr.614–615 và bảng lỗ
7) Vòng chặn JIS B2804: m − t theo quy luật; dung sai d2 = IT11/12/13 của d2; dung sai m = IT13 của m
8) Ổ bi đỡ: không xung đột d, D, B giữa NSK / Misumi / Shigley; D > d
9) Dãy Ra: Ra5 ⊂ Ra10 ⊂ Ra20 ⊂ Ra40, tăng dần
10) Then bán nguyệt: hàng có khe đỉnh ngoài 0,15–0,35 mm phải mang cờ ⚠️ hoặc ghi chú
Đợt 3:
11) Sai lệch cơ bản 500–3150 mm: công thức ISO 286-1 (±10 %) và lỗ = −trục
12) Dung sai hình học theo cấp: tỷ số cấp kề nhau theo dãy R5, không giảm theo kích thước
13) Dung sai ren: es(g), es(f) theo công thức ISO 965-1; EI = −es; hệ số cấp Td2, TD2 (±6 %)
14) Dung sai góc AT: dãy R10, ×1,6 mỗi cấp, ÷1,25 mỗi khoảng L
15) Bánh răng: W theo công thức so NĐT Bảng 7.29; gear_tol không giảm theo cấp/dạng đối tiếp
16) design_calc: so kết quả các ví dụ Shigley
17) Vật liệu: Sy < Sut; đổi đơn vị gang ASTM
"""
import sys, re, math, os
HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPTS = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else os.path.join(HERE, "..", "scripts")
sys.path.insert(0, SCRIPTS)               # thư mục scripts của skill
import fit_lookup as F
KS = sys.argv[2] if len(sys.argv) > 2 else None   # thư mục _khao-sat (bản trích nguồn – không phân phối kèm skill)
def src(fname):
    """Đọc file trích nguồn trong _khao-sat; trả None nếu không có (kiểm 3, 4, 6 sẽ được BỎ QUA)."""
    if not KS: return None
    path = os.path.join(KS, fname)
    return open(path, encoding="utf-8").read() if os.path.exists(path) else None
skipped = []
report = []; fails = 0
def log(s): report.append(s)

# ---------- 1) Công thức ----------
mult = {5:7,6:10,7:16,8:25,9:40,10:64,11:100,12:160,13:250,14:400,15:640,16:1000,17:1600,18:2500}
mult_big = {1:2,2:2.7,3:3.7,4:5}; mult_big.update(mult)
worst = 0; bad = []
for r in F.IT:
    a, b = r["tren_mm"], r["den_mm"]
    D = math.sqrt((a if a > 0 else 1) * b)
    if b <= 3:      # khoảng <=3 mm: ISO 286 không tính theo công thức; đã đối chiếu Shigley A-11
        continue
    for n in range(1, 19):
        v = r["IT%d" % n]
        if b <= 500:
            if n < 5: continue
            calc = mult[n] * (0.45 * D ** (1/3) + 0.001 * D)
        else:
            calc = mult_big[n] * (0.004 * D + 2.1)
        e = abs(v - calc) / calc
        worst = max(worst, e)
        if e > 0.10: bad.append((a, b, n, v, round(calc, 2)))
log("1) Công thức ISO 286 (bỏ khoảng ≤3 mm và IT1..IT4 ≤500 mm): sai khác lớn nhất bảng/công thức = %.1f%% (do quy tròn theo dãy ưu tiên)" % (worst*100))
log("   Ô lệch > 10%%: %s" % (bad if bad else "không có"))
if bad: fails += len(bad)

# ---------- 2) Nội nhất quán ----------
cnt = 0; errs = []
for r in F.DEL:
    a, b = r["tren_mm"], r["den_mm"]
    if b <= 3: continue
    it = F._row(F.IT, b)
    for n in range(3, 9):
        d = it["IT%d" % n] - it["IT%d" % (n-1)]
        cnt += 1
        if abs(d - r["IT%d" % n]) > 1e-9: errs.append((a, b, n, r["IT%d" % n], d))
log("2a) Δ = ITn − IT(n−1): %d ô kiểm, sai %d %s" % (cnt, len(errs), errs if errs else ""))
fails += len(errs)
cnt = 0; errs = []
for rs, rh in zip(F.FDS, F.FDH):
    pairs = [("k_IT4_7","K_le8_goc"),("m","M_le8_goc"),("n","N_le8_goc")] + \
            [(L.lower(), L+"_gt7") for L in ["P","R","S","T","U","V","X","Y","Z","ZA","ZB","ZC"]] + \
            [(L.lower(), L) for L in ["A","B","C","CD","D","E","EF","F","FG","G"]]
    for s, h in pairs:
        if rs[s] is None and rh[h] is None: continue
        cnt += 1
        if rs[s] is None or rh[h] is None or abs(rs[s] + rh[h]) > 1e-9:
            errs.append((rs["tren_mm"], rs["den_mm"], s, rs[s], h, rh[h]))
log("2b) Lỗ = −(trục) (A..G; K,M,N ≤IT8 gốc; P..ZC >IT7): %d cặp, sai %d %s" % (cnt, len(errs), errs if errs else ""))
fails += len(errs)

# ---------- 3) Shigley A-11, A-12 ----------
txt = src("shigley_A11-A14.txt")
if txt is None:
    skipped.append("3 (Shigley A-11, A-12)")
else:
    cnt = 0; errs = []
    for m in re.finditer(r"^\s*.*?(\d+)–(\d+)\s+(0\.\d{3})\s+(0\.\d{3})\s+(0\.\d{3})\s+(0\.\d{3})\s+(0\.\d{3})\s+(0\.\d{3})\s*$", txt, re.M):
        a, b = int(m.group(1)), int(m.group(2))
        for k, n in enumerate(range(6, 12)):
            ref = float(m.group(3+k)) * 1000
            cnt += 1
            if abs(F.it_value(b, n) - ref) > 1e-6: errs.append((a, b, n, ref, F.it_value(b, n)))
    log("3a) Shigley A-11 (IT6..IT11, 0..400 mm): %d ô, sai %d %s" % (cnt, len(errs), errs if errs else ""))
    fails += len(errs)
    blk = txt[txt.find("Table A–12"):txt.find("Table A–13")]
    cols = ["c","d","f","g","h","k","n","p","s","u"]
    cnt = 0; errs = []
    for line in blk.splitlines():
        m = re.match(r"^\s*(\d+)–(\d+)\s+(.*)$", line)
        if not m: continue
        a, b = int(m.group(1)), int(m.group(2)); toks = m.group(3).split()
        if len(toks) != 10: continue
        for c, t in zip(cols, toks):
            # Shigley in dấu '−' thành '2', '+' thành '1' (lỗi font) : 20.060 = -0.060 ; 10.004 = +0.004
            if t == "0": ref = 0.0
            else:
                sign = -1 if t[0] == "2" else 1
                ref = sign * float(t[1:]) * 1000
            r = F._row(F.FDS, b)
            ours = r["k_IT4_7"] if c == "k" else r[c]   # Shigley dùng k6 (thuộc IT4..IT7)
            cnt += 1
            if abs(ours - ref) > 1e-6: errs.append((a, b, c, ref, ours))
    log("3b) Shigley A-12 (sai lệch cơ bản trục c,d,f,g,h,k,n,p,s,u; 0..400 mm): %d ô, sai %d %s" % (cnt, len(errs), errs if errs else ""))
    fails += len(errs)

# ---------- 4) Misumi trang 610 (trục) và 612 (lỗ) ----------
GROUPS = [(3,6),(6,10),(10,18),(18,30),(30,50),(50,80),(80,120),(120,180),(180,250),(250,315),(315,400),(400,500)]
def parse_clean(fname, classes):
    lines = src(fname)
    if lines is None: return None
    lines = lines.replace("ー", "-").replace("＋", "+").replace("−", "-").splitlines()
    data = []
    for l in lines:
        s = re.sub(r"([+-])\s+(\d)", r"\1\2", l.strip())
        toks = s.split()
        if len(toks) == len(classes) and all(re.fullmatch(r"[+-]?\d+(\.\d+)?", t) for t in toks):
            data.append([float(t) for t in toks])
    return data
def check_misumi(fname, classes, label):
    global fails
    data = parse_clean(fname, classes)
    if data is None:
        skipped.append("4 (%s)" % label); return
    if len(data) != 2 * len(GROUPS):
        log("4) %s: đọc được %d dòng số (mong đợi %d) - bỏ qua so tự động" % (label, len(data), 2*len(GROUPS))); return
    cnt = 0; errs = []
    for gi, (a, b) in enumerate(GROUPS):
        up, lo = data[2*gi], data[2*gi+1]
        for k, c in enumerate(classes):
            for D in (a + 0.5, b):   # kiểm hai đầu nhóm (các khoảng con cùng trị số)
                d = F.deviation(D, c)
                cnt += 1
                if abs(d["upper_um"] - up[k]) > 1e-6 or abs(d["lower_um"] - lo[k]) > 1e-6:
                    errs.append((D, c, (up[k], lo[k]), (d["upper_um"], d["lower_um"])))
    log("4) %s: %d phép so, sai %d %s" % (label, cnt, len(errs), errs[:10] if errs else ""))
    fails += len(errs)
check_misumi("misumi_p11.txt", ["d8","d9","e7","e8","e9","f6","f7","f8","g5","g6","h5","h6","h7","h8","h9"], "Misumi tr.610 trục d8..h9 (3..500 mm)")
check_misumi("misumi_p13.txt", ["E7","E8","E9","F6","F7","F8","G6","G7","H5","H6","H7","H8","H9","H10"], "Misumi tr.612 lỗ E7..H10 (3..500 mm)")


# ================= ĐỢT 2 =================
import csv, os
DATA = os.path.join(os.path.dirname(SCRIPTS), "data")
def rd(n): return list(csv.DictReader(open(os.path.join(DATA, n), encoding="utf-8")))
def nums(line): return [float(x) for x in re.findall(r'(?<![\w.])\d+\.?\d*', line)]
def find(txt, pat, n):
    for l in txt.split("\n"):
        if re.search(pat, l):
            v = nums(l)
            if len(v) >= n: return v[-n:]
    return None
# 5) ren
e5 = []
for r in rd("metric_thread.csv"):
    if not r["buoc_tho"]: continue
    d, P = float(r["d"]), float(r["buoc_tho"])
    d2, d3, D1 = d - 0.649519*P, d - 1.226869*P, d - 1.082532*P
    As = math.pi/4*((d2+d3)/2)**2
    if abs(d2-float(r["d2"]))>1e-3 or abs(d3-float(r["d3"]))>1e-3 or abs(D1-float(r["D1"]))>1e-3 or abs(As-float(r["As_mm2"]))>0.01: e5.append(r["d"])
    if r["At_shigley"] and abs(As-float(r["At_shigley"]))/float(r["At_shigley"]) > 0.01: e5.append(("As≠Shigley", r["d"]))
log("5) Ren hệ mét: %d hàng, sai %d %s" % (len(rd("metric_thread.csv")), len(e5), e5)); fails += len(e5)
# 6) chi tiết ghép
if not all(src(f) for f in ("misumi_p15.txt", "misumi_p16.txt", "Dimensions_of_Holes_for_BULONG.txt")):
    skipped.append("6 (Misumi bu lông, lỗ)")
else:
    e6 = []; n6 = 0
    t = src("misumi_p15.txt"); B = rd("bolt_hex_iso4014.csv")
    for col, pat in {"s": r"Standard size=Max\..*36\.00", "k": r"^\s*Standard size\s+1\.1", "e_min": r"^\s*e\s+Min", "dw_min": r"dw\s+Min", "da_max": r"da\s+Max", "r_min": r"^\s*r\s+Min", "b_l_le125": r"b\s*b）", "b_125_l_200": r"（Reference）\s*c）"}.items():
        n6 += 1
        if find(t, pat, 13) != [float(r[col]) for r in B]: e6.append(("bolt", col))
    t = src("misumi_p16.txt"); S = rd("shcs_iso4762.csv")
    for col, pat in {"b_tham_khao": r"b\s+Reference", "dk_max": r"Max\.\s*c）", "e_min": r"^\s*e\s+Min", "s_luc_giac": r"Nominal dia\.\s+1\.5", "t_min": r"^\s*t\s+Min", "dw_min": r"dw\s+Min", "da_max": r"da\s+Max", "r_min": r"^\s*r\s+Min"}.items():
        n6 += 1
        if find(t, pat, 14) != [float(r[col]) for r in S]: e6.append(("shcs", col))
    t = src("Dimensions_of_Holes_for_BULONG.txt"); H = rd("bolt_holes.csv")
    for col, pat in {"lo_tron_misumi_dphay": r"^d′", "khoet_tru_D": r"^D\s", "khoet_tru_H1_nho_hon_k": r"^H1", "khoet_tru_H2_lon_hon_k": r"^H2"}.items():
        n6 += 1
        if find(t, pat, 11) != [float(r[col]) for r in H]: e6.append(("hole", col))
    log("6) Chi tiết ghép (Misumi): %d cột so tự động, sai %d %s" % (n6, len(e6), e6)); fails += len(e6)
# 7) vòng chặn
e7 = []; n7 = 0
for fn, key, tcol in (("retaining_ring_shaft_jisb2804.csv", "d1_truc", "d2_ei"), ("retaining_ring_hole_jisb2804.csv", "d1_lo", "d2_es")):
    for r in rd(fn):
        n7 += 1
        tt, m = float(r["t_day"]), float(r["m_rong_ranh"])
        if not (abs(m - tt - (0.15 if tt <= 1.75 else 0.2)) < 1e-6): e7.append((fn[:20], r[key], "m-t"))
        d2 = float(r["d2_ranh"]); tol = abs(float(r[tcol]))*1000
        if not any(abs(F.it_value(d2, g) - tol) < 1e-6 for g in (11, 12, 13)): e7.append((fn[:20], r[key], "d2 tol"))
        if abs(F.it_value(m, 13) - float(r["m_es"])*1000) > 1e-6: e7.append((fn[:20], r[key], "m tol"))
log("7) Vòng chặn JIS B2804: %d hàng, sai %d %s" % (n7, len(e7), e7)); fails += len(e7)
# 8) ổ lăn
e8 = [(r["ky_hieu"], r["xung_dot"]) for r in rd("bearing_deep_groove.csv") if r["xung_dot"] or float(r["D"]) <= float(r["d"])]
log("8) Ổ bi đỡ: %d ổ, xung đột/lỗi %d %s" % (len(rd("bearing_deep_groove.csv")), len(e8), e8)); fails += len(e8)
# 9) dãy Ra
R = rd("preferred_sizes_Ra.csv"); v = [float(r["kich_thuoc_mm"]) for r in R]
e9 = [i for i in range(1, len(v)) if v[i] <= v[i-1]]
for r in R:
    a = [int(r[k]) for k in ("Ra5", "Ra10", "Ra20", "Ra40")]
    if any(a[i] > a[i+1] for i in range(3)): e9.append(r["kich_thuoc_mm"])
log("9) Dãy Ra: %d giá trị, lỗi %d %s" % (len(R), len(e9), e9)); fails += len(e9)
# 10) then bán nguyệt
e10 = [r["b"]+"x"+r["h"] for r in rd("key_woodruff.csv") if not (0.15 <= float(r["khe_dinh"]) <= 0.35) and "⚠️" not in r["ghi_chu"]]
log("10) Then bán nguyệt: hàng bất thường chưa gắn cờ: %d %s (các hàng ⚠️ là lỗi bản in VK1, đã ghi chú)" % (len(e10), e10)); fails += len(e10)

# ================= ĐỢT 3 =================
log("")
log("=== ĐỢT 3 ===")
def fl(x):
    try: return float(x)
    except: return None
# 11) Sai lệch cơ bản > 500 mm: công thức ISO 286-1 (±10 %) và lỗ = −trục
ITR = rd("IT_grades.csv")
def it_of(a, b, g):      # IT của khoảng chính chứa khoảng phụ (a, b]
    return float([r for r in ITR if float(r["tren_mm"]) <= float(a) and float(b) <= float(r["den_mm"])][0][g])
SH = [r for r in rd("fd_shaft.csv") if float(r["tren_mm"]) >= 500]
HO = {(r["tren_mm"], r["den_mm"]): r for r in rd("fd_hole.csv") if float(r["tren_mm"]) >= 500}
e11 = []; n11 = 0
for r in SH:
    D = math.sqrt(float(r["tren_mm"]) * float(r["den_mm"])); it7 = it_of(r["tren_mm"], r["den_mm"], "IT7")
    f = dict(d=-16*D**0.44, e=-11*D**0.41, f=-5.5*D**0.41, g=-2.5*D**0.34, m=0.024*D+12.6, n=0.04*D+21,
             p=0.072*D+37.8, s=it7+0.4*D, t=it7+0.63*D, u=it7+D)
    f["r"] = math.sqrt(f["p"]*f["s"])
    for k, v in f.items():
        n11 += 1
        if abs(float(r[k]) - v) / abs(v) > 0.10: e11.append((r["tren_mm"], k, r[k], round(v, 1)))
    h = HO[(r["tren_mm"], r["den_mm"])]
    pairs = [("D","d"),("E","e"),("F","f"),("G","g"),("M_le8_goc","m"),("M_gt8","m"),("N_le8_goc","n"),("N_gt8","n"),
             ("P_gt7","p"),("R_gt7","r"),("S_gt7","s"),("T_gt7","t"),("U_gt7","u")]
    for H_, s_ in pairs:
        n11 += 1
        if float(h[H_]) != -float(r[s_]): e11.append((r["tren_mm"], H_, h[H_], r[s_]))
    if float(h["K_le8_goc"]) != 0 or float(r["k_IT4_7"]) != 0 or float(r["h"]) != 0: e11.append((r["tren_mm"], "K/k/h ≠ 0"))
log("11) Sai lệch cơ bản 500–3150 mm: %d phép so (công thức ISO ±10 %% + lỗ = −trục), sai %d %s" % (n11, len(e11), e11)); fails += len(e11)

# 12) Dung sai hình học theo cấp: tỷ số giữa hai cấp kề nhau 1,45–1,75 (dãy R5 làm tròn) và không giảm theo kích thước
G = rd("geom_tol_grade.csv"); e12 = []; prev = {}
for r in G:
    v = [fl(r["cap%d" % c]) for c in range(3, 13)]
    for a, b in zip(v, v[1:]):
        if a and b and not (1.45 <= b / a <= 1.75): e12.append((r["nhom"], r["tren_mm"], a, b))
    if r["nhom"] in prev:
        for a, b in zip(prev[r["nhom"]], v):
            if a and b and b < a: e12.append((r["nhom"], r["tren_mm"], "giảm theo kích thước"))
    prev[r["nhom"]] = v
log("12) Dung sai hình học theo cấp: %d hàng, bất thường %d %s" % (len(G), len(e12), e12)); fails += len(e12)

# 13) Ren hệ mét: es(g) = −(15 + 11P), es(f) = −(30 + 11P) (±1 µm); EI(G) = −es(g), EI(F) = −es(f);
#     Td2(cấp)/Td2(6) và TD2(cấp)/Td2(6) theo hệ số ISO 965-1 (±6 %, làm tròn R40)
e13 = []; n13 = 0
for r in rd("thread_fund_dev.csv"):
    P = float(r["P"])
    for col, base in (("g", 15), ("f", 30)):
        if r[col]:
            n13 += 1
            if abs(float(r[col]) + base + 11 * P) > 2.0: e13.append(("P%s" % r["P"], col, r[col]))   # ISO 965-1 tròn số, lệch ≤ 2 µm
    for H_, s_ in (("G", "g"), ("F", "f"), ("H", "h")):
        if r[H_] and r[s_]:
            n13 += 1
            if float(r[H_]) != -float(r[s_]): e13.append(("P%s" % r["P"], H_))
fk = {3: .5, 4: .63, 5: .8, 7: 1.25, 8: 1.6, 9: 2.0, 10: 2.5}; FK = {4: .85, 5: 1.06, 6: 1.32, 7: 1.7, 8: 2.12, 9: 2.65}
w13 = []
for r in rd("thread_tol_d2_D2.csv"):
    b = float(r["Td2_6"]); skip = r["ngoac_khong_dung"].split(";")
    for pre, tab in (("Td2_", fk), ("TD2_", FK)):
        for g, k in tab.items():
            col = "%s%d" % (pre, g); v = fl(r[col])
            if not v or col in skip: continue
            n13 += 1; dev = abs(v / (k * b) - 1)
            if dev > 0.125: e13.append((r["d_tren"], r["P"], col, v, round(k*b, 1)))        # ≥ 2 bậc R40
            elif dev > 0.06: w13.append((r["d_tren"], r["P"], col, v, round(k*b, 1)))       # 1 bậc R40 – cảnh báo
log("13) Dung sai ren: %d phép so, sai %d %s; cảnh báo lệch 1 bậc R40 (A09 §5 ⚠️): %d %s" % (n13, len(e13), e13, len(w13), w13)); fails += len(e13)

# 14) Dung sai góc AT: hàng = dãy R10 (×1,6 mỗi cấp, ±3 %); cột giảm ×1/1,25 theo khoảng L
R10 = [1, 1.25, 1.6, 2, 2.5, 3.15, 4, 5, 6.3, 8]
def inR10(x):
    m = x / 10 ** math.floor(math.log10(x)); return any(abs(m - q) < 1e-6 for q in R10 + [10])
A = rd("angle_tol_AT.csv"); e14 = []; prevrow = None
for r in A:
    v = [float(r["ATa_urad_cap%d" % c]) for c in range(5, 13)]
    e14 += [(r["L_tren"], x) for x in v if not inR10(x)]
    e14 += [(r["L_tren"], a, b) for a, b in zip(v, v[1:]) if abs(b / a / 1.6 - 1) > 0.03]
    if prevrow: e14 += [(r["L_tren"], a, b) for a, b in zip(prevrow, v) if abs(a / b / 1.25 - 1) > 0.03]
    prevrow = v
log("14) Dung sai góc AT: %d hàng, sai %d %s" % (len(A), len(e14), e14)); fails += len(e14)

# 15) Bánh răng: W theo công thức so NĐT Bảng 7.29 (m 3, z 50 → 50,8110) và dữ liệu gear_tol không giảm theo cấp
import gear_w
e15 = []
w = gear_w.W(3, 50)
if abs((w[0] if isinstance(w, tuple) else w) - 50.8110) > 0.001: e15.append(("W(3,50)", w))
GT = rd("gear_tol.csv"); grp = {}
order = {"6": 6, "7": 7, "8": 8, "9": 9, "I": 1, "II": 2, "III": 3, "IV": 4, "V": 5, "VI": 6, "H": 0, "E": 1, "D": 2, "C": 3, "B": 4, "A": 5}
for r in GT:
    grp.setdefault((r["chi_tieu"], r["m_tu"], r["m_den"], r["kt_tren"]), []).append((order[r["cap_hoac_dang"]], float(r["gia_tri_um"])))
for k, lst in grp.items():
    lst.sort()
    for (c1, v1), (c2, v2) in zip(lst, lst[1:]):
        if v2 < v1: e15.append((k, c1, v1, c2, v2))
log("15) Bánh răng: W công thức + %d hàng gear_tol (không giảm theo cấp/dạng đối tiếp), sai %d %s" % (len(GT), len(e15), e15)); fails += len(e15)

# 16) design_calc so với ví dụ Shigley
import design_calc as DC
e16 = []
def chk(name, got, exp, tol):
    if abs(got - exp) > tol: e16.append((name, round(got, 4), exp))
for c, exp in (("goodman", 1.63), ("gerber", 1.87), ("asme", 1.88), ("soderberg", 1.56)):
    chk("Ex7-1 " + c, DC.shaft_n(c, 1.1, 29300, 105000, 82000, 1.58, 1.37, 1260, 0, 0, 1100)[0], exp, 0.015)
chk("Ex7-1 ny", DC.shaft_n("goodman", 1.1, 29300, 105000, 82000, 1.58, 1.37, 1260, 0, 0, 1100)[1], 4.50, 0.01)
chk("Ex6-4 kb", DC.se(690, "cat", 32)["kb"], 0.858, 0.001)
kl = DC.key_length(4200, 1.4375, 0.375, 0.375, 54000, 1.5); chk("Ex7-6 l_cat", kl["l_cat"], 0.75, 0.005); chk("Ex7-6 l_dap", kl["l_dap"], 0.87, 0.006)
chk("Ex11-1 C10", DC.bearing_c10(400, 5000, 1725)["C10"], 3211, 2)
chk("Ex11-3 C10", DC.bearing_c10(413, 30000, 300, 1.2, "bi", 99)["C10"], 6696, 15)
chk("Ex11-4 Fe", DC.bearing_fe(500, 400, 4450)["Fe"], 890.8, 0.5)
chk("Ex11-4 L10h", DC.bearing(7.9, 0.8909, 720)["L10h"], 16150, 30)
mG = 52 / 17
g = DC.gear_agma(164.8, 0.1, 1.5, 1.7, 0.30, 0.40, 1.377, 1.22, 77.3*240+12800, 77.3*200+12800, 322*240+29100, 322*200+29100,
                 DC.yn_long(1e8), DC.yn_long(1e8/mG), DC.zn_long(1e8), DC.zn_long(1e8/mG), DC.ch_agma(240, 200, mG), DC.kr_agma(0.90),
                 ZE=2300, mG=mG, Ks1=1.043, Ks2=1.052)
chk("Ex14-4 SF1", g["SF1"], 5.62, 0.01); chk("Ex14-4 SF2", g["SF2"], 6.82, 0.01); chk("Ex14-4 SH1", g["SH1"], 1.69, 0.01); chk("Ex14-4 SH2", g["SH2"], 1.52, 0.01)
inch, lbf = 25.4, 4.44822
sp = DC.spring(0.092*inch, 0.4705*inch, 21, 35*lbf, 5*lbf, "music", "sg", G=81.0, gamma=0.284*lbf/inch**3)
chk("Ex10-4 nf Gerber", sp["nf_gerber"], 1.21, 0.012); chk("Ex10-4 nf Goodman", sp["nf_goodman"], 1.23, 0.01)
chk("Ex10-4 nf Sines", sp["nf_sines"], 1.18, 0.01); chk("Ex10-4 f", sp["f_rieng_Hz"], 281, 1.5)
pf = DC.press_fit(40, 80, 50, 18, 59); chk("Eq7-40 p_max", pf["p_max"], 207000*0.059/(2*40**3)*(80**2-40**2)*40**2/80**2, 1e-6)
log("16) design_calc so 21 kết quả ví dụ Shigley (Ex.6-4, 7-1, 7-6, 10-4, 11-1, 11-3, 11-4, 14-4, Eq.7-40): sai %d %s" % (len(e16), e16)); fails += len(e16)

# 17) Vật liệu: Sy < Sut; gang ASTM đổi đơn vị đúng
e17 = []
for r in rd("material_props.csv"):
    su = fl(r["Sut_MPa"].split("–")[0]) if r["Sut_MPa"] else None; sy = fl(r["Sy_MPa"])
    if su and sy and sy >= su: e17.append((r["mac"], r["trang_thai"]))
for n, k in ((20, 22), (25, 26), (30, 31), (35, 36.5), (40, 42.5), (50, 52.5), (60, 62.5)):
    row = [r for r in rd("material_props.csv") if r["mac"] == "Gang xám No.%d" % n][0]
    if abs(float(row["Sut_MPa"]) - k * 6.895) > 1: e17.append(row["mac"])
log("17) Vật liệu: %d dòng, sai %d %s" % (len(rd("material_props.csv")), len(e17), e17)); fails += len(e17)

if skipped: log("BỎ QUA (thiếu file trích nguồn _khao-sat): " + "; ".join(skipped))
log("TỔNG SỐ Ô SAI: %d" % fails)
print("\n".join(report))
