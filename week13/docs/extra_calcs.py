#!/usr/bin/env python3
"""W13 덱 새 슬라이드 수치 재현(R1 ~ R12) · 덱 그림 데이터.
  python3 docs/extra_calcs.py   (week13 폴더에서 · 격리 환경 mdai · scikit-learn 1.9.1 · seed 42)
  → docs/extra_calcs.json
scripts/ 는 고치지 않는다 · scripts/common.py 의 load() · metrics() 만 쓴다.
번호 R1 ~ R12 = 덱을 고칠 때 붙인 새 숫자 번호(목록은 강의자 보관본)."""
import json, sys, warnings
from pathlib import Path
import numpy as np
import pandas as pd
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "scripts"))
from common import load, metrics, SEED, FEATURES  # noqa: E402
from sklearn.linear_model import LinearRegression, Ridge, Lasso
from sklearn.tree import DecisionTreeRegressor
from sklearn.preprocessing import StandardScaler, PolynomialFeatures
from sklearn.pipeline import make_pipeline
from sklearn.dummy import DummyRegressor
from sklearn.model_selection import GroupShuffleSplit, GroupKFold, LeaveOneGroupOut
warnings.filterwarnings("ignore")
R = lambda v, k=5: round(float(v), k)
out = {}

d, X6, y = load("density")
T = d.T_K.to_numpy(float); A = d.aging.to_numpy(float); G = d.cond
X2 = np.c_[T, A]
idx = np.arange(len(d))
cond20 = list(GroupShuffleSplit(20, test_size=0.2, random_state=SEED).split(idx, groups=G))


def cv_mean(make, X, folds, yy=y):
    return float(np.mean([metrics(yy[te], make().fit(X[tr], yy[tr]).predict(X[te]))["rmse"] for tr, te in folds]))


# R1 열별 값 개수 · 빈 칸 · 평균
full = pd.read_csv(HERE.parent / "data" / "bulk_md_373.csv")
out["R1"] = {"nunique": {c: int(d[c].nunique()) for c in FEATURES}, "n_rows": len(d), "n_rows_all": len(full),
             "missing_all": int(full.isna().sum().sum()),
             "mean": {k: R(d[k].mean(), 4) for k in ("density", "ced", "bulk_modulus")},
             "lin6_cond": R(cv_mean(LinearRegression, X6, cond20)), "lin2_cond": R(cv_mean(LinearRegression, X2, cond20))}

# R2 노화별 평균 · 순서 번호 ↔ 원핫
oh = np.c_[T, (A == 0), (A == 1), (A == 2)].astype(float)
out["R2"] = {"aging_mean": [R(y[A == k].mean()) for k in range(3)],
             "ordinal": R(cv_mean(LinearRegression, X2, cond20)), "onehot": R(cv_mean(LinearRegression, oh, cond20))}

# R3 척도 · 계수 · 릿지 100 · 나무 깊이 4
sdT, sdA = float(T.std()), float(A.std())
lin = LinearRegression().fit(X2, y)
Z = StandardScaler().fit_transform(X2)
r_raw = Ridge(alpha=100).fit(X2, y); r_std = Ridge(alpha=100).fit(Z, y); r1 = Ridge(alpha=1).fit(Z, y)
tree_raw = cv_mean(lambda: DecisionTreeRegressor(max_depth=4, random_state=SEED), X2, cond20)
tree_std = float(np.mean([metrics(y[te], make_pipeline(StandardScaler(), DecisionTreeRegressor(max_depth=4, random_state=SEED)).fit(X2[tr], y[tr]).predict(X2[te]))["rmse"] for tr, te in cond20]))
out["R3"] = {"sd_T": R(sdT, 2), "sd_aging": R(sdA, 3), "sd_T_ddof1": R(d.T_K.std(), 2), "sd_aging_ddof1": R(d.aging.std(), 3), "coef_raw": [R(lin.coef_[0], 6), R(lin.coef_[1], 4)], "intercept": R(lin.intercept_, 5),
             "coef_std": [R(lin.coef_[0] * sdT, 4), R(lin.coef_[1] * sdA, 4)], "ridge1_std": [R(c, 4) for c in r1.coef_],
             "ridge100_raw": [R(r_raw.coef_[0], 6), R(r_raw.coef_[1], 4)], "ridge100_std": [R(c, 4) for c in r_std.coef_],
             "ridge100_std_drop": [R(1 - r_std.coef_[i] / (lin.coef_[i] * [sdT, sdA][i]), 3) for i in range(2)],
             "ridge100_raw_drop": [R(1 - r_raw.coef_[i] / lin.coef_[i], 3) for i in range(2)],
             "tree4_raw": R(tree_raw), "tree4_std": R(tree_std)}

