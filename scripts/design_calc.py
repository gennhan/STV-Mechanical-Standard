# -*- coding: utf-8 -*-
"""design_calc.py — Công cụ tính nhanh theo Shigley 10th ed. (đơn vị SI: N, mm, MPa, N·mm).

Lệnh dòng:
  Thêm --json vào cuối mọi lệnh để xuất JSON (dùng cho iLogic/macro/MCP).
  python design_calc.py se <Sut> <be_mat> <d> [tai=uon|doc|xoan] [quay=1] [T=20] [tin_cay=50]
        be_mat: mai | cat | can_nong | ren      (Shigley Table 6-2)
  python design_calc.py shaft_d <tieu_chi> <n> <Se> <Sut> <Sy> <Kf> <Kfs> <Ma> <Mm> <Ta> <Tm>
        tieu_chi: goodman | gerber | asme | soderberg   -> đường kính trục (mm)  Eq.(7-8…7-14)
  python design_calc.py shaft_n <tieu_chi> <d> <Se> <Sut> <Sy> <Kf> <Kfs> <Ma> <Mm> <Ta> <Tm>
        -> hệ số an toàn mỏi n và hệ số chảy ny  Eq.(7-7…7-16)
  python design_calc.py key <T> <d> <b> <h> <Sy_then> <n>   -> chiều dài then bằng tối thiểu (cắt, dập)
  python design_calc.py bolt <d> <P> <cap_ben> <l_kep> <E_bl> <E_ct> [K=0.2] [dung_lai=0|1] [ld=0] [P_ngoai=0]
        -> Fi, mômen xiết T, kb, km, C; nếu có tải ngoài/1 bu lông: np, nL, n0, nf (Shigley Ch.8)
  python design_calc.py press_fit <d> <D_mayo> <l> <H7/s6 | Nmin,Nmax µm> [di=0] [Sy_truc] [Sy_mayo]
        -> áp suất, ứng suất, hệ số chảy, mômen truyền T/f, lực ép F/f (cùng vật liệu thép; Shigley 7-8)
  python design_calc.py gear <P_kW> <n1> <m> <b> <z1> <z2> <J1> <J2> <Qv> <HB1> <HB2> <KH> [Ko=1] [N1=1e8] [R=0.99]
        -> ứng suất uốn/tiếp xúc và SF, SH bánh răng trụ răng thẳng thép tôi thể tích cấp 1 (AGMA, Shigley Ch.14)
  python design_calc.py spring <d> <D_tb> <Na> <Fmax> [Fmin=0] [day=music|oqt|hd|crv|crsi] [dau=sg|sq|p|pg] [L0]
        -> C, KB, k, Sut, Ssy, Ls, τ, hệ số an toàn tĩnh/ép sát/mỏi (Zimmerli), ổn định, tần số riêng (Shigley Ch.10)
  python design_calc.py fe <Fr> <Fa> <C0> [V=1]       -> tải tương đương ổ bi đỡ (Table 11-1)
  python design_calc.py c10 <F_D> <L_h> <n_vg_ph> [af=1] [bi|dua] [tin_cay=90]   -> C10 yêu cầu (Eq.11-9)
  python design_calc.py bearing <C_kN> <P_kN> <n_vg_ph> [bi|dua] [tin_cay=90]
        -> tuổi thọ L10 (triệu vòng, giờ) và tuổi thọ ở độ tin cậy yêu cầu (Weibull 3 tham số, Shigley Eq.(11-8),
           tham số hãng 2 Table 11-6: x0 = 0,02; θ = 4,459; b = 1,483 – áp dụng cho C10 định mức 10^6 vòng)
"""
import math, sys

