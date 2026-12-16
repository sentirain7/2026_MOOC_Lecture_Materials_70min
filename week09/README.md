# week09 · 물성 산출: 밀도 · T_g · CED · 용해도 · 점도 · 후처리 자동화 (모듈 M3 · 물성 · 소재)

| 항목 | 내용 |
|---|---|
| 덱 | `slides/W09_물성산출.html` (슬라이드 56개 · 5차시: 9-1 후처리 개관 · 밀도 · 체적탄성률 / 9-2 온도 스윕 물성(T_g · 열팽창 · 비열) / 9-3 CED · 용해도 파라미터 · 구조 / 9-4 점도 · 확산 / 9-5 후처리 자동화 · 오차 · 실험값 비교) · 이전 덱에서 뺀 슬라이드 = `docs/덱에서_옮긴_내용.md` |
| 학습목표 | ① 궤적 하나에서 나오는 물성 5 갈래(부피 통계 · 에너지 차 · 자기상관 · 계면 · 공통 규칙)를 말하고 밀도를 평균 ± 블록 SE 로 보고한다 ② CED 를 Method A(직접) · B(간접 차감) 두 경로로 구해 비교하고 δ = √CED 로 상용성을 판정한다 ③ Green–Kubo 러닝 적분의 평탄 구간이 왜 필요한지 곡선으로 설명한다 ④ 후처리 체인(폴더 하나 → 표 한 줄)을 돌리고 flags 열의 뜻을 안다 |
| 선수 지식 | W05 블록 평균 · t_eq · W06 in/data · W08 셀 |
| 소요 시간 | 실습 25분(체인 실행 약 7분 · 1코어 · 2026-11-26 격리 mdai 실측 430 s) |
| 새 용어 (5 + 6) | 후처리 · 응집에너지밀도(CED) · 용해도 파라미터(δ) · Green–Kubo 적분 · 유리전이 꺾임(T_g)(덱 슬라이드 53) + 체적탄성률 · 열팽창계수 · 비열 · 기화열 · 동경분포함수 · 비평형 MD(덱 슬라이드 54) → `../GLOSSARY.md` |

## 만들어 보기 · Claude Code 지시 (덱 슬라이드 11 · 32 · 55 · `prompts.md`)
- **P9-1** (덱 슬라이드 11 · 차시 9-1) 로그 → `density.json` → 보고 문장 → `out/P9-1_result.md`
- **P9-2** (덱 슬라이드 32 · 차시 9-3) `ced_method_ab.py` → `ced.json` → 두 경로 차이 점검 표 → `out/P9-2_result.md`
- **P9-3** (덱 슬라이드 55 · 차시 9-5) `postprocess_all.py` → `results.csv` 열 ↔ 내 파일 대응표 → `out/P9-3_result.md`
- 차시 9-2 · 9-4 에는 만들어 보기가 없다(조작형 = 덱 슬라이드 36 · 42 · 두 차시의 결과 파일 = 체인의 `tg.json` · `viscosity_gk.json`). 지시 사용법 = `../docs/prompt_setup.md`.

## 실습 순서 (Claude Code · `../docs/claude_code_quickstart.md` · W01 슬라이드 54)
0. **준비물**: conda 환경 `mdai`(Python 3.12 · numpy · LAMMPS 22 Jul 2025 `lmp` 포함 · `../environment.yml`) · Claude Code. 이전 주차 산출물은 따로 가져오지 않는다 — W06 톨루엔 50분자 final.data 가 이 폴더 `data/toluene_eq.data` 로 들어 있다(입력 4개 = `data/toluene_eq.data` · `in.prod` · `in.tg` · `in.gas`).
1. **폴더 열기**: 터미널 → `conda activate mdai` → `cd 2026_MOOC_Lecture_Materials_70min/week09` → `claude`. 강좌 규칙 `../CLAUDE.md` 는 자동 적용.
2. **지시 붙여 넣기**: `prompts.md` 의 지시를 붙여 넣고 [ ] 안만 바꾼다. 실습 시간에는 **P9-3(덱 슬라이드 55) 먼저** — 체인이 `out/prod/` · `out/tg/` 와 JSON 4 를 만든다 → 그다음 P9-1(덱 슬라이드 11) · P9-2(덱 슬라이드 32)가 그 `out/prod/` 를 읽는다. 강의 중 덱 순서(11 → 32 → 슬라이드 55)로 해도 된다 — P9-1 · P9-2 지시가 `out/prod/` 가 없으면 `expected_output/prod/` 의 3파일(`log.prod` · `stress.txt` · `nvt_final.data`)을 먼저 복사한다(뒤에 P9-3 이 MD 를 돌리면 `out/prod/` 를 새 결과로 덮어쓴다). 그림까지 보려면 「`@notebooks/01_postprocess.ipynb` 를 실행하고 결과를 요약해」(= `python ../run_nb.py notebooks/01_postprocess.ipynb` · 같은 체인 + 그림 1장 `out/w09_density_gk.png`).
3. **승인**: 승인 창의 명령을 읽고 승인한다 — P9-3 = `python3 scripts/postprocess_all.py --exp-id toluene50_w09 --lmp lmp`(MD 2종 + 후처리 4 · 약 7분: ① prod 약 5분 · ⑤ tg 약 2분) · P9-1 = `python3 scripts/density_from_log.py out/prod/log.prod`(1초 미만) · P9-2 = `python3 scripts/ced_method_ab.py out/prod/nvt_final.data out/prod/log.prod --lmp lmp --gas-steps 20000`(LAMMPS 짧은 실행 52회 · 약 5 ~ 10초). 결과 파일 `out/P9-n_result.md` 저장도 승인한다. `scripts/` · `data/` 를 고치겠다는 창은 거절한다.
4. **결과 위치** (`out/`):
   - `out/prod/` = `log.prod` · `stress.txt` · `npt_final.data` · `nvt_final.data` · `out/tg/` = `log.tg_T*` · `tg_T*.txt` 4쌍
   - `out/density.json` · `density_series.csv` · `ced.json` · `ced_trace.csv` · `ced_tmp/`(분자별 data · 로그) · `viscosity_gk.json` · `gk_curve.csv` · `tg.json` · `vt_points.csv`
   - `out/results.csv`(1행) · `summary.json` · `out/P9-1_result.md` ~ `P9-3_result.md`