# R4 겹 수별
r4 = {}
for name, cv in (("3", GroupKFold(3)), ("5", GroupKFold(5)), ("10", GroupKFold(10)), ("54", LeaveOneGroupOut())):
    per, ys, ps = [], [], []
    for tr, te in cv.split(X2, y, G):
        p = LinearRegression().fit(X2[tr], y[tr]).predict(X2[te]); per.append(metrics(y[te], p)["rmse"]); ys.append(y[te]); ps.append(p)
    r4[name] = {"fold_rmse": [R(v) for v in per], "mean": R(np.mean(per)), "sd": R(np.std(per)), "pooled": metrics(np.concatenate(ys), np.concatenate(ps))["rmse"]}
out["R4"] = r4

# R5 기준선
out["R5"] = {"mean": R(cv_mean(DummyRegressor, X2, cond20)), "T_only": R(cv_mean(LinearRegression, T[:, None], cond20)),
             "T_aging": R(cv_mean(LinearRegression, X2, cond20))}

# R6 온도별 평균 잔차(336행 전체 학습)
quad = np.c_[T, A, T ** 2]
res_lin = y - lin.predict(X2); mq = LinearRegression().fit(quad, y); res_q = y - mq.predict(quad)
TL = sorted(d.T_K.unique())
out["R6"] = {"T": [int(t) for t in TL], "lin": [R(res_lin[T == t].mean(), 4) for t in TL], "quad": [R(res_q[T == t].mean(), 4) for t in TL],
             "quad_maxabs": R(max(abs(res_q[T == t].mean()) for t in TL), 4)}
# 그림: 조건 54개 평균 (MD · 선형 예측 · 2차 예측)
cm = d.assign(pl=lin.predict(X2), pq=mq.predict(quad)).groupby(["aging", "T_K"])[["density", "pl", "pq"]].mean().reset_index()
out["R6"]["cond"] = [[int(r.aging), int(r.T_K), R(r.density), R(r.pl), R(r.pq)] for r in cm.itertuples()]

# R7 다항 특징
hold = d.T_K.isin([133, 153, 413, 433]).to_numpy(); tex = [(idx[~hold], idx[hold])]
r7 = {}
for deg in (1, 2, 3):
    mk = lambda deg=deg: make_pipeline(PolynomialFeatures(deg, include_bias=False), StandardScaler(), LinearRegression())
    r2s = float(np.mean([metrics(y[te], mk().fit(X2[tr], y[tr]).predict(X2[te]))["r2"] for tr, te in cond20]))
    r7[str(deg)] = {"cond": R(cv_mean(mk, X2, cond20)), "r2": round(r2s, 3), "t_extrap": R(cv_mean(mk, X2, tex)),
                    "n_feat": int(PolynomialFeatures(deg, include_bias=False).fit(X2).n_output_features_)}
    m = mk().fit(X2, y); Tg = np.linspace(133, 433, 61)
    r7[str(deg)]["curve_unaged"] = [R(v) for v in m.predict(np.c_[Tg, np.zeros_like(Tg)])]
out["R7"] = r7; out["R7"]["T_grid"] = [R(v, 1) for v in np.linspace(133, 433, 61)]

# R8 공선성
F4 = np.c_[T, T ** 2, T ** 3, A]
Z4 = StandardScaler().fit_transform(F4)
corr = np.corrcoef(F4[:, :3].T)
def vif(Z):
    v = []
    for j in range(Z.shape[1]):
        o = np.delete(Z, j, axis=1); r2 = LinearRegression().fit(o, Z[:, j]).score(o, Z[:, j]); v.append(1 / (1 - r2))
    return v
fold_ols, fold_rdg, val_ols, val_rdg = [], [], [], []
for tr, te in GroupKFold(5).split(F4, y, G):
    for mk, coefs, vals in ((LinearRegression, fold_ols, val_ols), (lambda: Ridge(alpha=1), fold_rdg, val_rdg)):
        m = make_pipeline(StandardScaler(), mk()).fit(F4[tr], y[tr]); coefs.append([R(c, 4) for c in m[-1].coef_]); vals.append((y[te], m.predict(F4[te])))