# ---------------- E02 – mỏi ----------------
KA = {"mai": (1.58, -0.085), "cat": (4.51, -0.265), "can_nong": (57.7, -0.718), "ren": (272.0, -0.995)}
KE = {50: 1.000, 90: 0.897, 95: 0.868, 99: 0.814, 99.9: 0.753, 99.99: 0.702, 99.999: 0.659, 99.9999: 0.620}
KD = [(20, 1.000), (50, 1.010), (100, 1.020), (150, 1.025), (200, 1.020), (250, 1.000), (300, 0.975),
      (350, 0.943), (400, 0.900), (450, 0.843), (500, 0.768), (550, 0.672), (600, 0.549)]

def kd_of(T):
    if T <= 20: return 1.0
    for (t1, v1), (t2, v2) in zip(KD, KD[1:]):
        if t1 <= T <= t2: return v1 + (v2 - v1) * (T - t1) / (t2 - t1)
    raise ValueError("Nhiệt độ ngoài bảng 6-4 (≤ 600 °C)")

def se(Sut, finish, d, load="uon", rotating=True, T=20, rel=50, kf=1.0):
    """Giới hạn mỏi chi tiết Se (MPa) – Eq.(6-8), (6-18…6-27)."""
    Sep = 0.5 * Sut if Sut <= 1400 else 700.0
    a, b = KA[finish]; ka = a * Sut ** b
    if load == "doc": kb = 1.0
    else:
        de = d if rotating else 0.370 * d
        if de < 2.79: kb = 1.0
        elif de <= 51: kb = (de / 7.62) ** -0.107
        elif de <= 254: kb = 1.51 * de ** -0.157
        else: raise ValueError("d > 254 mm ngoài phạm vi Eq.(6-20)")
    kc = {"uon": 1.0, "doc": 0.85, "xoan": 0.59}[load]
    kd = kd_of(T); ke = KE[rel]
    return dict(Se=ka * kb * kc * kd * ke * kf * Sep, Sep=Sep, ka=ka, kb=kb, kc=kc, kd=kd, ke=ke, kf=kf)

def sn_curve(Sut, Se):
    """Hằng số a, b của đường S-N (10^3…10^6) – Eq.(6-10…6-15), f từ Eq.(6-10…6-12)."""
    sF = Sut + 345.0; Sep = 0.5 * Sut if Sut <= 1400 else 700.0
    bb = -math.log10(sF / Sep) / math.log10(2e6)
    f = sF / Sut * (2e3) ** bb
    if Sut < 490: f = 0.9
    a = (f * Sut) ** 2 / Se; b = -math.log10(f * Sut / Se) / 3
    return dict(f=f, a=a, b=b)

def fatigue_n(sa, sm, Se, Sut, Sy, crit="goodman"):
    """Hệ số an toàn mỏi n cho σa, σm (đã nhân Kf) – Eq.(6-45…6-48); σm < 0: n = Se/σa."""
    if sm < 0: return Se / sa
    if crit == "soderberg": return 1 / (sa / Se + sm / Sy)
    if crit == "goodman": return 1 / (sa / Se + sm / Sut)
    if crit == "gerber":
        if sm == 0: return Se / sa
        r = sa / Se; q = (sm / Sut) ** 2
        return (-r + math.sqrt(r * r + 4 * q)) / (2 * q)
    if crit == "asme": return 1 / math.sqrt((sa / Se) ** 2 + (sm / Sy) ** 2)
    raise ValueError(crit)

# ---------------- E03 – trục ----------------
def _AB(Kf, Kfs, Ma, Mm, Ta, Tm):
    A = math.sqrt(4 * (Kf * Ma) ** 2 + 3 * (Kfs * Ta) ** 2)
    B = math.sqrt(4 * (Kf * Mm) ** 2 + 3 * (Kfs * Tm) ** 2)
    return A, B

