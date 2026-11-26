#!/usr/bin/env python3
"""W10 70분판 덱 새 장 수치 재현 (2026-11-26) · 입력 = expected_output/ · data/ · out/(학생 실행과 같은 파일)
실행: python3 docs/w10_70min_calc.py  (week10 폴더에서) → 표준 출력 = docs/w10_70min_calc.txt
"""
import csv, json, math, statistics as st, sys
from pathlib import Path
R = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(R / "scripts"))
from fracture_mode import frames

def rows(tag):
    return [{k: float(v) for k, v in r.items()} for r in csv.DictReader(open(R / "expected_output" / tag / "pull.csv"))]
def js(tag, name): return json.loads((R / "expected_output" / tag / name).read_text())

print("== 07 반력 신호 (dry pull.csv · sigma_MPa · 20 스텝 평균)")
d = rows("dry"); s = [r["sigma_MPa"] for r in d]
print(f"rows {len(s)} · min {min(s):.0f} · max {max(s):.0f} · sd(pop) {st.pstdev(s):.0f} · 분리 뒤(disp>5) 평균 {st.mean([r['sigma_MPa'] for r in d if r['disp_A']>5.001]):.1f}")
w = js("dry", "wsep.json"); print(f"평활 피크 {w['sigma_peak_MPa']} @ {w['d_peak_A']} Å · 분리 {w['d_separation_A']} Å")

print("== 08 변형률 기준")
ps = js("dry", "pull_summary.json"); z0, z1 = ps["binder_z_range_A"]
print(f"binder z {z0} ~ {z1} → {z1-z0:.1f} Å · strain_rate {ps['strain_rate_per_s']:.3g} · v/(z range) = {ps['v_A_per_fs']/(z1-z0)*1e15:.3g}")
print(f"10 Å 변위 변형률: 게이지 24 Å → {10/24:.2f} · 막 {z1-z0:.1f} Å → {10/(z1-z0):.2f}")

print("== 09 정속 250 m/s ÷ 권장 상한 10 m/s =", ps["v_m_per_s"] / 10)

print("== 16 에너지 경로")
dE = w["E_sep_kcal_mol"] - w["E_int_kcal_mol"]; n = w["E_window_rows"]
a, b = w["E_sd_int"] / math.sqrt(n), w["E_sd_sep"] / math.sqrt(n)
print(f"ΔE {dE:.1f} kcal/mol → {dE/627.1*694.77:.1f} mJ/m² · sd {w['E_sd_int']} / {w['E_sd_sep']} · n {n} · SE {a:.1f} / {b:.1f} · 합성 {math.hypot(a,b):.1f}")

print("== 20 분리 지점")
for t in ("dry", "wet"):
    ww = js(t, "wsep.json"); print(t, "peak", ww["d_peak_A"], "sep", ww["d_separation_A"], "σp", ww["sigma_peak_MPa"])

print("== 21 석영 근처 바인더 원자 수 (n_binder_near_slab)")
for target in (0, 2, 4, 6, 8, 10):
    r = min(d, key=lambda r: abs(r["disp_A"] - target)); print(f"d {r['disp_A']:.1f} → {int(r['n_binder_near_slab'])}")
fr = js("dry", "fracture.json"); print("slab_top", fr["slab_top_A"], "· in.pull near 경계 17.66 → 띠", round(17.66 - fr["slab_top_A"], 2))

print("== 22 삼각형 끝 변위 = 2 W / σp")
print(f"{2 * w['W_mech_mJ_m2'] * 10 / w['sigma_peak_MPa']:.2f} Å")

print("== 28 물 부착일 γ(1+cosθ) · γ = 71.97 mJ/m² (25 °C · Vargaftik 1983)")
g = 71.97
for th in (0, 30, 90, 120, 180): print(th, round(g * (1 + math.cos(math.radians(th))), 1))

print("== 32 · 33 dry_final.data (timestep 500)")
L = (R / "data" / "dry_final.data").read_text().splitlines()
i = next(k for k, l in enumerate(L) if l.startswith("Atoms")) + 2
at = []
while i < len(L) and L[i].strip():
    p = L[i].split(); at.append((int(p[0]), int(p[1]), int(p[2]), float(p[4]), float(p[5]), float(p[6]))); i += 1
mass = {1: 28.0855, 2: 15.999, 3: 12.011, 4: 12.011, 5: 1.008, 6: 1.008}
Lx, Ly = 24.565, 25.5287
slab = [a for a in at if a[0] <= 540]; top = max(a[5] for a in slab); binder = [a for a in at if a[0] > 540]   # n_slab 540 (pull_summary)
print(f"원자 {len(at)} · 바인더 {len(binder)} · 석영 윗면 {top:.2f} Å")
NA = 6.02214076e23
for k in range(0, 12):
    m = sum(mass[a[2]] for a in binder if top + k <= a[5] < top + k + 1)
    rho = m / NA / (Lx * Ly * 1.0 * 1e-24); print(f"  {k}~{k+1} Å  {rho:.2f} g/cm³")
mols = {}
for a in binder:
    if a[2] == 4: mols.setdefault(a[1], []).append(list(a[3:]))   # 4 = GAFF2 ca(고리 탄소 · 분자당 6)
for pts in mols.values():                                             # x · y 주기 경계 펴기(첫 원자 기준 최소 영상)
    for q in pts[1:]:
        q[0] -= Lx * round((q[0] - pts[0][0]) / Lx); q[1] -= Ly * round((q[1] - pts[0][1]) / Ly)
