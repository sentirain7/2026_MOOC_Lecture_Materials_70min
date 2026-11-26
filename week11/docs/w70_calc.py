#!/usr/bin/env python3
"""W11 70분판 덱의 새 계산값 재현 (난수 없음) · 실행: python3 docs/w70_calc.py  (week11 폴더에서)
입력 = expected_output/sara_library.csv · composition_report_mix.json · composition_report_asp25.json · additive_library.csv
덱 장 번호 = decks/W11 70분판(57장) 기준"""
import csv, json
from pathlib import Path
E = Path(__file__).resolve().parents[1] / 'expected_output'
lib = [r for r in csv.DictReader(open(E / 'sara_library.csv', encoding='utf-8')) if r['aging'] == 'non_aging']
MW = {r['base_id']: float(r['MW']) for r in lib}
SARA = {r['base_id']: r['sara'] for r in lib}
mix = json.load(open(E / 'composition_report_mix.json', encoding='utf-8'))


def cii_wt(s, a, r, asp):
    return (s + asp) / (a + r)


def cii_counts(c):
    w = {}
    for k, n in c.items():
        w[SARA[k]] = w.get(SARA[k], 0) + n * MW[k]
    return (w.get('saturate', 0) + w.get('asphaltene', 0)) / (w.get('aromatic', 0) + w.get('resin', 0))


print('== 27장 CII = (S + As) ÷ (A + R) · 질량 분율')
for k, v in mix['reference_tables'].items():
    print(f'  {k} (wt_from_MW · 개수 × MW) {cii_counts(v["counts"]):.3f}')
for name, w in [('초기값 15 · 45 · 25 · 15 (입력 wt%)', (15, 45, 25, 15)), ('측정 예 11 · 38 · 31 · 20 (입력 wt%)', (11, 38, 31, 20)), ('As 25 % 15 · 45 · 15 · 25 (입력 wt%)', (15, 45, 15, 25))]:
    print(f'  {name} {cii_wt(*w):.3f}')
print('  검산: Kim 2014 초록 As 79.7 · S 1.6 · R 18.7 · A 0 →', round(cii_wt(1.6, 0, 18.7, 79.7), 2))

print('== 33장 30장 초기값 조성(40분자) Mn · Mw')
c = mix['counts']
N = sum(c.values()); M = sum(n * MW[k] for k, n in c.items()); M2 = sum(n * MW[k] ** 2 for k, n in c.items())
print(f'  분자 {N} · Mn {M / N:.1f} · Mw {M2 / M:.1f} · Mw/Mn {M2 / M / (M / N):.3f} · 총질량 {M:.1f} g/mol')

print('== 29장 분획별 H/C · 방향족 탄소 분율 범위 (비노화 13)')
for s in ('saturate', 'aromatic', 'resin', 'asphaltene'):
    rs = [r for r in lib if r['sara'] == s]
    hc = [float(r['HC']) for r in rs]; fa = [float(r['aromatic_C_frac']) for r in rs]; ring = [int(r['n_arom_rings']) for r in rs]
    het = sum(1 for r in rs if int(r['N']) + int(r['O']) + int(r['S']) > 0)
    print(f'  {s}: H/C {min(hc):.2f} ~ {max(hc):.2f} · f_a {min(fa):.2f} ~ {max(fa):.2f} · 방향족 고리 {min(ring)} ~ {max(ring)} · 헤테로 원자 보유 {het}/{len(rs)}')

print('== 39장 첨가제 함량 → 개수 (덱 표기 바인더 40분자 ≈ 18,100 g/mol 그대로 · 실제 총질량은 위 값)')
sbs = [r for r in csv.DictReader(open(E / 'additive_library.csv', encoding='utf-8')) if r['additive_id'] == 'SBS_3_7'][0]
m_sbs = float(sbs['MW'])
for Mb in (18100.0, M):
    n1 = 0.03 * Mb / m_sbs; n5 = 0.03 * 5 * Mb / m_sbs; k5 = round(n5)
    print(f'  바인더 {Mb:,.1f}: 3 wt% → {n1:.2f}개 · 상자 5배 → {n5:.2f} → {k5}개 = {k5 * m_sbs / (5 * Mb + k5 * m_sbs) * 100:.2f} wt%')

print('== 54장 재생제 = 방향족 분획만 · 질량 가중 혼합 (노화 쪽 15 · 45 · 15 · 25)')
for n in range(0, 11):
    x = n * 0.02
    s, a, r, asp = 15 * (1 - x), 45 * (1 - x) + 100 * x, 15 * (1 - x), 25 * (1 - x)
    print(f'  재생제 {n * 2:>2} wt% → S {s:.1f} · A {a:.1f} · R {r:.1f} · As {asp:.1f} · CII {cii_wt(s, a, r, asp):.3f}')

print('== 19장 WLF 이동량 (C1 12.8 · C2 110 K · 기준 20 °C) · 12온도')
lo, hi = 99, -99
for i in range(12):
    T = 13 + 7 * i; la = -12.8 * (T - 20) / (110 + T - 20)
    lo = min(lo, la); hi = max(hi, la)
    print(f'  {T} °C log a_T {la:+.2f}')
print(f'  환산 진동수 범위 = 1 decade 창 + 이동 폭 {hi - lo:.2f} = {1 + hi - lo:.1f} decade')