5. **기준 결과와 비교** (`expected_output/` 같은 이름): 같은 LAMMPS 판(22 Jul 2025 Update 6) · 1코어 · 같은 seed 면 JSON 4 · `results.csv` · CSV 가 글자까지 같다(2026-11-26 실측 · 전체 MD 다시 실행). `ced_trace.csv` 는 끝자리 부동소수 표기만 다를 수 있다(차 < 1e−12). `summary.json` 의 `wall_s` · 로그의 시간 줄은 컴퓨터마다 달라 비교하지 않는다. 코어 수 · LAMMPS 판이 다르면 궤적이 달라지므로 판정 폭 = 밀도 ±0.015 g/cm³ · CED ±15 MJ/m³(`docs/mdworkflow_link.md` §4)으로 본다. 확인할 값: `density.json` 의 half_diff_pct · `ced.json` 의 diff_pct · `viscosity_gk.json` 의 plateau_reached(true 여도 거짓 평탄 · 덱 슬라이드 37) · `tg.json` 의 n_T · 이번 주 실행은 모두 「수렴 전」(flags = short-run;rho-not-converged). flags 는 `postprocess_all.py` 가 `short-run` 을 늘 붙이고 `rho-not-converged` 만 밀도 판정(전반 · 후반 차 ≥ 0.5 %)에 따라 붙인다 — η 평탄 · Tg 온도점 수 · CED 차는 flags 에 들어가지 않으므로 JSON 에서 따로 본다(덱 슬라이드 47).
6. **제출**: `out/results.csv` · `density.json` · `ced.json` · `viscosity_gk.json` · `tg.json` · `out/P9-1_result.md` ~ `P9-3_result.md`(덱 슬라이드 56 산출물).
7. **바꿔 보기**: 실행 길이를 2 ns · 10 ns 로(덱 슬라이드 50) = `python3 scripts/postprocess_all.py --npt 2000000 --nvt 10000000 --lmp lmp`(`data/in.prod` 의 `run` 두 줄은 `${npt_steps}` · `${nvt_steps}` 변수라 인수로 바꾼다 · 1코어 수 시간 이상) · `python3 scripts/viscosity_gk.py out/prod/stress.txt --tmax 500`(덱 슬라이드 36 조작형과 같은 계산 · 스크립트는 상한 미만 495 fs 까지 적분해 η 0.2514 mPa·s · 조작형 500 fs 칸은 500 fs 점까지 넣어 0.287 로 조금 다름 · `out/viscosity_gk.json` 을 덮어쓰므로 끝나면 `--tmax 2000` 으로 되돌린다).

LAMMPS 가 없을 때: `python3 scripts/postprocess_all.py --exp-id toluene50_w09 --lmp lmp --skip-md` = 재생 모드다(2026-11-26 스크립트 보완). MD 2종(① · ⑤)을 건너뛰고, `out/prod/` · `out/tg/` 가 없으면 `expected_output/` 의 같은 폴더를 복사하며, `lmp` 를 찾지 못하면 ③ `ced_method_ab.py` 대신 `expected_output/ced.json` 을 쓴다. 결과 5개(`density.json` · `ced.json` · `viscosity_gk.json` · `tg.json` · `results.csv`)는 기준과 바이트까지 같다(2026-11-26 격리 mdai · `--lmp` 에 없는 이름을 주어 확인). 덱 슬라이드 55 · P9-3 의 「expected_output/prod 를 out/prod 로 복사한 뒤 --skip-md」 도 같은 결과다. LAMMPS 가 있고 `--skip-md` 로 후처리만 다시 할 때 `out/tg/` 가 없으면 기준 결과의 `tg/` 가 복사된다.

