#!/usr/bin/env python3
"""W03 70분판 새 장 수치 재현 (덱 06 ~ 52장 · 저장소 상수 + CODATA 2018 · 실행: week03 폴더에서 python3 docs/w03_70min_numbers.py)

저장소 상수만 쓴다
  - scripts/lj_verlet.py : ε 0.109 kcal/mol · σ 3.40 Å · m 12.011 · 모형 C–C 결합 K 478.4 · μ 6.0055 · k_B 0.0019872 · 환산 4.184e-4
  - ../week04/data/Toluene_gaff2.json : 톨루엔 GAFF2 결합 K · r0
  - 톨루엔 밀도 0.86238 g/cm³ (NIST 실측 · repo/mdworkflow/README.md)
CODATA 2018 : k_B 1.380649e-23 J/K · h 6.62607015e-34 J s · u 1.66053906660e-27 kg · N_A 6.02214076e23 · c 2.99792458e10 cm/s
결과 → docs/w03_70min_numbers.json (덱 · 노트 · 평가문항의 근거 값)
"""
import json, math, sys
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE / "scripts"))
import lj_verlet as LV

KB_J, H, AMU, NA, C_CM = 1.380649e-23, 6.62607015e-34, 1.66053906660e-27, 6.02214076e23, 2.99792458e10
CONV, KB, EPS, SIG, M = LV.CONV, LV.KB, LV.EPS, LV.SIG, LV.M
K_CC, MU_CC, X0 = 478.4, LV.M / 2, 0.10
out = {}

# 06 원자 수 감각 (톨루엔 C7H8 · 원자 15)
rho, Mw = 0.86238, 7 * 12.011 + 8 * 1.008
n_cm3 = rho / Mw * NA * 15
out["06_atoms"] = {"molar_mass": round(Mw, 2), "atoms_per_cm3": float(f"{n_cm3:.3e}"), "atoms_per_um3": float(f"{n_cm3 * 1e-12:.3e}"),
                   "atoms_per_nm3": round(n_cm3 * 1e-21, 1), "atoms_10nm_box": round(n_cm3 * 1e-18, -2)}

# 07 · 08 · 22 톨루엔 GAFF2 결합 (E = K (r − r0)² → 용수철 상수 2K)
ff = json.loads((HERE.parent / "week04" / "data" / "Toluene_gaff2.json").read_text())
mass = {"ca": 12.011, "c3": 12.011, "ha": 1.008, "hc": 1.008}
bonds = {}
for b in ff["bond_types"]:
    a1, a2 = b["key"].split("-"); mu = mass[a1] * mass[a2] / (mass[a1] + mass[a2])
    w = math.sqrt(2 * b["k"] * CONV / mu)                        # rad/fs
    T = 2 * math.pi / w; nu = 1 / (T * 1e-15); wn = nu / C_CM
    bonds[b["key"]] = {"r0": b["r0"], "K": b["k"], "mu": round(mu, 3), "period_fs": round(T, 1), "wavenumber_cm-1": round(wn), "hnu_over_kT_300K": round(H * nu / (KB_J * 300), 1)}
out["07_22_toluene_bonds"] = bonds

# 08 모형 C–C 주기 · 시험 하중 10 rad/s
w_cc = math.sqrt(2 * K_CC * CONV / MU_CC)
out["08_times"] = {"model_CC_period_fs": round(2 * math.pi / w_cc, 1), "load_10rad_s_period_s": round(2 * math.pi / 10, 3)}

# 09 에너지 눈금
kT = KB * 300
out["09_fill_55_300_1000K"] = {str(T): {"kT": round(KB * T, 3), "eps_over_kT": round(EPS / (KB * T), 3), "thermal_stretch_A": round(math.sqrt(KB * T / K_CC), 3)} for T in (round(EPS / KB, 1), 300, 1000)}
out["09_energy"] = {"kT_300K": round(kT, 3), "eps_over_kT": round(EPS / kT, 3), "bond_0.1A_kcal": round(K_CC * 0.01, 2), "bond_0.1A_over_kT": round(K_CC * 0.01 / kT, 1),
                    "thermal_stretch_A": round(math.sqrt(kT / K_CC), 4), "thermal_stretch_pct_of_1.387": round(100 * math.sqrt(kT / K_CC) / 1.387, 1), "T_eps_equals_kT_K": round(EPS / KB, 1)}

# 10 · 47 속력 (맥스웰–볼츠만)
def vmean(m, T): return math.sqrt(8 * KB_J * T / (math.pi * m * AMU))
def vmp(m, T): return math.sqrt(2 * KB_J * T / (m * AMU))
out["10_speed"] = {"C_mean_300_m_s": round(vmean(12.011, 300)), "H_mean_300_m_s": round(vmean(1.008, 300)), "C_mean_A_fs": round(vmean(12.011, 300) * 1e-5, 4),
                   "C_1fs_move_pct_of_1.387": round(100 * vmean(12.011, 300) * 1e-5 / 1.387, 2)}