def shaft_n(crit, d, Se, Sut, Sy, Kf, Kfs, Ma, Mm, Ta, Tm):
    A, B = _AB(Kf, Kfs, Ma, Mm, Ta, Tm)
    if crit == "goodman": n = 1 / (16 / (math.pi * d ** 3) * (A / Se + B / Sut))
    elif crit == "soderberg": n = 1 / (16 / (math.pi * d ** 3) * (A / Se + B / Sy))
    elif crit == "gerber":
        n = 1 / (8 * A / (math.pi * d ** 3 * Se) * (1 + math.sqrt(1 + (2 * B * Se / (A * Sut)) ** 2)))
    elif crit == "asme":
        n = 1 / (16 / (math.pi * d ** 3) * math.sqrt(4 * (Kf * Ma / Se) ** 2 + 3 * (Kfs * Ta / Se) ** 2
                                                       + 4 * (Kf * Mm / Sy) ** 2 + 3 * (Kfs * Tm / Sy) ** 2))
    else: raise ValueError(crit)
    smax = math.sqrt((32 * Kf * (Mm + Ma) / (math.pi * d ** 3)) ** 2 + 3 * (16 * Kfs * (Tm + Ta) / (math.pi * d ** 3)) ** 2)
    return n, Sy / smax

def shaft_d(crit, n, Se, Sut, Sy, Kf, Kfs, Ma, Mm, Ta, Tm):
    lo, hi = 0.1, 2000.0                    # giải số: n(d) tăng đơn điệu
    for _ in range(200):
        mid = (lo + hi) / 2
        if shaft_n(crit, mid, Se, Sut, Sy, Kf, Kfs, Ma, Mm, Ta, Tm)[0] < n: lo = mid
        else: hi = mid
    return hi

def key_length(T, d, b, h, Sy, n):
    """Then bằng: F = 2T/d; cắt τ = F/(b l) ≤ 0,577Sy/n; dập σ = F/(l h/2) ≤ Sy/n (Shigley Ex.7-6)."""
    F = 2 * T / d
    l_cat = F * n / (0.577 * Sy * b); l_dap = F * n / (Sy * h / 2)
    return dict(F=F, l_cat=l_cat, l_dap=l_dap, l_min=max(l_cat, l_dap))

# ---------------- E04 – bu lông ----------------
SP = {"4.6": (225, 240, 400), "4.8": (310, 340, 420), "5.8": (380, 420, 520), "8.8": (600, 660, 830),
      "9.8": (650, 720, 900), "10.9": (830, 940, 1040), "12.9": (970, 1100, 1220),   # Sp, Sy, Sut (Shigley Table 8-11)
      "8.8_d16": (580, 640, 800), "5.6": (280, 300, 500), "6.8": (440, 480, 600)}      # JIS B 1051:2014 (MISUMI tr.616)

SE_BOLT = {"8.8": 129.0, "9.8": 140.0, "10.9": 162.0, "12.9": 190.0}   # Table 8-17, ren cán, đã gồm Kf

def bolt(d, P, cls, l, Eb=207000.0, Em=207000.0, K=0.2, reusable=False, ld=0.0, Pext=None):
    """Mối ghép bu lông chịu kéo (Shigley 8-4…8-11). l: chiều dày kẹp; ld: chiều dài thân trơn nằm trong kẹp.
    Pext: tải ngoài trên MỘT bu lông (N), dao động 0 → Pext."""
    dr = d - 1.226869 * P; dp = d - 0.649519 * P
    At = math.pi / 4 * ((dr + dp) / 2) ** 2
    if cls == "8.8" and d <= 16: cls = "8.8_d16"                          # 8.8 d ≤ 16 mm theo JIS B 1051
    Sp, Sy, Sut = SP[cls]; Fp = At * Sp                                   # Eq.(8-32)
    Fi = (0.75 if reusable else 0.90) * Fp                                # Eq.(8-31)
    T = K * Fi * d                                                        # Eq.(8-27)
    Ad = math.pi * d ** 2 / 4; lt = l - ld
    kb = Ad * At * Eb / (Ad * lt + At * ld)                               # Eq.(8-17)
    km = 0.5774 * math.pi * Em * d / (2 * math.log(5 * (0.5774 * l + 0.5 * d) / (0.5774 * l + 2.5 * d)))  # Eq.(8-22)
    C = kb / (kb + km)
    r = dict(At=At, Sp=Sp, Fp=Fp, Fi=Fi, T_Nmm=T, kb=kb, km=km, C=C)
    if Pext:
        r["np"] = Sp * At / (C * Pext + Fi)                                # Eq.(8-28)
        r["nL"] = (Sp * At - Fi) / (C * Pext)                              # Eq.(8-29)
        r["n0"] = Fi / (Pext * (1 - C))                                    # Eq.(8-30)
        if cls in SE_BOLT:
            Se = SE_BOLT[cls]
            r["nf_goodman"] = 2 * Se * (Sut * At - Fi) / (C * Pext * (Sut + Se))   # Eq.(8-48)
    return r

