#!/usr/bin/env python3
"""W06 덱의 계산값 재현 (2026-11-26) · 입력 = expected_output 의 로그 · 문서 값 · 난수 없음
python3 w06_numbers.py  → 화면에 쓴 계산값을 출력한다."""
import math

# 슬라이드 32 정지 기준 (log.toluene · Minimization stats)
e_prev, e_fin = -276.027827778206, -276.052895001629
etol_ratio = abs(e_fin - e_prev) / (0.5 * (abs(e_fin) + abs(e_prev)))
print(f"32 etol 마지막 에너지 변화 비율 = {etol_ratio:.2e} (기준 1.0e-4)")
print(f"32 maxiter 973/5000 = {973/5000:.1%} · maxeval 1947/50000 = {1947/50000:.1%}")
f0, f1 = 574.75327, 8.2789686
print(f"32 ftol 레인 위치(로그 눈금) = log(f0/f1)/log(f0/1e-6) = {math.log(f0/f1)/math.log(f0/1e-6):.3f}")

# 슬라이드 7 velocity 줄 낱말 수
words = "velocity all create 298 4928459 mom yes rot yes dist gaussian".split()
print(f"07 낱말 {len(words)} = 명령 1 + 인수 {len(words)-1}")

# 슬라이드 46 1,000 스텝 시간 (log.toluene NPT 6000 스텝 15.2015 s)
t1000 = 15.2015 / 6
print(f"46 1,000 스텝 ≈ {t1000:.2f} s · 600 스텝 ≈ {t1000*0.6:.2f} s")

# 슬라이드 47 유령 ÷ 소유 (균일 밀도 · 통신 거리 14 Å · 직육면체 영역)
NA = 0.60221
L_tol = (50 * 92.14 / (0.30849 * NA)) ** (1 / 3)
print(f"47 톨루엔 한 변(밀도 0.30849) = {L_tol:.2f} Å")
G = {1: (1, 1, 1), 2: (2, 1, 1), 4: (2, 2, 1), 8: (2, 2, 2)}
for name, L in (("톨루엔", 29.16), ("바인더 셀", 105.82)):
    row = []
    for n, g in G.items():
        a, b, c = (L / k for k in g)
        row.append(((a + 28) * (b + 28) * (c + 28) - a * b * c) / (a * b * c))
    print(f"47 {name}: " + " · ".join(f"{n}개 {r:.3f}" for n, r in zip(G, row)))
print(f"47 톨루엔 1코어 유령 원자 계산 = {750*(((29.16+28)**3-29.16**3)/29.16**3):.0f} ↔ 실측 4692 (비 {4692/750:.2f})")

# 슬라이드 54 경계 너머 최소 거리
print(f"54 inside box 2.0 ~ 31.69 · 상자 33.69 → 경계 너머 원자 사이 ≥ {2.0 + (33.69 - 31.69):.1f} Å")

# 슬라이드 49 1 ns 시간 (log.toluene Performance 0.704 hours/ns)
print(f"49 1 ns = 0.704 h = {0.704*60:.0f} 분 · 15.2015 s / 6000 스텝 × 1e6 = {15.2015/6000*1e6/60:.0f} 분")