out["47_vmp"] = {"C_100": round(vmp(12.011, 100)), "C_300": round(vmp(12.011, 300)), "C_600": round(vmp(12.011, 600)), "H_300": round(vmp(1.008, 300))}

# 21 열 드브로이 파장 Λ = h / √(2π m kT)
def lam(m, T): return H / math.sqrt(2 * math.pi * m * AMU * KB_J * T) * 1e10
out["21_debroglie_A"] = {f"{el}_{T}K": round(lam(m, T), 2) for el, m in (("H", 1.008), ("C", 12.011), ("O", 15.999), ("Ar", 39.948)) for T in (100, 300, 600)}

# 29 LJ 환산 단위
tau = SIG * math.sqrt(M / (EPS * CONV))
out["29_reduced"] = {"T_unit_K": round(EPS / KB, 1), "tau_fs": round(tau), "T300_reduced": round(300 / (EPS / KB), 2), "T0_0.3_K": round(0.3 * EPS / KB), "T0_1.2_K": round(1.2 * EPS / KB)}

# 32 장벽
out["32_barrier"] = {"e5": round(math.exp(5), 1), "e10": float(f"{math.exp(10):.2e}"), "e20": float(f"{math.exp(20):.2e}"), "5kT_kcal": round(5 * kT, 1), "10kT_kcal": round(10 * kT, 2), "20kT_kcal": round(20 * kT, 1)}

# 36 · 37 · 38 · 42 적분법 비교 (모형 C–C 결합 · Δt 1 fs · 초기 신장 0.10 Å · 발산 |x| > 5 Å)
def acc(x): return -2 * K_CC * x * CONV / MU_CC
def energy(x, v): return 0.5 * MU_CC * v * v / CONV + K_CC * x * x
E0 = energy(X0, 0.0)
def run(method, dt, tmax):
    x, v, errmax, n = X0, 0.0, 0.0, int(round(tmax / dt)); t_div = None
    for i in range(n):
        if method == "euler":
            x, v = x + v * dt, v + acc(x) * dt
        elif method == "rk4":
            k1x, k1v = v, acc(x); k2x, k2v = v + 0.5 * dt * k1v, acc(x + 0.5 * dt * k1x)
            k3x, k3v = v + 0.5 * dt * k2v, acc(x + 0.5 * dt * k2x); k4x, k4v = v + dt * k3v, acc(x + dt * k3x)
            x += dt / 6 * (k1x + 2 * k2x + 2 * k3x + k4x); v += dt / 6 * (k1v + 2 * k2v + 2 * k3v + k4v)
        else:
            v += 0.5 * acc(x) * dt; x += v * dt; v += 0.5 * acc(x) * dt
        errmax = max(errmax, abs(energy(x, v) - E0) / E0)
        if abs(x) > 5 and t_div is None: t_div = (i + 1) * dt; break
    return {"max_rel_err": round(errmax, 4), "final_rel_E": round(energy(x, v) / E0, 4), "diverged_at_fs": t_div}
T_cc = 2 * math.pi / w_cc
x, v = X0, 0.0; nper = int(round(T_cc))
for i in range(nper): x, v = x + v * 1.0, v + acc(x) * 1.0
out["36_37_integrators"] = {
    "euler_energy_ratio_per_period": round(energy(x, v) / E0, 1), "euler": run("euler", 1.0, 1000),
    "rk4_300fs": run("rk4", 1.0, 300), "rk4_10ps": run("rk4", 1.0, 10000), "rk4_100ps": run("rk4", 1.0, 100000),
    "verlet_300fs": run("verlet", 1.0, 300), "verlet_10ps": run("verlet", 1.0, 10000), "verlet_100ps": run("verlet", 1.0, 100000),
    "rk4_dt4_300fs": run("rk4", 4.0, 300)}

def reverse(method, n, dt=1.0):
    x, v = X0, 0.0
    def stp(x, v):
        if method == "euler": return x + v * dt, v + acc(x) * dt
        v += 0.5 * acc(x) * dt; x += v * dt; v += 0.5 * acc(x) * dt; return x, v
    for _ in range(n): x, v = stp(x, v)
    v = -v
    for _ in range(n): x, v = stp(x, v)
    return abs(x - X0)
out["38_reversibility_A"] = {"verlet_1000": float(f"{reverse('verlet', 1000):.1e}"), "euler_50": round(reverse("euler", 50), 1)}

