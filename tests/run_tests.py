# -*- coding: utf-8 -*-
"""Bộ kiểm tự chứa của skill tieu-chuan-co-khi (không cần tài liệu nguồn, không cần thư viện ngoài).

Chạy:  python tests/run_tests.py
  1) verify_all.py ở chế độ tự chứa (bỏ qua kiểm 3, 4, 6 cần file trích nguồn _khao-sat)
  2) kiểm dòng lệnh từng script: mã thoát, chuỗi kết quả mong đợi, đầu ra --json đọc được
  3) kiểm cấu trúc: frontmatter 43 file references, SKILL.md hợp lệ, mọi file được SKILL.md/00_index nhắc tới đều tồn tại
Thoát mã 0 nếu tất cả đạt.
"""
import json, os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SC = os.path.join(ROOT, "scripts")
PY = sys.executable
fails = []

def run(args, cwd=SC):
    p = subprocess.run([PY] + args, cwd=cwd, capture_output=True, text=True, encoding="utf-8")
    return p.returncode, p.stdout + p.stderr

# 1) verify_all
rc, out = run([os.path.join(ROOT, "_sources", "verify_all.py"), SC], cwd=ROOT)
last = [l for l in out.splitlines() if l.startswith("TỔNG SỐ Ô SAI")]
if rc != 0 or not last or not last[-1].endswith(": 0"):
    fails.append("verify_all: " + (last[-1] if last else out[-300:]))
print("1) verify_all:", last[-1] if last else "LỖI")

# 2) dòng lệnh: (lệnh, mã thoát mong đợi, chuỗi phải có)
CASES = [
    (["fit_lookup.py", "40", "H7/g6"], 0, "Smax = 50 µm ; Smin = 9 µm"),
    (["fit_lookup.py", "25", "k6"], 0, "+0,015 / dưới +0,002"),
    (["fit_lookup.py", "1200", "IT8"], 0, "IT8 cho Ø1200: 165 µm"),
    (["fit_lookup.py", "1000", "K9"], 2, "Không có quy định"),
    (["geom_tol.py", "phang", "120", "7"], 0, "16 µm"),
    (["thread_tol.py", "M10", "6H/6g", "15"], 0, "8,862 … 8,994"),
    (["gear_w.py", "3", "50"], 0, "W = 50,8110"),
    (["design_calc.py", "se", "690", "cat", "32"], 0, "kb = 0,8577"),
    (["design_calc.py", "c10", "400", "5000", "1725"], 0, "C10 = 3211"),
    (["design_calc.py", "press_fit", "40", "80", "50", "H7/s6"], 0, "p_max = 114,5"),
]
for args, rc_exp, want in CASES:
    rc, out = run(args)
    ok = rc == rc_exp and want in out
    if not ok: fails.append("%s → rc=%s, thiếu '%s'" % (" ".join(args), rc, want))
JSON_CASES = [
    (["fit_lookup.py", "40", "H7/s6", "--json"], lambda d: d["Nmin_um"] == 18 and d["Nmax_um"] == 59),
    (["geom_tol.py", "daohuongkinh", "30", "7", "--json"], lambda d: d["tol_um"] == 25),
    (["thread_tol.py", "M10", "6g", "--json"], lambda d: abs(d["classes"][0]["d2"][0] - 8.8617) < 1e-3),
    (["design_calc.py", "bolt", "12", "1,75", "8.8", "30", "207000", "207000", "--json"], lambda d: d["Sp"] == 580),
    (["design_calc.py", "shaft_n", "goodman", "1.1", "29300", "105000", "82000", "1.58", "1.37", "1260", "0", "0", "1100", "--json"],
     lambda d: abs(d["n_moi"] - 1.63) < 0.01),
]
for args, check in JSON_CASES:
    rc, out = run(args)
    try:
        ok = rc == 0 and check(json.loads(out))
    except Exception as e:
        ok = False
    if not ok: fails.append("JSON %s → %s" % (" ".join(args), out[:200]))
print("2) dòng lệnh: %d trường hợp văn bản + %d JSON" % (len(CASES), len(JSON_CASES)))

# 3) cấu trúc
REF = os.path.join(ROOT, "references")
n = 0
for d, _, fs in os.walk(REF):
    for f in fs:
        if not f.endswith(".md") or f == "00_index.md": continue
        t = open(os.path.join(d, f), encoding="utf-8").read(); n += 1
        m = re.match(r"---\n(.*?)\n---", t, re.S)
        if not m: fails.append("thiếu frontmatter: " + f); continue
        for k in ("id", "title", "nguon", "trang_thai", "tu_khoa"):
            if not re.search(r"^%s:" % k, m.group(1), re.M): fails.append("%s thiếu khóa %s" % (f, k))
sk = open(os.path.join(ROOT, "SKILL.md"), encoding="utf-8").read()
m = re.match(r"---\nname: ([a-z0-9-]+)\ndescription: (.+?)\n---", sk, re.S)
if not m: fails.append("SKILL.md: frontmatter name/description sai")
elif len(m.group(2)) > 1024: fails.append("SKILL.md: description > 1024 ký tự")
for txt in (sk, open(os.path.join(REF, "00_index.md"), encoding="utf-8").read()):
    for p in set(re.findall(r"`((?:references/)?[A-Z]_[a-z-]+/[A-Za-z0-9_.-]+\.md)`", txt)):
        q = p if p.startswith("references/") else "references/" + p
        if not os.path.exists(os.path.join(ROOT, q)): fails.append("SKILL/00_index trỏ tới file không tồn tại: " + q)
    for p in set(re.findall(r"`scripts/([a-z_]+\.py)", txt)):
        if not os.path.exists(os.path.join(SC, p)): fails.append("script không tồn tại: " + p)
print("3) cấu trúc: %d file references" % n)

print("\nKẾT QUẢ:", "ĐẠT" if not fails else "KHÔNG ĐẠT (%d lỗi)" % len(fails))
for f in fails: print("  -", f)
sys.exit(0 if not fails else 1)
