#!/usr/bin/env python3
"""W09 70분판 덱 새 장의 계산값 재현 (2026-11-26 · W70_DECISIONS 공통 7)
  python3 docs/deck70_numbers.py   (week09 폴더에서) → 표준 출력 = docs/deck70_numbers.md 의 표와 같은 값
입력 = expected_output/density.json · ced.json · tg.json (이 저장소 실행값) · NIST 톨루엔 값(아래 상수)
난수 없음.
"""
import json, math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
E = ROOT / "expected_output"
NA = 6.02214076e23            # /mol
R = 8.314462618               # J/(mol K)
M_TOL = 92.14                 # g/mol 톨루엔
N_MOL = 50

d = json.loads((E / "density.json").read_text())
c = json.loads((E / "ced.json").read_text())
g = json.loads((E / "tg.json").read_text())

# 08장: NPT 평균 밀도 기준 부피 · NVT(마지막 장면) 부피와의 차
v_mean = N_MOL * M_TOL / NA / d["mean"] * 1e24          # Å³
v_nvt = c["V_prod_mean_A3"]
print(f"08  평균 밀도 {d['mean']} g/cm3 → 부피 {v_mean:,.0f} Å3 · NVT 부피 {v_nvt:,.1f} Å3 · 차 {(v_mean - v_nvt) / v_mean * 100:.2f} %")

# 18장: 고무 쪽 열팽창계수 = 기울기 ÷ 부피(325 K 점)
v325 = [p["V_A3"] for p in g["points"] if p["T_K"] == 325.0][0]
print(f"18  고무 쪽 기울기 {g['slope_rubbery_A3perK']} Å3/K ÷ {v325} Å3 = {g['slope_rubbery_A3perK'] / v325:.2e} /K (tg.json alpha_rubbery_perK {g['alpha_rubbery_perK']})")
print(f"17  교점 = (7037.5 − 6311.0) ÷ (19.456 − 17.418) = {(g['intercept_glassy'] - g['intercept_rubbery']) / (g['slope_rubbery_A3perK'] - g['slope_glassy_A3perK']):.1f} K")

# 26장: 톨루엔 298.15 K 기화열 (NIST WebBook · Majer & Svoboda 1985 식: ΔvapH = A exp(−αTr)(1−Tr)^β)
A, alpha, beta, Tc, T = 53.09, 0.2774, 0.2774, 591.7, 298.15     # kJ/mol · - · - · K · K (적용 범위 298 ~ 410 K)
Tr = T / Tc
dH = A * math.exp(-alpha * Tr) * (1 - Tr) ** beta
rt = R * T / 1000
rho_nist = 0.86238                                               # g/cm3 (docs/mdworkflow_link.md 표 · NIST)
vm = M_TOL / rho_nist                                            # cm3/mol
ced = (dH - rt) * 1e3 / (vm * 1e-6) / 1e6                        # MJ/m3
print(f"26  기화열 {dH:.2f} kJ/mol − RT {rt:.2f} = {dH - rt:.2f} kJ/mol ÷ 몰부피 {vm:.1f} cm3/mol = CED {ced:.1f} MJ/m3 · δ {math.sqrt(ced):.2f} MPa^0.5")

# 49장: 오차 전파 (48장 시드 표 CED 369 ± 2 MJ/m3)
ced0, se = 369.0, 2.0
rel = se / ced0
print(f"49  CED {ced0:.0f} ± {se:.0f} → 상대 {rel * 100:.2f} % · δ = √CED = {math.sqrt(ced0):.2f} ± {math.sqrt(ced0) * rel / 2:.2f} (상대 {rel * 50:.2f} %)")
