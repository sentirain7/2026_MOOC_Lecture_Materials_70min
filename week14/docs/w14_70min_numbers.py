#!/usr/bin/env python3
"""W14 70분판 새 장 숫자 재현 (2026-11-26) — 저장소 파일을 세고 나눈 값만 · 모델 재학습 없음.
  실행: python3 repo/week14/docs/w14_70min_numbers.py   (pandas 필요 · mdai 환경)
  출력: docs/w14_70min_numbers.json (장 번호별 값) · docs/w14_70min_deckdata.json (덱 W14X 블록에 넣는 그림용 값)
  난수 없음(25장 추첨 시연은 덱 스크립트 안 고정 시드 rnd(5) · 데이터 아님).
"""
import json, math
from pathlib import Path
import pandas as pd

W = Path(__file__).resolve().parents[1]; OUT = W / 'out'; DATA = W / 'data'; DOCS = W / 'docs'
md = pd.read_csv(OUT / 'mol_descriptors.csv').set_index('mol_id')
fp = json.load(open(OUT / 'mol_fingerprints.json'))['on_bits']
feat = pd.read_csv(OUT / 'features.csv')
bf = pd.read_csv(OUT / 'binder_features.csv')
comp = json.load(open(DATA / 'binder_compositions_LG2014.json'))
oof = pd.read_csv(OUT / 'oof_density.csv')
shv = pd.read_csv(OUT / 'shap_values_density.csv')
R = {}

# 06 3D 형상
asp = {k: round(float(md.loc[f'U-{k}-0293', 'aspect']), 2) for k in ('SA-Hopane', 'SA-Squalane', 'AR-DOCHN', 'AS-Pyrrole')}
rg = {k: round(float(md.loc[f'U-{k}-0293', 'Rg']), 2) for k in asp}
aaa1 = bf[bf.binder_type == 'AAA1'].set_index('aging_state')['b_aspect'].round(2).to_dict()
R['06'] = {'aspect_U': asp, 'Rg_U': rg, 'AAA1_b_aspect': aaa1}

# 07 · 08 · 09 지문
on = {k: len(v) for k, v in fp.items()}
union = set().union(*map(set, fp.values()))
cnt = {}
for v in fp.values():
    for b in v: cnt[b] = cnt.get(b, 0) + 1
single = sum(1 for b, c in cnt.items() if c == 1)
R['07'] = {'AS-Thio_U_on': on['U-AS-Thio-0293']}
R['08'] = {'min': [min(on, key=on.get), min(on.values())], 'max': [max(on, key=on.get), max(on.values())], 'union': len(union), 'empty': 1024 - len(union), 'single': single, 'n_mol': len(fp)}
def tani(a, b):
    A, B = set(fp[a]), set(fp[b]); return len(A & B), len(A | B), round(len(A & B) / len(A | B), 3)
PAIRS = [('U-AS-Thio-0293', 'S-AS-Thio-0293'), ('U-AS-Thio-0293', 'L-AS-Thio-0293'), ('S-RE-Thio-0293', 'L-RE-Thio-0293'),
         ('U-SA-Squalane-0293', 'U-SA-Hopane-0293'), ('U-AS-Thio-0293', 'U-AS-Pyrrole-0293')]
R['09'] = {f'{a}|{b}': tani(a, b) for a, b in PAIRS}
R['09']['RE-Thio_nO'] = [int(md.loc['S-RE-Thio-0293', 'n_O']), int(md.loc['L-RE-Thio-0293', 'n_O'])]

# 14 개수 가중 ↔ 질량 가중 (비노화 · U 분자)
r14 = {}
for b, c in comp.items():
    ids = [f'U-{k}-0293' for k in c['counts_X1']]; n = pd.Series(c['counts_X1'].values(), index=ids, dtype=float)
    m = n * md.loc[ids, 'MW']
    out = {}
    for col in ('n_heavy', 'aro_frac', 'O_frac'):
        x = md.loc[ids, col]
        out[col] = [round(float((n * x).sum() / n.sum()), 4), round(float((m * x).sum() / m.sum()), 4)]
    r14[b] = out
R['14'] = r14
R['14']['check_b_n_heavy'] = bf[bf.aging_state == 'non_aging'].set_index('binder_type')['b_n_heavy'].round(3).to_dict()

# 18 열별 고유값 · 38 분할 후보
cols_b = [c for c in feat.columns if c.startswith('b_')]
cols_a = [c for c in feat.columns if c.startswith('add_')]
nun = {c: int(feat[c].nunique()) for c in ['temperature_K'] + cols_b + cols_a}
R['18'] = {'rows': len(feat), 'nunique': nun}
R['38'] = {c: v - 1 for c, v in nun.items()}

# 20 행 수 불균형
gs = feat.groupby('group_id').size()
R['20'] = {'groups': int(gs.size), 'n12': int((gs == 12).sum()), 'AAA1_none': gs[[g for g in gs.index if g.startswith('AAA1|none|')]].to_dict(),
           'small': gs[gs < 12].sort_values().to_dict(), 'by_additive': feat.groupby('additive_type').size().to_dict(),
           'AAA1_none_share_groups': round(3 / gs.size * 100, 1), 'AAA1_none_share_rows': round(gs[[g for g in gs.index if g.startswith('AAA1|none|')]].sum() / len(feat) * 100, 1)}

