#!/usr/bin/env python3
"""W12 70분판 덱의 새 장에 쓴 계산값 재현 (2026-11-26).

실행: python3 docs/w70_numbers.py  (week12 폴더에서) → 표준 출력 = docs/w70_numbers.txt 와 같은 내용
- 산화물 몰질량 = scripts/clinker_phases.py 와 같은 값(CaO 56.077 · SiO2 60.084 · Al2O3 101.961 · Fe2O3 159.688)
- CaCO3 100.086 · CO2 44.009 = IUPAC 표준 원자량(Ca 40.078 · C 12.011 · O 15.999)
- 결합수 37.1 · 27.9 g = expected_output/hydration_products_A.json · _B.json
- 난수 없음
"""
import json, math
from pathlib import Path

M = dict(C=56.077, S=60.084, A=101.961, F=159.688)
CACO3, CO2 = 100.086, 44.009
PH = {"C3S": dict(C=3, S=1), "C2S": dict(C=2, S=1), "C3A": dict(C=3, A=1), "C4AF": dict(C=4, A=1, F=1)}
COMP = {"A": dict(C3S=55, C2S=18, C3A=10, C4AF=8), "B": dict(C3S=30, C2S=45, C3A=4, C4AF=12)}
mm = lambda d: sum(M[k] * v for k, v in d.items())
HERE = Path(__file__).resolve().parent


def oxides(comp):
    ox = dict(C=0.0, S=0.0, A=0.0, F=0.0)
    for p, w in comp.items():
        for k, v in PH[p].items():
            ox[k] += w / mm(PH[p]) * v * M[k]
    return ox


def bogue(ox):
    """배분 순서 Fe → Al → Si · Ca (석고 SO3 보정 생략)."""
    r, out = dict(ox), {}
    n = r["F"] / M["F"]; out["C4AF"] = n * mm(PH["C4AF"]); r["C"] -= 4 * n * M["C"]; r["A"] -= n * M["A"]; r["F"] = 0
    step1 = dict(r)
    n = r["A"] / M["A"]; out["C3A"] = n * mm(PH["C3A"]); r["C"] -= 3 * n * M["C"]; r["A"] = 0
    step2 = dict(r)
    nS, nC = r["S"] / M["S"], r["C"] / M["C"]; x = nC - 2 * nS; y = nS - x
    out["C3S"], out["C2S"] = x * mm(PH["C3S"]), y * mm(PH["C2S"])
    return out, step1, step2


print("## 05 탈탄산 · 18 저탄소 (클링커 100 g · CaO 전량 석회석 유래 · 불활성 9 g 제외)")
for k, comp in COMP.items():
    ox = oxides(comp); cao = ox["C"]
    co2 = cao * CO2 / M["C"]
    print(f"조성 {k}: CaO {cao:.2f} g ← 석회석 {cao * CACO3 / M['C']:.2f} g → CO2 {co2:.2f} g · 결합재 중 클링커 100/70/50 % → CO2 {co2:.1f} · {co2 * 0.7:.1f} · {co2 * 0.5:.1f} g")
coA = oxides(COMP["A"])["C"] * CO2 / M["C"]; coB = oxides(COMP["B"])["C"] * CO2 / M["C"]
print(f"B 는 A 보다 {(coA - coB) / coA * 100:.1f} % 적음")

print("\n## 06 보그 계산 (조성 A 산화물 → 4상)")
ox = oxides(COMP["A"]); print("산화물 g:", {k: round(v, 3) for k, v in ox.items()})
out, s1, s2 = bogue(ox)
print("① Fe2O3 → C4AF 뒤 잔량:", {k: round(v, 2) for k, v in s1.items()})
print("② Al2O3 → C3A 뒤 잔량:", {k: round(v, 2) for k, v in s2.items()})
print("③ 4상 역산:", {k: round(v, 2) for k, v in out.items()})

print("\n## 15 w/c → 남는 물 (시멘트 = 클링커 100 g · 완전 수화 · 질량 기준)")
for k in ("A", "B"):
    bw = json.loads((HERE.parent / "expected_output" / f"hydration_products_{k}.json").read_text(encoding="utf-8"))["consumed_g"]["결합수 H2O"]
    print(f"조성 {k}: 결합수 {bw:.1f} g · " + " · ".join(f"w/c {wc:.2f} → {wc * 100 - bw:+.1f} g" for wc in (0.30, 0.40, 0.50, 0.60)))

print("\n## 30 수소결합 각도 인자 sin^8(θ/2) (상대값)")
print(" · ".join(f"{a}° {math.sin(math.radians(a / 2)) ** 8:.2f}" for a in (180, 150, 120, 90)))

print("\n## 41 평균 사슬 길이 = 사면체 수 ÷ (끝 사면체 수 ÷ 2)")
for name, chains in (("이량체 6", [2] * 6), ("오량체 3", [5] * 3), ("완전 사슬 12", [12]), ("이량체 2 + 오량체 2", [2, 2, 5, 5])):
    n, ends = sum(chains), 2 * len(chains)
    print(f"{name}: 사면체 {n} · 끝 {ends} · 가운데 {n - ends} · 평균 {n / (ends / 2):.1f}")

print("\n## 46 석출 속도 비 (논문 기재값 · case_csh_precipitation.md §5)")
print(f"1.12e-3 / 6.8e-5 = {1.12e-3 / 6.8e-5:.1f}")