Claude Code 없이 터미널에서 직접: `python3 scripts/postprocess_all.py --exp-id toluene50_w09 --lmp lmp` (week09 폴더 · mdai). 결과 파일은 `out/` 에 그대로 남는다(`git commit` 으로 보관). Colab 은 선택 경로(노트북 첫 셀 주석).

## 못 끝냈다면
W10 실습은 이번 주 결과 파일을 입력으로 쓰지 않는다(W10 은 W08 빌더 `../week08/scripts/stack_cell.py` 로 인장용 셀을 다시 만들거나 `week10/data/` 의 셀을 쓴다 · W10 README 준비물). 못 끝낸 지시는 `expected_output/` 과 대조해 읽고(위 재생 모드로 `out/` 을 채워도 된다) W10 으로 간다. 이번 주 `results.csv` 의 열 구조는 W13 학습 표의 한 행으로 다시 나온다(W13 README 준비물 · 파일은 W13 폴더에 들어 있음).

## 스크립트 (체인 순서)
| 파일 | 역할 | 산출 |
|---|---|---|
| `scripts/run_md.py prod` | W06 final.data → NPT 298 K 30 ps → NVT 20 ps · 응력 xy · xz · yz 5 fs 기록 (`data/in.prod`) | `out/prod/log.prod` · `stress.txt` · `npt_final.data` · `nvt_final.data` |
| `scripts/density_from_log.py` | thermo 블록 → 밀도 시계열 · 누적 평균 · 앞 30 % 폐기 · 블록 10 SE · 전반 · 후반 차 | `density.json` · `density_series.csv` |
| `scripts/ced_method_ab.py` | Method A(벌크 좌표 고정 · 분자 50 run 0) · Method B(기상 분자 1 NVT 20 ps 평균 · 차감) · δ | `ced.json` · `ced_trace.csv` |
| `scripts/viscosity_gk.py` | 응력 자기상관(FFT) → 러닝 적분 η(t) · 성분별 · 평탄 판정 | `viscosity_gk.json` · `gk_curve.csv` |
| `scripts/run_md.py tg` + `scripts/tg_fit.py` | 온도 4점(100 · 175 · 250 · 325 K) × 8 ps NPT → V–T 두 직선 격자 적합 → 교점 | `out/tg/*` · `tg.json` · `vt_points.csv` |
| `scripts/postprocess_all.py` | 위 체인 → `results.csv` 1행(열 = W16 스키마) · `summary.json`(벽시계 · 입력 · 출력) | `results.csv` · `summary.json` |

## MD 워크플로우 연결 (`../mdworkflow` · ⑤ analyze · ⑥ store · 지시문 M-5 · M-6)
`docs/mdworkflow_link.md`: ⑤ analyze = 이번 주 Method A 와 같은 CED 정의(생산 프레임마다 분자를 120 Å 격자로 떼어 LAMMPS rerun 1회) · 밀도 블록 표준오차 · ⑥ store = 계산 1건 = `results.csv` 한 줄(같은 id 거부 · 실패도 `ok=False`) · 힘장 검증 표(톨루엔 · n-데칸 MD vs NIST) · 같은 seed 반복 흔들림(W05 연결). 덱 슬라이드 24(CED 두 경로) · 슬라이드 46(후처리 체인) 아래 줄과 슬라이드 26 · 48 출처 줄이 이 문서를 가리킨다. 참고 사례(연구 플랫폼 결과)는 CED 를 B 로, MD 워크플로우는 A 로 고정한다.

## 숫자의 출처
- 물성 5 갈래 · 밀도 식 · 수렴 이유 · P(V) · α · T_g 절차 · 냉각률 · CED 정의 · 두 분자 예시(−12.4 kcal/mol · 1.2 nm³ → 71.8 MJ/m³ · δ 8.5) · Method A/B · 숫자 예(−43,490 · −17,820 · 482,000 Å³ → 370 MJ/m³ · δ 19.2) · |Δδ| 판정 3 · Green–Kubo 식 · 설정 · MSD 3구간 · 규칙 5 · 오차 2종 · 시드 표 · 예산 표: 원본 06주차 덱 #6~#28 (전문 = `docs/postprocess_notes.md`)
- 단위 상수: kcal/mol/Å³ → MJ/m³ 6.9477 · GK 7.436e−10 (연구 플랫폼 `src/metrics/viscosity.py`) · CED = E_intra 차감(연구 플랫폼 `src/metrics/ced.py`) · T_g 격자 적합(연구 플랫폼 `src/metrics/tg.py`)
- 이번 주 실행값(덱 슬라이드 2 · 6 · 7 · 8 · 11 · 13 · 17 · 18 · 24 · 25 · 32 · 35 · 36 · 37 · 46 · 47 · 50 · 55 · `expected_output/*.json`): 이 저장소에서 2026-11-08 mdai LAMMPS 22 Jul 2025 · 1코어로 실제 실행(2026-11-26 격리 mdai 에서 전체 다시 실행 → 같은 값) · 수십 ps 라 **수렴 전 · 형태만**(flags 열 기록). 톨루엔 참고 실험값(δ ≈ 18.2 MPa^0.5 · η ≈ 0.56 mPa·s · 298 K)은 「확인 필요」.