# ---------------- E05 – lắp có độ dôi ----------------
def press_fit(d, do, l, Nmin_um, Nmax_um, di=0.0, Eo=207000.0, nuo=0.292, Ei=207000.0, nui=0.292, Sy_truc=None, Sy_mayo=None):
    """Shigley Eq.(7-39), (7-44…7-49). d, do, di, l: mm; độ dôi theo đường kính µm; E MPa.
    Trả về p_min, p_max (MPa), ứng suất tiếp tuyến lớn nhất, von Mises tại mặt tiếp xúc, T/f và F/f (N·mm, N)."""
    def p_of(delta_mm):
        return delta_mm / (d / Eo * ((do ** 2 + d ** 2) / (do ** 2 - d ** 2) + nuo)
                           + d / Ei * ((d ** 2 + di ** 2) / (d ** 2 - di ** 2) - nui))
    pmin, pmax = p_of(Nmin_um / 1000.0), p_of(Nmax_um / 1000.0)
    st_truc = -pmax * (d ** 2 + di ** 2) / (d ** 2 - di ** 2)          # Eq.(7-44)
    st_mayo = pmax * (do ** 2 + d ** 2) / (do ** 2 - d ** 2)           # Eq.(7-45)
    sr = -pmax                                                         # Eq.(7-46), (7-47)
    vm = lambda a, b: math.sqrt(a * a - a * b + b * b)                 # ứng suất phẳng (σz = 0)
    r = dict(p_min=pmin, p_max=pmax, st_truc=st_truc, st_mayo=st_mayo, vm_truc=vm(st_truc, sr), vm_mayo=vm(st_mayo, sr),
             T_chia_f=math.pi / 2 * pmin * l * d ** 2, F_ep_chia_f=math.pi * pmax * l * d)   # Eq.(7-49), (7-48)
    if Sy_truc: r["ny_truc"] = Sy_truc / r["vm_truc"]
    if Sy_mayo: r["ny_mayo"] = Sy_mayo / r["vm_mayo"]
    return r

# ---------------- E07 – bánh răng trụ răng thẳng (AGMA 2001-D04 / 2101-D04 theo Shigley Ch.14) ----------------
def kv_agma(Qv, V):
    """Eq.(14-27), (14-28) – V (m/s)."""
    B = 0.25 * (12 - Qv) ** (2.0 / 3.0); A = 50 + 56 * (1 - B)
    return ((A + math.sqrt(200 * V)) / A) ** B

def st_through(HB, grade=1):    # Fig.14-2 (MPa)
    return 0.533 * HB + 88.3 if grade == 1 else 0.703 * HB + 113

def sc_through(HB, grade=1):    # Fig.14-5 (MPa)
    return 2.22 * HB + 200 if grade == 1 else 2.41 * HB + 237

def kr_agma(R):                 # Table 14-10 / Eq.(14-38)
    tab = {0.9999: 1.50, 0.999: 1.25, 0.99: 1.00, 0.90: 0.85, 0.50: 0.70}
    if R in tab: return tab[R]
    return 0.658 - 0.0759 * math.log(1 - R) if R < 0.99 else 0.50 - 0.109 * math.log(1 - R)

def ch_agma(HBp, HBg, mG):      # Eq.(14-36), bánh răng (bánh lớn) tôi thể tích
    r = HBp / HBg
    A = 0.0 if r < 1.2 else (0.00698 if r > 1.7 else 8.98e-3 * r - 8.29e-3)
    return 1.0 + A * (mG - 1.0)

