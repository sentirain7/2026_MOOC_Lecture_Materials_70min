"""W18 70분판 덱 「계산값」 재현 (2026-11-26 · 모듈 W16-W18 검토)
저장소 파일만 읽는다: loop/expected_output/avg_molecule_2target(_ehvi) · week17/expected_output · loop/config/loop.yaml 의 폭(0.02 · 20)
실행: python3 repo/week18/docs/w18_70min_values.py  (repo 위치 기준 경로 · 결과 = 같은 폴더 w18_70min_values.txt)
"""
import csv, json, statistics as st
from pathlib import Path
R = Path(__file__).resolve().parents[2]
A = R / "loop/expected_output/avg_molecule_2target"; E = R / "loop/expected_output/avg_molecule_2target_ehvi"
T_RHO, T_CED, W_RHO, W_CED = 1.018, 354.2, 0.02, 20.0
out = []
def p(*a): out.append(" ".join(str(x) for x in a))
lt = json.loads((A / "lit_targets.json").read_text())
rho, ced = lt["density"]["values"], lt["ced"]["values"]
lv = list(csv.DictReader(open(A / "lit_values.csv", encoding="utf-8")))
p("[06] 밀도 n", len(rho), "중앙값", st.median(rho), "평균", round(st.mean(rho), 4), "범위", min(rho), max(rho), "· CED n", len(ced), "중앙값", st.median(ced))
p("[08] 밀도 폭 안", sum(abs(x - T_RHO) <= W_RHO + 1e-9 for x in rho), "/", len(rho), "· CED 폭 안", sum(abs(x - T_CED) <= W_CED + 1e-9 for x in ced), "/", len(ced))
p("[08] δ ±0.5: (√354.2 + 0.5)² − 354.2 =", round((T_CED ** .5 + .5) ** 2 - T_CED, 1), "· (√354.2 − 0.5)² − 354.2 =", round((T_CED ** .5 - .5) ** 2 - T_CED, 1), "· √354.2 =", round(T_CED ** .5, 2))
for v in (0.94, 1.08):
    r2 = list(rho); r2.remove(v); m = st.median(r2); p(f"[09] 밀도 {v} 빼기 → 중앙값 {m} · 이동 ÷ 폭 {abs(m - T_RHO) / W_RHO:.0%}")
cedrows = [r for r in lv if r["property"] == "ced"]
groups = {"COMPASS 4개": lambda r: "COMPASS" in r["condition"] and "COMPASS II" not in r["condition"], "PCFF": lambda r: "PCFF" in r["condition"], "용해도 시험": lambda r: r["citekey"] == "zhu2019use"}
for g, f in groups.items():
    rest = [float(r["value"]) for r in cedrows if not f(r)]; m = st.median(rest)
    p(f"[09] CED {g} 빼기 (남은 {len(rest)}) → 중앙값 {m:.1f} · 이동 ÷ 폭 {abs(m - T_CED) / W_CED:.2f}")
L = list(csv.DictReader(open(A / "loop_results.csv")))
p("[11] 분자 수", min(int(r["n_mol"]) for r in L), "~", max(int(r["n_mol"]) for r in L), "· 원자", min(int(r["n_atoms"]) for r in L), "~", max(int(r["n_atoms"]) for r in L))
mc = json.loads((A / "model_compare.json").read_text())
for m in ("gp", "rf", "xgb"):
    p(f"[26] {m} RMSE÷폭 밀도 {mc[m]['density']['rmse'] / W_RHO:.1f} · CED {mc[m]['ced']['rmse'] / W_CED:.1f}")
p("[26] rf ÷ 반복 흔들림(±0.005 · ±5):", round(mc["rf"]["density"]["rmse"] / 0.005, 1), round(mc["rf"]["ced"]["rmse"] / 5, 1))
def dd(r): return (float(r["density_gcm3"]) - T_RHO) / W_RHO, (float(r["ced_MJm3"]) - T_CED) / W_CED
p("[27] r0_1 폭 단위 차", [round(x, 2) for x in dd(L[0])])
far = {"CED": 0, "밀도": 0}
for r in L:
    a, b = dd(r); far["CED" if abs(b) > abs(a) else "밀도"] += 1
