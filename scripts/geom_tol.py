# -*- coding: utf-8 -*-
"""geom_tol.py — Tra trị số dung sai hình dạng, vị trí theo cấp chính xác 3…12
(NĐT – Sổ tay dung sai lắp ghép, Bảng 2.7, 2.11, 2.15, 2.21; TCVN 384-93 [KN]).

Cách dùng:
  python geom_tol.py <nhom> <kich_thuoc_mm> <cap>
  nhom: phang | thang | tru | tron | profin | songsong | vuonggoc | nghieng | daomatmut
        | daohuongkinh | dongtruc | doixung | giaotruc
  Ví dụ: python geom_tol.py phang 120 7      -> 16 µm
         python geom_tol.py dongtruc 40 7    -> 30 µm (tính theo đường kính)
Kích thước danh nghĩa xem chú thích B02 (chiều dài phần chuẩn / đường kính bề mặt).
Khoảng: 'trên' < D <= 'đến'.
"""
import csv, os, sys
_F = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data", "geom_tol_grade.csv")
MAP = {"phang": "phang_thang", "thang": "phang_thang",
       "tru": "tru_tron_profin", "tron": "tru_tron_profin", "profin": "tru_tron_profin",
       "songsong": "songsong_vuonggoc_nghieng_daomatmut", "vuonggoc": "songsong_vuonggoc_nghieng_daomatmut",
       "nghieng": "songsong_vuonggoc_nghieng_daomatmut", "daomatmut": "songsong_vuonggoc_nghieng_daomatmut",
       "daohuongkinh": "daohuongkinh_dongtruc_doixung_giaotruc", "dongtruc": "daohuongkinh_dongtruc_doixung_giaotruc",
       "doixung": "daohuongkinh_dongtruc_doixung_giaotruc", "giaotruc": "daohuongkinh_dongtruc_doixung_giaotruc"}
ROWS = list(csv.DictReader(open(_F, encoding="utf-8")))

def geom_tol(kind, D, grade):
    if kind not in MAP: raise ValueError("Nhóm không hợp lệ: %s" % kind)
    if not 3 <= grade <= 12: raise ValueError("Chỉ có cấp 3…12 trong nguồn")
    for r in ROWS:
        if r["nhom"] == MAP[kind] and float(r["tren_mm"]) < D <= float(r["den_mm"]):
            return float(r["cap%d" % grade])
    raise ValueError("Kích thước %g mm ngoài phạm vi bảng" % D)

if __name__ == "__main__":
    try: sys.stdout.reconfigure(encoding="utf-8")  # Windows: pipe (iLogic/MCP) không lỗi tiếng Việt
    except Exception: pass
    as_json = "--json" in sys.argv; argv = [x for x in sys.argv if x != "--json"]
    if len(argv) != 4: print(__doc__); sys.exit(1)
    k, D, g = argv[1], float(argv[2].replace(",", ".")), int(argv[3])
    try:
        v = geom_tol(k, D, g)
        if as_json:
            import json; print(json.dumps(dict(kind=k, D=D, grade=g, tol_um=v), ensure_ascii=False)); sys.exit(0)
        print("Dung sai %s, kích thước %g mm, cấp %d: %g µm = %s mm" % (k, D, g, v, ("%g" % (v/1000)).replace(".", ",")))
    except ValueError as e:
        if as_json:
            import json; print(json.dumps(dict(error=str(e)), ensure_ascii=False)); sys.exit(2)
        print("LỖI:", e); sys.exit(2)