def zi_spur(mG, phi=20.0):      # Eq.(14-23), mN = 1, bánh răng ngoài
    f = math.radians(phi); return math.cos(f) * math.sin(f) / 2 * mG / (mG + 1)

def yn_long(N): return 1.3558 * N ** -0.0178    # Fig.14-14, N > 10^7 (đường trên – Shigley Ex.14-4)
def zn_long(N): return 1.4488 * N ** -0.023     # Fig.14-15, N > 10^7

def gear_agma(Wt, m, b, d1, J1, J2, Kv, KH, St1, St2, Sc1, Sc2, YN1, YN2, ZN1, ZN2, CH, KR,
              ZE=191.0, ZI=None, mG=None, Ko=1.0, Ks1=1.0, Ks2=1.0, KB=1.0, KT=1.0, ZR=1.0):
    """σ = Wt·Ko·Kv·Ks·KH·KB/(b·m·YJ) (14-15); σc = ZE·[Wt·Ko·Kv·Ks·KH·ZR/(d1·b·ZI)]^½ (14-16);
    SF = St·YN/(KT·KR)/σ (14-41); SH = Sc·ZN·CH/(KT·KR)/σc (14-42). Đơn vị nhất quán (N, mm, MPa)."""
    if ZI is None: ZI = zi_spur(mG)
    s1 = Wt * Ko * Kv * Ks1 * KH * KB / (b * m * J1); s2 = Wt * Ko * Kv * Ks2 * KH * KB / (b * m * J2)
    c1 = ZE * math.sqrt(Wt * Ko * Kv * Ks1 * KH * ZR / (d1 * b * ZI))
    c2 = ZE * math.sqrt(Wt * Ko * Kv * Ks2 * KH * ZR / (d1 * b * ZI))
    return dict(sigma1=s1, sigma2=s2, SF1=St1 * YN1 / (KT * KR) / s1, SF2=St2 * YN2 / (KT * KR) / s2,
                sigma_c1=c1, sigma_c2=c2, SH1=Sc1 * ZN1 / (KT * KR) / c1, SH2=Sc2 * ZN2 * CH / (KT * KR) / c2, ZI=ZI)

def gear_si(P_kW, n1, m, b, z1, z2, J1, J2, Qv, HB1, HB2, KH, Ko=1.0, N1=1e8, R=0.99, grade=1):
    """Bánh răng trụ răng thẳng thép tôi thể tích, α = 20°, Ks = 1, KB = 1, ZE = 191 √MPa (thép–thép)."""
    d1 = m * z1; mG = z2 / z1; V = math.pi * d1 * n1 / 60000.0; Wt = 1000.0 * P_kW / V
    if N1 / mG < 1e7: raise ValueError("Số chu kỳ < 10^7: chọn YN, ZN theo Fig.14-14/14-15 rồi dùng hàm gear_agma")
    r = gear_agma(Wt, m, b, d1, J1, J2, kv_agma(Qv, V), KH, st_through(HB1, grade), st_through(HB2, grade),
                  sc_through(HB1, grade), sc_through(HB2, grade), yn_long(N1), yn_long(N1 / mG),
                  zn_long(N1), zn_long(N1 / mG), ch_agma(HB1, HB2, mG), kr_agma(R), mG=mG, Ko=Ko)
    r.update(V_mps=V, Wt_N=Wt, Kv=kv_agma(Qv, V)); return r