p("[38] d 를 정한 쪽", far, "· CED 쪽 모두 표적보다 큼:", all(dd(r)[1] > 0 for r in L if abs(dd(r)[1]) > abs(dd(r)[0])), "· 밀도 쪽 모두 작음:", all(dd(r)[0] < 0 for r in L if abs(dd(r)[0]) >= abs(dd(r)[1])))
S = json.loads((A / "state.json").read_text()); md = {r["cand"]: r for r in L}
inr = inc = both = 0
for h in S["history"]:
    for pk in h.get("picks", []):
        r = md[pk["cand"]]; zr = (float(r["density_gcm3"]) - pk["mu"][0]) / pk["sd"][0]; zc = (float(r["ced_MJm3"]) - pk["mu"][1]) / pk["sd"][1]
        inr += abs(zr) <= 1; inc += abs(zc) <= 1; both += abs(zr) <= 1 and abs(zc) <= 1
        if pk["cand"] == "benzene-1x3": p(f"[32] benzene-1x3 z {zr:.2f} · {zc:.2f}")
p("[32] ±1σ 안: 밀도", inr, "· CED", inc, "· 둘 다", both)
Le = list(csv.DictReader(open(E / "loop_results.csv")))
ab = [r for r in Le if r["cand"].startswith("benzene") and r["round"] != "0"]   # 라운드 1 ~ 3 에서 고른 6개 중 알킬벤젠
p("[39] EHVI 알킬벤젠", [r["cand"] for r in ab], "CED", min(float(r["ced_MJm3"]) for r in ab), "~", max(float(r["ced_MJm3"]) for r in ab), "· 밀도", min(float(r["density_gcm3"]) for r in ab), "~", max(float(r["density_gcm3"]) for r in ab),
  "· 폭 배수", round(min(abs(dd(r)[0]) for r in ab), 1), "~", round(max(abs(dd(r)[0]) for r in ab), 1))
w = [float(r["wall_s"]) for r in L]
p("[41] 벽시계", min(w), "~", max(w), "· 12 ÷ 168 =", round(12 / 168, 3), "· 168 × 5 =", 168 * 5, "분")
cand = list(csv.DictReader(open(R / "week17/expected_output/candidates/results.csv")))
pts = [(float(r["density_gcm3"]), float(r["ced_MJm3"])) for r in L + cand]
val = list(csv.DictReader(open(R / "week17/expected_output/validation_results.csv")))
pts += [(float(r["density_gcm3"]), float(r["ced_MJm3"])) for r in val if r["id"] in ("tol100", "dec47", "mnp72")]
p("[48] 계산 수", len(pts), "· 밀도 ≥ 1.0 의 최소 CED", min(c for d, c in pts if d >= 1.0), "· CED ≤ 374.2 의 최대 밀도", max(d for d, c in pts if c <= T_CED + W_CED))
p("[48] 393.5 ÷ 1.06 =", round(393.5 / 1.06, 1), "· ÷ 1.21 =", round(393.5 / 1.21, 1))
p("[47] 12 × 15 =", 12 * 15)
for rid in ("r2_1", "r1_1"):
    pr = A / "runs" / rid / "props.json"
    if pr.exists(): p(f"[49] {rid} {md[[k for k, v in md.items() if v['id'] == rid][0]]['cand']} density_half_diff_pct", json.loads(pr.read_text()).get("density_half_diff_pct"))
def rank(f): return sorted(L, key=f)[0]["cand"]
p("[37] 1위 체비셰프", rank(lambda r: max(abs(x) for x in dd(r))), "· L1", rank(lambda r: sum(abs(x) for x in dd(r))),
  "· CED 폭 40", rank(lambda r: max(abs(dd(r)[0]), abs(dd(r)[1]) / 2)))
txt = "\n".join(out); print(txt); (Path(__file__).with_suffix(".txt")).write_text(txt + "\n", encoding="utf-8")