pool = lambda V: metrics(np.concatenate([a for a, b in V]), np.concatenate([b for a, b in V]))["rmse"]
out["R8"] = {"corr": {"T_T2": R(corr[0, 1], 3), "T_T3": R(corr[0, 2], 3), "T2_T3": R(corr[1, 2], 3)}, "vif": [R(v, 1) for v in vif(Z4)],
             "fold_ols": fold_ols, "fold_ridge1": fold_rdg, "val_ols": pool(val_ols), "val_ridge1": pool(val_rdg),
             "val_ols_foldmean": R(np.mean([metrics(a, b)["rmse"] for a, b in val_ols])), "val_ridge1_foldmean": R(np.mean([metrics(a, b)["rmse"] for a, b in val_rdg]))}

# R9 릿지 세기 · 조건 10개 학습
P3 = lambda a: make_pipeline(PolynomialFeatures(3, include_bias=False), StandardScaler(), (LinearRegression() if a == 0 else Ridge(alpha=a)))
AL = [0, 0.001, 0.01, 0.1, 1, 10, 100]
gss = list(GroupShuffleSplit(50, train_size=10, random_state=SEED).split(idx, groups=G))
r9 = {"alpha": AL, "test": [], "train": [], "full5": [], "full5_foldmean": []}
for a in AL:
    te_r, tr_r = [], []
    for tr, te in gss:
        m = P3(a).fit(X2[tr], y[tr]); te_r.append(metrics(y[te], m.predict(X2[te]))["rmse"]); tr_r.append(metrics(y[tr], m.predict(X2[tr]))["rmse"])
    r9["test"].append(R(np.mean(te_r))); r9["train"].append(R(np.mean(tr_r)))
    ys, ps = [], []
    for tr, te in GroupKFold(5).split(X2, y, G):
        ys.append(y[te]); ps.append(P3(a).fit(X2[tr], y[tr]).predict(X2[te]))
    r9["full5"].append(metrics(np.concatenate(ys), np.concatenate(ps))["rmse"])
    r9["full5_foldmean"].append(R(np.mean([metrics(a, b)["rmse"] for a, b in zip(ys, ps)])))
# 그림: 한 회차(첫 분할)의 학습 조건 평균 · 노화별 적합 곡선
tr0, te0 = gss[0]
sub = d.iloc[tr0].groupby(["aging", "T_K"]).density.mean().reset_index()
r9["ex_points"] = [[int(r.aging), int(r.T_K), R(r.density)] for r in sub.itertuples()]
Tg = np.linspace(133, 433, 61); r9["T_grid"] = [R(v, 1) for v in Tg]; r9["ex_curves"] = []
for a in AL:
    m = P3(a).fit(X2[tr0], y[tr0]); r9["ex_curves"].append([[R(v) for v in m.predict(np.c_[Tg, np.full_like(Tg, k)])] for k in range(3)])
# 그림: 336행 전체 학습 · 노화별 적합 곡선(토글 「전체」)
r9["full_curves"] = []
for a in AL:
    m = P3(a).fit(X2, y); r9["full_curves"].append([[R(v) for v in m.predict(np.c_[Tg, np.full_like(Tg, k)])] for k in range(3)])
out["R9"] = r9

# R10 라쏘
P9 = PolynomialFeatures(3, include_bias=False).fit(X2); names = P9.get_feature_names_out(["T", "aging"]).tolist()
r10 = {"names": names, "alpha": [], "n_kept": [], "val": [], "val_foldmean": [], "coef": []}
for a in (0.00001, 0.0001, 0.0003, 0.001, 0.003):
    ys, ps = [], []
    for tr, te in GroupKFold(5).split(X2, y, G):
        ys.append(y[te]); ps.append(make_pipeline(PolynomialFeatures(3, include_bias=False), StandardScaler(), Lasso(alpha=a, max_iter=200000)).fit(X2[tr], y[tr]).predict(X2[te]))
    m = make_pipeline(PolynomialFeatures(3, include_bias=False), StandardScaler(), Lasso(alpha=a, max_iter=200000)).fit(X2, y)
    c = m[-1].coef_
    r10["alpha"].append(a); r10["n_kept"].append(int((np.abs(c) > 0).sum())); r10["val"].append(metrics(np.concatenate(ys), np.concatenate(ps))["rmse"]); r10["val_foldmean"].append(R(np.mean([metrics(a, b)["rmse"] for a, b in zip(ys, ps)]))); r10["coef"].append([R(v, 4) for v in c])