# ---------------- E08 – lò xo nén xoắn trụ (Shigley Ch.10) ----------------
SPRING_WIRE = {   # Table 10-4 (A MPa·mm^m, m, d_min, d_max mm) + Table 10-6 tỷ lệ Ssy/Sut trước khử lún + G (GPa, Table 10-5)
    "music":  (2211, 0.145, 0.10, 6.5, 0.45, 81.0),    # dây đàn A228 (G lấy 81,0 GPa cho d 1,6–3,2 mm)
    "oqt":    (1855, 0.187, 0.5, 12.7, 0.50, 77.2),    # dây tôi dầu + ram A229 (G theo A239 trong Table 10-5)
    "hd":     (1783, 0.190, 0.7, 12.7, 0.45, 79.3),    # dây kéo cứng A227 (G 79,3 GPa cho d 1,6–3,2 mm)
    "crv":    (2005, 0.168, 0.8, 11.1, 0.50, 77.2),    # Cr-V A232
    "crsi":   (1974, 0.108, 1.6, 9.5, 0.50, 77.2),     # Cr-Si A401
}

def spring(d, D, Na, Fmax, Fmin=0.0, wire="music", ends="sg", L0=None, alpha=0.5, G=None, gamma=7.65e-5):
    """Lò xo nén: d, D (đường kính trung bình) mm; F N; gamma = trọng lượng riêng N/mm³ (thép các-bon 76,5 kN/m³ – Table A-5)."""
    A, m, dmin, dmax, kssy, Gw = SPRING_WIRE[wire]
    if not (dmin <= d <= dmax): raise ValueError("d ngoài phạm vi Table 10-4 cho loại dây này")
    G = (G or Gw) * 1000.0
    C = D / d; KB = (4 * C + 2) / (4 * C - 3)                     # Eq.(10-1), (10-5)
    k = d ** 4 * G / (8 * D ** 3 * Na)                             # Eq.(10-9)
    Sut = A / d ** m; Ssy = kssy * Sut; Ssu = 0.67 * Sut           # Eq.(10-14), Table 10-6, Eq.(10-30)
    Ne = {"p": 0, "pg": 1, "sq": 2, "sg": 2}[ends]; Nt = Na + Ne
    Ls = {"p": d * (Nt + 1), "pg": d * Nt, "sq": d * (Nt + 1), "sg": d * Nt}[ends]   # Table 10-1
    tau = lambda F: KB * 8 * F * D / (math.pi * d ** 3)            # Eq.(10-7)
    r = dict(C=C, KB=KB, k=k, Sut=Sut, Ssy=Ssy, Nt=Nt, Ls=Ls, tau_max=tau(Fmax), n_tinh=Ssy / tau(Fmax))
    if L0:
        Fs = k * (L0 - Ls); r.update(Fs=Fs, tau_s=tau(Fs), ns_khi_ep_sat=Ssy / tau(Fs), xi=Fs / Fmax - 1,
                                     L0_max_on_dinh=2.63 * D / alpha)  # Eq.(10-13), (10-17), (10-21)
    Fa, Fm = (Fmax - Fmin) / 2, (Fmax + Fmin) / 2
    ta, tm = tau(Fa), tau(Fm)
    if ta > 0:
        Ssa_z, Ssm_z = 241.0, 379.0                                # Zimmerli, không phun bi – Eq.(10-28)
        rr = ta / tm
        Sse_g = Ssa_z / (1 - (Ssm_z / Ssu) ** 2)
        Ssa_g = rr ** 2 * Ssu ** 2 / (2 * Sse_g) * (-1 + math.sqrt(1 + (2 * Sse_g / (rr * Ssu)) ** 2))
        Sse_go = Ssa_z / (1 - Ssm_z / Ssu); Ssa_go = rr * Sse_go * Ssu / (rr * Ssu + Sse_go)
        r.update(tau_a=ta, tau_m=tm, nf_gerber=Ssa_g / ta, nf_goodman=Ssa_go / ta, nf_sines=Ssa_z / ta)
    W = math.pi ** 2 * d ** 2 * D * Na * gamma / 4                 # Eq.(10-27)
    r["f_rieng_Hz"] = 0.5 * math.sqrt(k * 9810.0 / W)              # Eq.(10-25), hai đầu tì lên mặt phẳng
    return r

