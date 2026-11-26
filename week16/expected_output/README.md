# week16 · expected_output (기준 결과)

만든 날 2026-11-08(mdai · Python 3.11 · scikit-learn) · 2026-11-26 격리 mdai(Python 3.12.16 · scikit-learn 1.9.1 · numpy 2.5.4)로 다시 돌려 아래 판정을 확인했다. 모든 명령은 week16 폴더에서 실행한다.

| 파일 | 만드는 명령(또는 노트북 셀) | 같은 결과 판정 |
|---|---|---|
| `curation.json` · `curated612.csv` | `python3 scripts/curate.py data/core672.csv --fixed data/features614.csv --out out/curation.json --csv out/curated612.csv`(노트북 01 셀 ② · P16-1 · `--fixed` 는 기본값이라 빼도 같음) | 바이트 같음 · 672 → 표시 56 → 614 → 재라벨 182 · K 재백필 36 → 중복 0 → 612(결측 2) |
| `pareto.json` | `python3 scripts/pareto.py out/curated612.csv --ref 1.0,250 --out out/pareto.json`(노트북 01 셀 ③) | 바이트 같음 · 전선 6점 · HV 871.28 · 참조점 (3, 350) HV 180.97 |
| `ehvi.json` | `python3 scripts/ehvi_select.py data/features614.csv out/curated612.csv --obs 400 --batch 3 --out out/ehvi.json`(노트북 01 셀 ④ · P16-2 · 약 17 s · 수렴 경고 5건) | 아래 값이 같으면 일치: 홀드아웃 RMSE K 0.415 · CED 6.4 · `picks` 3건(조건 · μ · σ · 실제값) · `top12_first_round` · HV 865.06 → 871.28(+6.22) · 무작위 +0.09 · 1.5 % · seed 7 · 표본 512. 허용 차이 = `kernel` 문자열의 길이척도(상한 1e5 근처 · 거의 쓰이지 않는 특징) · `candidates_all` 일부 후보 예측 평균 K 의 셋째 자리 ±0.001(2026-11-26 재실행에서 212개 중 4개) |
| `md_vs_exp.json` | `python3 scripts/md_vs_exp.py data/density_match28.csv data/tg_pairs8.csv --delta data/an116_exp_unified.json --out out/md_vs_exp.json`(노트북 02 셀 ②) | 바이트 같음 · 밀도 28점 중앙 2.33 % · MAE 0.033 · 26점 낮음 · Tg 차이 11.1 ~ 65.5 K · Δ 4.72 ± 0.39 |
| `checklist.json` | `cp -rn expected_output/example_project out/my_project` → `python3 scripts/final_project_check.py out/my_project --out out/checklist.json`(노트북 02 셀 ④ · P16-3) | 요건 100 / 100 · 슬라이드 0장 ✗ · 기준 파일은 `out/example_project` 에서 만들어 `project` 값만 다름. 폴더 없이 실행하면 0 / 100(오류 아님 · 빈 폴더 점검) |
| `w16_deck_data.json` | `python3 scripts/export_deck_data.py out --out out/w16_deck_data.json`(덱이 읽는 묶음 · 새 값 없음) | 위 `ehvi.json` · `checklist.json` 의 허용 차이만 그대로 옮겨짐 |
| `example_project/` | 이번 주 실행 결과를 제출 형식으로 옮긴 견본(새 값 없음 · `docs/final_project.md`) | 점검 기준 = 위 `checklist.json` |

- 노트북 전체: `python ../run_nb.py notebooks/01_curate_pareto.ipynb notebooks/02_validate_submit.ipynb`(01 약 22 s · 02 약 4 s · 2026-11-26).
- 덱 70분판 새 장 숫자 재현: `python3 docs/w70_calc.py` → `docs/w70_calc_result.json` 과 같음(2026-11-26 재실행 확인).