def verlet_period(dt):
    c = 1 - (w_cc * dt) ** 2 / 2; return 2 * math.pi * dt / math.acos(c)
out["42_verlet_period_fs"] = {str(dt): {"period": round(verlet_period(dt), 2), "pct": round(100 * (verlet_period(dt) / T_cc - 1), 1)} for dt in (1, 4, 6)}

# 18 · 27 · 48 lj_energy.csv (노트북 02 결과)
arr = np.loadtxt(HERE / "expected_output" / "lj_energy.csv", delimiter=",", skiprows=1)
Kc, Uc, Ec, Tc = arr[:, 2], arr[:, 3], arr[:, 4], arr[:, 5]
out["18_27_48_energy_csv"] = {"rows": len(arr), "K_min": round(Kc.min(), 1), "K_max": round(Kc.max(), 1), "U_min": round(Uc.min(), 1), "U_max": round(Uc.max(), 1),
                              "E_min": round(Ec.min(), 4), "E_max": round(Ec.max(), 4), "K_std": round(Kc.std(), 2), "U_std": round(Uc.std(), 2),
                              "U_mean": round(Uc.mean(), 2), "K_mean": round(Kc.mean(), 2), "T_mean": round(Tc.mean(), 1),
                              "equipartition_K_from_T": round(64 * 3 * 0.5 * KB * Tc.mean(), 1)}

# 49 초기값 민감도 (lj_fluid 와 같은 계 · 원자 0 의 x 만 1e-8 Å 이동 · 20,000 스텝)
def fluid_pair(steps=20000, delta=1e-8, n_side=4, rho=0.012, T0=300.0, dt=1.0, rc=8.5, seed=1):
    rng = np.random.default_rng(seed); N = n_side ** 3; L = (N / rho) ** (1 / 3)
    g = np.arange(n_side) * L / n_side
    pos = np.array(np.meshgrid(g, g, g, indexing="ij")).reshape(3, -1).T + L / n_side / 2
    vel = rng.normal(0, np.sqrt(KB * T0 / M * CONV), size=(N, 3)); vel -= vel.mean(axis=0)
    u_rc = LV.lj_u(rc)
    def forces(p):
        d = p[:, None, :] - p[None, :, :]; d -= L * np.round(d / L)
        r2 = (d ** 2).sum(-1); np.fill_diagonal(r2, np.inf); mask = r2 < rc * rc; r2m = np.where(mask, r2, np.inf)
        inv6 = (SIG ** 2 / r2m) ** 3; fmag = np.where(mask, 24 * EPS * (2 * inv6 ** 2 - inv6) / r2m, 0.0)
        return (fmag[:, :, None] * d).sum(axis=1)
    P = [pos.copy(), pos.copy()]; P[1][0, 0] += delta; V = [vel.copy(), vel.copy()]
    A = [forces(p) / M * CONV for p in P]; dist, Ts = {}, [[], []]
    for s in range(1, steps + 1):
        for k in range(2):
            V[k] += 0.5 * A[k] * dt; P[k] += V[k] * dt; A[k] = forces(P[k]) / M * CONV; V[k] += 0.5 * A[k] * dt
            if s > 10000: Ts[k].append(M * (V[k] ** 2).sum() / CONV / (3 * N * KB))
        if s % 1000 == 0:
            d = P[0] - P[1]; d -= L * np.round(d / L); dist[s // 1000] = float(f"{np.sqrt((d ** 2).sum()):.2e}")
    return dist, round(float(np.mean(Ts[0])), 1), round(float(np.mean(Ts[1])), 1)
if "--fast" not in sys.argv:
    dist, Ta, Tb = fluid_pair()
    out["49_sensitivity"] = {"dist_A_by_ps": dist, "T_mean_10_20ps": [Ta, Tb]}

out["50_eps"] = sys.float_info.epsilon
out["50_order"] = {"(0.1+0.2)+0.3": "%.16f" % ((0.1 + 0.2) + 0.3), "0.1+(0.2+0.3)": "%.16f" % (0.1 + (0.2 + 0.3))}
out["52_budget_default"] = {"steps": 5e6, "frames": 5e6 / 2000, "coords_85000": 85000 * 3 * 2500, "pairs_85000": 85000 * 84999 / 2}
out["30_pair3_kcal"] = {"AB_5.00": round(LV.lj_u(5.0), 3), "BC_3.82": round(LV.lj_u(3.82), 3), "CA_4.20": round(LV.lj_u(4.2), 3), "sum": round(LV.lj_u(5.0) + LV.lj_u(3.82) + LV.lj_u(4.2), 3)}
(HERE / "docs" / "w03_70min_numbers.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps(out, ensure_ascii=False, indent=1))