# ---------------- E06 – ổ lăn ----------------
def bearing(C, P, n, kind="bi", rel=90):
    a = 3.0 if kind == "bi" else 10.0 / 3.0
    L10 = (C / P) ** a                     # triệu vòng
    Lh = L10 * 1e6 / (60 * n)
    # Weibull 3 tham số – Shigley Eq.(11-8), Table 11-6 hãng 2: x0 = 0,02; θ − x0 = 4,439; b = 1,483 (x = L/L10)
    R = rel / 100.0
    x = 1.0 if rel == 90 else 0.02 + 4.439 * (math.log(1 / R)) ** (1 / 1.483)   # R = 0,90: đúng bằng L10 (Shigley tr.570)
    return dict(L10_Mrev=L10, L10h=Lh, L_R_Mrev=L10 * x, L_Rh=Lh * x, he_so_tin_cay=x)

T11_1 = [(0.014, 0.19, 2.30), (0.021, 0.21, 2.15), (0.028, 0.22, 1.99), (0.042, 0.24, 1.85), (0.056, 0.26, 1.71),
         (0.070, 0.27, 1.63), (0.084, 0.28, 1.55), (0.110, 0.30, 1.45), (0.17, 0.34, 1.31), (0.28, 0.38, 1.15),
         (0.42, 0.42, 1.04), (0.56, 0.44, 1.00)]          # Shigley Table 11-1: Fa/C0, e, Y2 (X2 = 0,56)

def bearing_fe(Fr, Fa, C0, V=1.0):
    """Tải tương đương ổ bi đỡ – Shigley Eq.(11-12), Table 11-1 (nội suy tuyến tính). V = 1 vòng trong quay, 1,2 vòng ngoài quay."""
    q = max(Fa / C0, 0.014)
    if q > 0.56: raise ValueError("Fa/C0 > 0,56 ngoài Table 11-1")
    for (q1, e1, y1), (q2, e2, y2) in zip(T11_1, T11_1[1:]):
        if q1 <= q <= q2:
            t = (q - q1) / (q2 - q1); e = e1 + t * (e2 - e1); Y = y1 + t * (y2 - y1); break
    if Fa / (V * Fr) <= e: return dict(e=e, X=1.0, Y=0.0, Fe=V * Fr)
    return dict(e=e, X=0.56, Y=Y, Fe=0.56 * V * Fr + Y * Fa)

def bearing_c10(FD, Lh, n, af=1.0, kind="bi", rel=90, x0=0.02, th_x0=4.439, b=1.483, LR=1e6):
    """Tải động yêu cầu C10 – Shigley Eq.(11-9) (dạng chính xác ln(1/R))."""
    a = 3.0 if kind == "bi" else 10.0 / 3.0
    xD = 60.0 * Lh * n / LR
    den = 1.0 if rel == 90 else x0 + th_x0 * math.log(1 / (rel / 100.0)) ** (1 / b)   # R = 0,90 → mẫu số = 1 (Eq.11-3)
    return dict(xD=xD, C10=af * FD * (xD / den) ** (1 / a))

def _f(v): return ("%.4g" % v).replace(".", ",")

