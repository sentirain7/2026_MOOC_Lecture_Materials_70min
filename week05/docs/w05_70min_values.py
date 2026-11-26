#!/usr/bin/env python3
"""W05 70분판 덱 새 장 숫자 재현 (2026-11-26 · 덱 05 · 12 · 27 · 28 · 38 · 40 · 42 ~ 44 · 48 · 50장).

정의는 scripts/md_stats.py 와 같다(블록 SE = 블록 평균의 표본표준편차 / √블록 수 · τ_c = 0.5 + Σ C(1 … 첫 0 교차 앞) · N_eff = n / 2τ_c).
입력: data/T_series_week03.csv · expected_output/autocorr.csv · ../week06/expected_output/log.toluene
출력: docs/w05_70min_values.json (덱 화면 숫자와 대조)
실행: python3 docs/w05_70min_values.py (week05 폴더에서)
난수: 48장 부트스트랩 = numpy default_rng(시드 1) · 2,000회
"""
import json, math
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent.parent


def block_se(x, b):
    n = len(x) // b
    if n < 2: return float("nan")
    m = x[: n * b].reshape(n, b).mean(axis=1)
    return float(m.std(ddof=1) / math.sqrt(n))


def autocorr(x, kmax=200):
    x = x - x.mean(); den = float(np.dot(x, x))
    return np.array([np.dot(x[: len(x) - k], x[k:]) / den for k in range(kmax)])


def neff(x):
    ac = autocorr(x); z = int(np.argmax(ac < 0)) or len(ac)
    tau = 0.5 + float(ac[1:z].sum()); return len(x) / (2 * tau), tau


def binom_band(n, lo=0.45, hi=0.55):
    k = np.arange(n + 1); lp = np.array([math.lgamma(n + 1) - math.lgamma(i + 1) - math.lgamma(n - i + 1) for i in k]) - n * math.log(2)
    p = np.exp(lp); m = (k >= lo * n - 1e-9) & (k <= hi * n + 1e-9); return float(p[m].sum())


def log_toluene():
    lines = (HERE.parent / "week06/expected_output/log.toluene").read_text().splitlines()
    runs, cur, hdr = [], None, None
    for ln in lines:
        t = ln.split()
        if t and t[0] == "Step": hdr = t; cur = []; runs.append(cur); continue
        if hdr and t and t[0].isdigit() and len(t) == len(hdr): cur.append(dict(zip(hdr, map(float, t)))); continue
        if t and t[0] == "Loop": hdr = None
    run = runs[1]                                # 두 번째 실행 = fix eq npt 298 K · 1 atm · run 6000 (첫 번째 = 최소화 · 세 번째 = nvt 생산)
    P = np.array([r["Press"] for r in run]); D = np.array([r["Density"] for r in run])
    return {"n_rows": len(run), "step_first": run[0]["Step"], "step_last": run[-1]["Step"], "press_first": round(float(P[0]), 2),
            "press_min": round(float(P.min()), 1), "press_max": round(float(P.max()), 1), "press_std": round(float(P.std()), 1), "press_std_ddof1": round(float(P.std(ddof=1)), 1),
            "dens_first": round(float(D[0]), 5), "dens_second": round(float(D[1]), 5), "dens_last": round(float(D[-1]), 5)}


def main():
    T = np.loadtxt(HERE / "data/T_series_week03.csv", delimiter=",", skiprows=1)[:, 5]
    x = T[60:]                                   # t_eq 60 이후 941점
    out = {}
    # 05 · 12
    out["05_band45_55"] = {str(n): round(binom_band(n) * 100, 2) for n in (4, 100, 1000)}
    out["12_sigmaT_298K"] = {str(n): round(298 * math.sqrt(2 / (3 * n)), 2) for n in (64, 750, 1500, 85000)}
    # 27 · 28
    out["27_28_log_toluene"] = log_toluene()
    # 38 · 폐기 지점 → N_eff
    scan = {}
    for t0 in range(0, 301, 10): scan[str(t0)] = round(neff(T[t0:])[0], 2)
    best = max(scan, key=lambda k: scan[k])
    out["38_neff_scan"] = {"by_discard": scan, "argmax": int(best), "max": scan[best]}
    # 40 · 470점 ↔ 941점
    h = x[:470]
    out["40_sd_se"] = {"470": {"std": round(float(h.std()), 2), "se_block50": round(block_se(h, 50), 2)},
                       "941": {"std": round(float(x.std()), 2), "se_block50": round(block_se(x, 50), 2)}}
    # 42 · 누적 적분
    ac = np.loadtxt(HERE / "expected_output/autocorr.csv", delimiter=",", skiprows=1)[:, 1]
    cum = lambda k: 0.5 + float(ac[1:k].sum())
    out["42_cum_integral"] = {"first_zero": int(np.argmax(ac < 0)), "to_first_zero": round(cum(int(np.argmax(ac < 0))), 1),
                              "to_100": round(cum(101), 1), "to_150": round(cum(151), 1), "to_199": round(cum(200), 1)}
    # 43 · 기록 간격
    out["43_stride"] = {"1_block50": round(block_se(x, 50), 2), "10_n": len(x[::10]), "10_block5": round(block_se(x[::10], 5), 2),
                        "50_n": len(x[::50]), "50_naive": round(float(x[::50].std(ddof=1) / math.sqrt(len(x[::50]))), 2)}
    # 44 · 두 배씩 합치기(Flyvbjerg–Petersen)
    fp, y = [], x.copy()
    for lev in range(8):
        n = len(y); se = float(y.std(ddof=1) / math.sqrt(n)); fp.append({"block": 2 ** lev, "n_blocks": n, "se": round(se, 3), "se_err": round(se / math.sqrt(2 * (n - 1)), 2)})
        y = 0.5 * (y[: n // 2 * 2][0::2] + y[: n // 2 * 2][1::2])
    out["44_blocking"] = fp
    # 48 · 부트스트랩
    R = 2000
    def boot(b):
        rng = np.random.default_rng(1); nb = len(x) // b; blocks = x[: nb * b].reshape(nb, b)
        return float(np.std([blocks[rng.integers(0, nb, nb)].mean() for _ in range(R)], ddof=1))
    out["48_bootstrap_seed1"] = {"point": round(boot(1), 3), "block50": round(boot(50), 2), "block100": round(boot(100), 2)}
    # 50 · 전반 · 후반
    a, b = x[:470], x[470:]
    sa, sb = block_se(a, 50), block_se(b, 50); comb = math.hypot(sa, sb)
    out["50_halves"] = {"mean1": round(float(a.mean()), 1), "se1": round(sa, 1), "mean2": round(float(b.mean()), 1), "se2": round(sb, 1),
                        "diff": round(float(a.mean() - b.mean()), 1), "combined": round(comb, 1), "twice": round(2 * comb, 1)}
    (HERE / "docs/w05_70min_values.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(out, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