# 21 밀도 꼬리
d = feat[feat.density.notna()]
k = math.ceil(len(d) * 0.05)
top = d.nlargest(k, 'density')
R['21'] = {'n': len(d), 'min': round(d.density.min(), 3), 'max': round(d.density.max(), 3), 'n_1.00_1.04': int(((d.density >= 1.00) & (d.density < 1.04)).sum()),
           'n_ge_1.10': int((d.density >= 1.10).sum()), 'top5pct_n': k, 'top5pct_by_add': top.additive_type.value_counts().to_dict()}
edges = [round(0.88 + 0.02 * i, 2) for i in range(14)]
hist = []
for i in range(len(edges) - 1):
    s = d[(d.density >= edges[i]) & (d.density < edges[i + 1])]
    hist.append({'lo': edges[i], 'n': len(s), 'by': s.additive_type.value_counts().to_dict()})
R['21']['hist'] = hist

# 25 부트스트랩
R['25'] = {'in': round((1 - (669 / 670) ** 670) * 100, 1), 'out': round((669 / 670) ** 670 * 100, 1)}

# 34 부분군 오차
o = oof.merge(feat[feat.density.notna()][['group_id', 'temperature_K', 'additive_type']].reset_index(drop=True), left_index=True, right_index=True, suffixes=('', '_f'))
assert (o.group_id == o.group_id_f).all()
o['e'] = o.pred - o.md
rm = lambda s: round(float((s ** 2).mean() ** 0.5), 4)
R['34'] = {'all': rm(o.e), 'by_add': o.groupby('additive_type').e.apply(rm).sort_values().to_dict(),
           'bias_SiO2': round(float(o[o.additive_type == 'SiO2'].e.mean()), 4),
           'worst_group': [o.groupby('group_id').e.apply(rm).idxmax(), o.groupby('group_id').e.apply(rm).max().round(4)],
           'by_T': o.groupby('temperature_K').e.apply(rm).to_dict()}

# 40 상관 9점
R['40'] = {'pts': bf[['binder_type', 'aging_state', 'b_O_frac', 'b_logP']].round(4).values.tolist(),
           'r_672': round(float(feat.b_O_frac.corr(feat.b_logP)), 3)}

# 42 순서 수
R['42'] = {'3!': 6, '17!': float(f'{math.factorial(17):.3e}')}

json.dump(R, open(DOCS / 'w14_70min_numbers.json', 'w'), ensure_ascii=False, indent=1, default=str)

# ---- 덱 그림용 블록 W14X ----
order = list(fp.keys())
X = {'fp': {k: fp[k] for k in order}, 'mol2d_ids': ['SA-Hopane', 'SA-Squalane', 'AR-DOCHN', 'AS-Pyrrole']}
m2 = json.load(open(W.parent / 'week11/out/mol2d.json'))
X['mol2d'] = {k: m2[k] for k in X['mol2d_ids']}
X['aspect'] = asp; X['aaa1_aspect'] = [aaa1['non_aging'], aaa1['short_aging'], aaa1['long_aging']]
X['w14'] = {b: {'nh': v['n_heavy'], 'aro': v['aro_frac'], 'o': v['O_frac']} for b, v in r14.items() if b in comp}
# 18 9상태 × 10열 순위 + 672행 상태 번호
st = (feat.binder_type + '|' + feat.aging).tolist()
states = [f'{b}|{a}' for b in ('AAA1', 'AAK1', 'AAM1') for a in ('non_aging', 'short_aging', 'long_aging')]
bfi = bf.assign(k=bf.binder_type + '|' + bf.aging_state).set_index('k')
X['nine'] = {'cols': cols_b, 'rank': [[int(bfi[c].rank(method='dense')[s]) for c in cols_b] for s in states],
             'rows': ''.join(str(states.index(s)) for s in st)}
X['groups'] = sorted([[g, int(n), g.split('|')[1]] for g, n in gs.items()], key=lambda x: -x[1])
X['hist'] = hist
X['sub'] = {'all': R['34']['all'], 'add': R['34']['by_add'], 'T': R['34']['by_T']}
X['perm'] = R['40']['pts']
# 45 의존도: 670행 × 4특징 (값 · SHAP) + 첨가제 · 노화
dd = d.reset_index(drop=True)
F4 = ['temperature_K', 'b_logP', 'b_O_frac', 'add_density']
X['dep'] = {'f': F4, 'x': [[round(float(v), 4) for v in dd[c]] for c in F4], 's': [[round(float(v), 5) for v in shv[c]] for c in F4],
            'add': ''.join('NSCGLB'['none SiO2 Carbon_Nano_Tube Graphine Lignin SBS_3_7'.split().index(a)] for a in dd.additive_type),
            'age': ''.join('USL'[['non_aging', 'short_aging', 'long_aging'].index(a)] for a in dd.aging)}
json.dump(X, open(DOCS / 'w14_70min_deckdata.json', 'w'), ensure_ascii=False, separators=(',', ':'))
print(json.dumps(R, ensure_ascii=False, indent=1, default=str)[:6000])