if __name__ == "__main__":
    try: sys.stdout.reconfigure(encoding="utf-8")  # Windows: pipe (iLogic/MCP) không lỗi tiếng Việt
    except Exception: pass
    AS_JSON = "--json" in sys.argv; a = [x for x in sys.argv[1:] if x != "--json"]
    if not a: print(__doc__); sys.exit(1)
    def out(r, unit=""):
        if AS_JSON:
            import json; print(json.dumps(r, ensure_ascii=False)); return
        print("; ".join("%s = %s" % (k, _f(v)) for k, v in r.items()), unit)
    c = a[0]; num = lambda s: float(s.replace(",", "."))
    if c == "se":
        r = se(num(a[1]), a[2], num(a[3]), a[4] if len(a) > 4 else "uon", (a[5] != "0") if len(a) > 5 else True,
               num(a[6]) if len(a) > 6 else 20, num(a[7]) if len(a) > 7 else 50)
        out(r, "(MPa)")
        s = sn_curve(num(a[1]), r["Se"])
        if AS_JSON: out(s)
        else: print("Đường S-N: f = %s; a = %s MPa; b = %s" % (_f(s["f"]), _f(s["a"]), _f(s["b"])))
    elif c in ("shaft_d", "shaft_n"):
        v = [num(x) for x in a[2:]]
        if c == "shaft_d":
            dmin = shaft_d(a[1], *v)
            if AS_JSON: out(dict(tieu_chi=a[1], d_min=dmin))
            else: print("d_min = %s mm (%s)" % (_f(dmin), a[1]))
        else:
            n, ny = shaft_n(a[1], *v)
            if AS_JSON: out(dict(tieu_chi=a[1], n_moi=n, n_chay=ny))
            else: print("n_mỏi = %s (%s); n_chảy = %s" % (_f(n), a[1], _f(ny)))
    elif c == "key":
        r = key_length(*[num(x) for x in a[1:7]]); out(r, "(N, mm)")
    elif c == "bolt":
        r = bolt(num(a[1]), num(a[2]), a[3], num(a[4]), num(a[5]), num(a[6]), num(a[7]) if len(a) > 7 else 0.2,
                 (a[8] == "1") if len(a) > 8 else False, num(a[9]) if len(a) > 9 else 0.0,
                 num(a[10]) if len(a) > 10 and num(a[10]) > 0 else None)
        out(r)
    elif c == "press_fit":
        d_, do_, l_ = num(a[1]), num(a[2]), num(a[3])
        if "/" in a[4]:
            import fit_lookup
            h, sh = a[4].split("/"); fr = fit_lookup.fit(d_, h, sh); nmin, nmax = fr["Nmin_um"], fr["Nmax_um"]
        else:
            nmin, nmax = [num(x) for x in a[4].split(";")] if ";" in a[4] else [float(x) for x in a[4].replace(" ", "").split(",")]
        if nmin <= 0: print("Cảnh báo: độ dôi nhỏ nhất ≤ 0 – lắp ghép không bảo đảm truyền mômen bằng ma sát")
        r = press_fit(d_, do_, l_, nmin, nmax, num(a[5]) if len(a) > 5 else 0.0,
                      Sy_truc=num(a[6]) if len(a) > 6 else None, Sy_mayo=num(a[7]) if len(a) > 7 else None)
        r = dict(Nmin_um=nmin, Nmax_um=nmax, **r)
        if not AS_JSON: print("Độ dôi Nmin = %s µm; Nmax = %s µm" % (_f(nmin), _f(nmax)))
        out(r, "(MPa, N·mm, N)")
    elif c == "gear":
        v = [num(x) for x in a[1:13]]
        r = gear_si(*v[:12], Ko=num(a[13]) if len(a) > 13 else 1.0, N1=num(a[14]) if len(a) > 14 else 1e8,
                    R=num(a[15]) if len(a) > 15 else 0.99)
        out(r, "(N, mm, MPa)")
    elif c == "spring":
        r = spring(num(a[1]), num(a[2]), num(a[3]), num(a[4]), num(a[5]) if len(a) > 5 else 0.0,
                   a[6] if len(a) > 6 else "music", a[7] if len(a) > 7 else "sg", num(a[8]) if len(a) > 8 else None)
        out(r, "(N, mm, MPa)")
    elif c == "fe":
        r = bearing_fe(num(a[1]), num(a[2]), num(a[3]), num(a[4]) if len(a) > 4 else 1.0)
        out(r)
    elif c == "c10":
        r = bearing_c10(num(a[1]), num(a[2]), num(a[3]), num(a[4]) if len(a) > 4 else 1.0, a[5] if len(a) > 5 else "bi",
                        num(a[6]) if len(a) > 6 else 90)
        out(r, "(cùng đơn vị lực với F_D)")
    elif c == "bearing":
        r = bearing(num(a[1]), num(a[2]), num(a[3]), a[4] if len(a) > 4 else "bi", num(a[5]) if len(a) > 5 else 90)
        out(r)
    else:
        print(__doc__)