out["R10"] = r10

# R11 편향 · 흩어짐(조건마다 반복 1개 → 54행 × 50벌)
def bv(target, depths):
    rs = np.random.RandomState(SEED)      # 목표 변수마다 같은 시드로 새로 시작
    dd, _, yy = load(target)
    cmean = dd.groupby("cond")[target].mean(); conds = cmean.index.tolist()
    groups = {c: np.where(dd.cond == c)[0] for c in conds}
    Xc = np.array([[dd.T_K[groups[c][0]], dd.aging[groups[c][0]]] for c in conds], float)
    sets = [[rs.choice(groups[c]) for c in conds] for _ in range(50)]
    res, curves = {}, {}
    for dep in depths:
        P = np.array([DecisionTreeRegressor(max_depth=dep, random_state=SEED).fit(Xc, yy[s]).predict(Xc) for s in sets])
        bias = np.sqrt(np.mean((P.mean(0) - cmean.to_numpy()) ** 2)); spread = np.sqrt(np.mean(P.var(0)))
        res[str(dep)] = {"bias": R(bias, 4), "spread": R(spread, 4), "total": R(np.sqrt(bias ** 2 + spread ** 2), 4)}
        un = [i for i, c in enumerate(conds) if Xc[i, 1] == 0]; order = sorted(un, key=lambda i: Xc[i, 0])
        curves[str(dep)] = {"T": [int(Xc[i, 0]) for i in order], "mean": [R(cmean.iloc[i], 4) for i in order], "pred": [[R(P[k, i], 4) for i in order] for k in range(50)]}
    return res, curves
bk, bk_curves = bv("bulk_modulus", range(1, 13)); dn, _ = bv("density", range(1, 13))
out["R11"] = {"bulk_modulus": bk, "density": dn, "curves_bulk": {k: bk_curves[k] for k in ("1", "3", "12")}}

# R12 중첩 교차검증
def nested(target):
    dd, X, yy = load(target); g = dd.cond.to_numpy()
    def sweep(Xa, ya, ga, cv):
        best, bd = 1e9, None
        for dep in range(1, 13):
            ys, ps = [], []
            for tr, te in cv.split(Xa, ya, ga):
                ys.append(ya[te]); ps.append(DecisionTreeRegressor(max_depth=dep, random_state=SEED).fit(Xa[tr], ya[tr]).predict(Xa[te]))
            v = np.mean([metrics(a, b)["rmse"] for a, b in zip(ys, ps)])
            if v < best: best, bd = v, dep
        return bd, best
    d0, v0 = sweep(X, yy, g, GroupKFold(5))
    picks, ys, ps = [], [], []
    for tr, te in GroupKFold(5).split(X, yy, g):
        dep, _ = sweep(X[tr], yy[tr], g[tr], GroupKFold(4)); picks.append(int(dep))
        ys.append(yy[te]); ps.append(DecisionTreeRegressor(max_depth=dep, random_state=SEED).fit(X[tr], yy[tr]).predict(X[te]))
    return {"flat_depth": int(d0), "flat_val": R(v0), "nested_picks": picks, "nested_val": R(np.mean([metrics(a, b)["rmse"] for a, b in zip(ys, ps)]))}
out["R12"] = {"bulk_modulus": nested("bulk_modulus"), "density": nested("density")}

# 슬라이드 36 그림: 비노화 조건 평균 · 최소제곱 기울기
u = d[d.aging == 0].groupby("T_K").density.mean()
lu = LinearRegression().fit(u.index.to_numpy(float)[:, None], u.to_numpy())
out["lsq_unaged"] = {"T": [int(t) for t in u.index], "y": [R(v) for v in u], "slope": R(lu.coef_[0], 7), "intercept": R(lu.intercept_, 5)}

import sklearn
out["env"] = {"sklearn": sklearn.__version__, "numpy": np.__version__, "seed": SEED}
(HERE / "extra_calcs.json").write_text(json.dumps(out, ensure_ascii=False), encoding="utf-8")
print(json.dumps({k: v for k, v in out.items() if k not in ("R6", "R7", "R9", "R11")}, ensure_ascii=False)[:6000])