def normal(pts):
    c = [sum(p[j] for p in pts) / len(pts) for j in range(3)]; X = [[p[j] - c[j] for j in range(3)] for p in pts]
    C = [[sum(x[a] * x[b] for x in X) for b in range(3)] for a in range(3)]
    # 최소 고유값 고유벡터 = 역반복
    v = [0.3, 0.4, 0.86]
    import itertools
    det = lambda M: M[0][0]*(M[1][1]*M[2][2]-M[1][2]*M[2][1])-M[0][1]*(M[1][0]*M[2][2]-M[1][2]*M[2][0])+M[0][2]*(M[1][0]*M[2][1]-M[1][1]*M[2][0])
    def solve(M, b):
        D = det(M); out = []
        for j in range(3):
            Mj = [r[:] for r in M]
            for r in range(3): Mj[r][j] = b[r]
            out.append(det(Mj) / D)
        return out
    M = [[C[a][b] + (1e-6 if a == b else 0) for b in range(3)] for a in range(3)]
    for _ in range(60):
        v = solve(M, v); nv = math.sqrt(sum(x * x for x in v)); v = [x / nv for x in v]
    return c, v
near, far = [], []
for mid, pts in mols.items():
    if len(pts) != 6: continue
    c, nvec = normal(pts); ang = math.degrees(math.acos(min(1, abs(nvec[2]))))
    (near if c[2] - top <= 6 else far).append(ang)
print(f"고리 {len(near)+len(far)} · 6 Å 안 {len(near)}분자 평균 {st.mean(near):.0f}° · 나머지 {len(far)}분자 {st.mean(far):.0f}° · 무작위 기준 {math.degrees(1):.1f}°")

print("== 49 노출률 표 (out/*/pull.dump · fracture_mode.py 규칙 · 격자 · 거리만 바꿈)")
def expo(dump, ns, nw, g, dist, frame=-1):
    fr = frames(dump); step, box, rr = fr[frame]
    at = [(int(r["id"]), float(r["x"]), float(r["y"]), float(r["z"])) for r in rr]
    top = max(z for i, x, y, z in at if i <= ns); Lx, Ly = box[0][1] - box[0][0], box[1][1] - box[1][0]
    nx, ny = int(Lx // g), int(Ly // g); cov = [[False] * ny for _ in range(nx)]
    for i, x, y, z in at:
        if i > ns and top < z <= top + dist: cov[int(((x - box[0][0]) % Lx) // g) % nx][int(((y - box[1][0]) % Ly) // g) % ny] = True
    return 1 - sum(map(sum, cov)) / (nx * ny), step, cov
for tag in ("dry", "wet"):
    dump = R / "out" / tag / "pull.dump"
    if not dump.exists(): print(tag, "덤프 없음"); continue
    ps = js(tag, "pull_summary.json")
    for g in (1.0, 2.0, 4.0):
        print(tag, f"격자 {g:.0f} Å", " · ".join(f"거리 {dd:.0f} → {expo(dump, ps['n_slab'], ps['n_water'], g, dd)[0]:.2f}" for dd in (3.0, 5.0, 7.0)))
    e0, s0, _ = expo(dump, ps["n_slab"], ps["n_water"], 2.0, 5.0, 0); print(tag, f"당기기 전(step {s0}) 2 Å · 5 Å → {e0:.2f}")

# ---- 덱 그림용 자료(docs/w10_70min_deckdata.json) · 위 계산과 같은 입력 ----
D = {}
D["raw_dry"] = [round(r["sigma_MPa"]) for r in d]                               # 07 원시 반력 응력(20 스텝 평균)
D["near_dry"] = [int(r["n_binder_near_slab"]) for r in d]                        # 21 석영 위 7.5 Å 띠 안 바인더 원자 수
D["near_disp"] = [r["disp_A"] for r in d]
hv = [a for a in binder if a[2] in (3, 4)]                                       # 32 측면도 점 = 바인더 탄소(x, z − 윗면)
D["zbin_pts"] = [[round(a[3] % Lx, 1), round(a[5] - top, 1)] for a in hv]
D["zbin_rho"] = []
for k in range(0, 32):
    m = sum(mass[a[2]] for a in binder if top + k <= a[5] < top + k + 1)
    D["zbin_rho"].append(round(m / NA / (Lx * Ly * 1e-24), 3))
D["orient"] = []
for mid, pts in mols.items():
    c, nvec = normal(pts); D["orient"].append([round(c[2] - top, 1), round(math.degrees(math.acos(min(1, abs(nvec[2])))), 1)])
grids = {}
dump = R / "out" / "dry" / "pull.dump"
if dump.exists():
    ps = js("dry", "pull_summary.json")
    for g in (1.0, 2.0, 4.0):
        for dd in (3.0, 5.0, 7.0):
            e, step, cov = expo(dump, ps["n_slab"], ps["n_water"], g, dd)
            grids[f"{int(g)}_{int(dd)}"] = {"e": round(e, 3), "nx": len(cov), "ny": len(cov[0]), "bits": "".join("1" if cov[i][j] else "0" for j in range(len(cov[0])) for i in range(len(cov)))}
D["expgrid_dry_last"] = grids
(R / "docs" / "w10_70min_deckdata.json").write_text(json.dumps(D, ensure_ascii=False, separators=(",", ":")))
print("== 덱 자료 저장: docs/w10_70min_deckdata.json", len(json.dumps(D)), "bytes")
