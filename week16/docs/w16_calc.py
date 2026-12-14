#!/usr/bin/env python3
"""W16 덱 새 슬라이드 계산값 재현 (표준 라이브러리만 · 2026-11-26)

  python3 docs/w16_calc.py          (week16 폴더에서 실행)

덱 새 슬라이드(05 · 08 · 10 · 14 · 24 · 25 · 47 · 49 · 50 · 52)의 화면 숫자를 저장소 파일에서 다시 계산한다.
scripts/ 는 고치지 않는다. 결과는 docs/w16_calc_result.json 에도 쓴다.
"""
import csv, json, math, statistics as st
from math import comb
from pathlib import Path

W = Path(__file__).resolve().parents[1]
REF = (1.0, 250.0)


def rows(p):
    with open(W / p, encoding="utf-8") as f:
        return list(csv.DictReader(f))


def fnum(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


def front(P):
    S = sorted(P, key=lambda p: (-p[0], -p[1])); F, best = [], -1e18
    for p in S:
        if p[1] > best: F.append(p); best = p[1]
    return F


def hv(F, ref=REF):
    a, prev = 0.0, ref[1]
    for p in sorted(F, key=lambda q: -q[0]):
        if p[0] <= ref[0] or p[1] <= prev: continue
        a += (p[0] - ref[0]) * (p[1] - prev); prev = p[1]
    return a


def pearson(x, y):
    mx, my = st.mean(x), st.mean(y)
    sxy = sum((a - mx) * (b - my) for a, b in zip(x, y)); sxx = sum((a - mx) ** 2 for a in x); syy = sum((b - my) ** 2 for b in y)
    return sxy / math.sqrt(sxx * syy), sxy / sxx


out = {}
C = rows("expected_output/curated612.csv")
K = [float(r["bulk_modulus"]) for r in C]; CED = [float(r["cohesive_energy_density"]) for r in C]
RHO = [float(r["density"]) for r in C]; TT = [float(r["temperature_K"]) for r in C]; EI = [float(r["e_inter_total"]) for r in C]

# 05 목표 쌍: −E_inter ↔ K 기울기 · r · K ↔ CED r
r1, b1 = pearson(K, [-e for e in EI]); r2, _ = pearson(K, CED)
out["05"] = {"n": len(C), "slope_negEinter_per_K": round(b1, 1), "r_K_negEinter": round(r1, 2), "r_K_CED": round(r2, 2)}

# 08 범위: 612행 최소 · 최대 · core672 에 참고 사례 범위 4종 적용
out["08"] = {"range612": {"density": [round(min(RHO), 2), round(max(RHO), 2)], "K": [round(min(K), 2), round(max(K), 2)],
                          "CED": [round(min(CED)), round(max(CED))], "E_inter": [round(min(EI)), round(max(EI))]}}
R = rows("data/core672.csv"); bad = {"CED": 0, "K": 0, "density": 0, "E_inter": 0}
for r in R:
    c, k, d, e = fnum(r["cohesive_energy_density"]), fnum(r["bulk_modulus"]), fnum(r["density"]), fnum(r["e_inter_total"])
    if c is not None and not (50 <= c <= 800): bad["CED"] += 1
    if k is not None and not (0.1 <= k <= 50): bad["K"] += 1
    if d is not None and not (0.5 <= d <= 1.5): bad["density"] += 1
    if e is not None and not (-5000 <= e <= -100): bad["E_inter"] += 1
out["08"]["core672_outside_ref_ranges"] = bad

# 10 큐레이션 전 전선
P618 = [(fnum(r["bulk_modulus"]), fnum(r["cohesive_energy_density"])) for r in R if fnum(r["bulk_modulus"]) is not None and fnum(r["cohesive_energy_density"]) is not None]
F618 = front(P618)
out["10"] = {"n_rows_both": len(P618), "front_n": len(F618), "front": [[float(f"{p[0]:.4g}"), round(p[1], 1)] for p in F618]}

# 14 점별 기여 (pareto.json front)
PJ = json.load(open(W / "expected_output/pareto.json", encoding="utf-8"))
F6 = [(f["K"], f["CED"]) for f in PJ["front"]]; H = hv(F6)
out["14"] = {"hv": round(H, 2), "contrib": [round(H - hv([q for q in F6 if q != p]), 1) for p in F6], "front": F6}

# 15 회차별 HV
out["15"] = {q["n"]: [q["hv"], q["front_n"]] for q in PJ["trajectory"] if q["n"] in (20, 60, 200, 300, 400, 612)}

# 24 제약별 전선 · HV
P = list(zip(K, CED))
def sub(cond):
    S = [p for p, ok in zip(P, cond) if ok]; F = front(S); return {"n": len(S), "front_n": len(F), "hv": round(hv(F), 2), "front": F}
out["24"] = {"none": sub([True] * len(P)), "T_ge_293": sub([t >= 293 for t in TT]), "rho_093_110": sub([0.93 <= d <= 1.10 for d in RHO])}
for k_, v in out["24"].items():
    v["front_T"] = [TT[P.index(p)] for p in v["front"]]

# 25 만족도 기본 1위 (K · CED: 참조점 0 → 612 최댓값 1 · 밀도 0.93 ~ 1.10 안 1 · 밖 0)
def dlin(v, lo, hi): return max(0.0, min(1.0, (v - lo) / (hi - lo)))
best = max(range(len(C)), key=lambda i: dlin(K[i], 1.0, max(K)) * dlin(CED[i], 250, max(CED)) * (1.0 if 0.93 <= RHO[i] <= 1.10 else 0.0))
c = C[best]; out["25"] = {"top": {"binder": c["binder_type"], "additive": c["additive_type"], "aging": c["aging_state"], "T_K": TT[best], "K": round(K[best], 3), "CED": round(CED[best], 1), "rho": round(RHO[best], 3),
                                  "D": round(dlin(K[best], 1.0, max(K)) * dlin(CED[best], 250, max(CED)), 3)}}

# 47 σ 거리 · 전선 진입
E = json.load(open(W / "expected_output/ehvi.json", encoding="utf-8")); F6s = set(F6)
out["47"] = [{"rank": p["rank"], "zK": round((p["true"][0] - p["mu"][0]) / p["sd"][0], 1), "zC": round((p["true"][1] - p["mu"][1]) / p["sd"][1], 1),
              "on_front": tuple(p["true"]) in F6s} for p in E["picks"]]

# 49 부호 쏠림
MV = json.load(open(W / "expected_output/md_vs_exp.json", encoding="utf-8"))
n, k = 28, 26; num = sum(comb(n, j) for j in range(k, n + 1))
out["49"] = {"n_md_lower": MV["density"]["n_md_lower"] if "density" in MV else None, "P_ge_26": num / 2 ** n, "num": num, "den": 2 ** n}

# 50 짝짓기 조건
D = rows("data/density_match28.csv")
meth = {}
for r in D: meth[r["method"] or "(빈칸)"] = meth.get(r["method"] or "(빈칸)", 0) + 1
ns = sum(1 for r in D if r["exp_T_C"].startswith("n/s"))
e293 = [float(r["exp_density"]) for r in D if r["our_T_K"] == "293"]
out["50"] = {"method": meth, "T_not_stated": ns, "n293": len(e293), "range293": [min(e293), max(e293)], "sd293": round(st.stdev(e293), 4),
             "median293": st.median(e293), "per_paper": {}}
for r in D:
    pp = out["50"]["per_paper"].setdefault(r["doi"], []); pp.append(float(r["exp_density"]))
out["50"]["per_paper"] = {k_: [min(v), max(v), len(v)] for k_, v in out["50"]["per_paper"].items()}

# 52 Tg 순위
T8 = rows("data/tg_pairs8.csv"); rj = [r for r in T8 if r["group"] == "rejuvenator"]
out["52"] = {"exp_order": [r["sample"] for r in sorted(rj, key=lambda r: float(r["exp_K"]))], "md_order": [r["sample"] for r in sorted(rj, key=lambda r: float(r["md_K"]))],
             "diff_range": [round(min(float(r["diff_K"]) for r in rj), 1), round(max(float(r["diff_K"]) for r in rj), 1)]}

json.dump(out, open(W / "docs/w16_calc_result.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1, default=str)
print(json.dumps(out, ensure_ascii=False, indent=1, default=str)[:6000])
