# week13 · 기계학습 기초: 분할 · 누수 · 지표 · 선형 → 트리 (모듈 M4 · 도구 주차)

| 항목 | 내용 |
|---|---|
| 덱 | `slides/W13_기계학습기초.html` (v3 · 70분판 56장 · 88분 · 5차시(20.3 · 17.3 · 16.3 · 15.3 · 18.8분): 13-1 데이터 표 · 전처리 / 13-2 분할 · 누수 · 교차검증 / 13-3 지표 · 기준선 / 13-4 선형 모델 · 공선성 · 규제 / 13-5 트리 · 편향–분산 · 하이퍼파라미터) · 54분판(27장)에서 바꾼 문구 = `docs/덱에서_옮긴_내용.md` |
| 학습목표 | ① MD 결과 표에서 한 행 · 그룹 열 · 목표 변수 · MD 반복 오차를 정의한다 ② 분할 4종(행 무작위 · 조건 그룹 · 노화 상태 빼기 · 온도 외삽)으로 같은 모델을 평가하고 누수를 진단한다 ③ RMSE · MAE · R² 를 시험 범위 · n · 반복 오차와 함께 보고한다 ④ 선형 · 트리 · 숲의 외삽 한계와 깊이에 따른 과적합을 확인한다 |
| 선수 지식 | W01 54장(Claude Code 실습 환경) · W09 `results.csv` 열 구조(밀도 · CED · 체적탄성률) · W12 49 · 50장(MLIP 학습 = 지난 주차 연결 · 덱 2장) |
| 소요 시간 | 덱 88분(만들어 보기 3장 포함 · 12 · 24 · 53장 · 2026-11-27 강의 원고 보강: 처음 나오는 용어 설명 · 차시별 이론 설명 +18.5분) + 실습 약 10분(노트북 2개 · CPU · 실행 시간: 노트북 01 약 15 s · 노트북 02 약 15 s · 2026-11-26 격리 mdai 측정) · 54분판 기준은 강의 54분 |
| 새 용어 (5 + 6) | 지도학습 · 분할 · 누수 · 과적합 · 결정계수 R²(덱 11장) · 교차검증 · 표준화 · 원핫 부호화 · 규제 · 편향–분산 상충 · 하이퍼파라미터(덱 55장) → `../GLOSSARY.md` |
| 도구 주차 | 새 물리 없음 · 다음 주차(W14 대리모델 · W15 불확실성 · W16 역설계 검증)가 쓰는 분할 · 지표 · 보고 형식만 |

## 만들어 보기 (덱 12 · 24 · 53장 · Claude Code 지시문 = `prompts.md`)
- **P13-1** 내 데이터의 행 · 그룹 · 목표 변수 정의표 → `out/P13-1_result.md`
- **P13-2** split_compare ▶ → 분할 4종 표 · 보고 문장 → `out/P13-2_result.md`
- **P13-3** fit_linear_tree ▶ → 깊이 선택 · 근거 2줄 → `out/P13-3_result.md`

## 실습 기본 순서 (처음부터 제출까지)
0. **준비물**
   - 환경 `mdai`(scikit-learn · pandas · matplotlib · nbclient 포함 · `../environment.yml`) · Claude Code · 설치 · 조작 = `../docs/claude_code_quickstart.md`(W01 54장)
   - 이전 주차 산출물: 파일로 받는 것은 없다. 데이터 `data/bulk_md_373.csv`(참고 사례 · 336행 사용)가 이 폴더에 들어 있다. W09 `results.csv` 의 한 줄 = 오늘 표의 한 행(밀도 · CED · 체적탄성률 열 · 덱 3장 강좌 안의 위치) · W12 49 · 50장 MLIP 학습을 개념으로 잇는다(덱 2장).
   - 내 연구 데이터의 재료 · 측정 종류 1개(P13-1 ⑤ 의 [ ] 칸) · 없으면 「아스팔트 바인더 · 벌크 MD 밀도」처럼 이 저장소 데이터로 쓴다.
1. **폴더 열기**: 터미널 → `conda activate mdai` → `cd 2026_MOOC_Lecture_Materials_70min/week13` → `claude`. 강좌 규칙 `../CLAUDE.md` 가 자동 적용된다.
2. **지시 붙여 넣기**: 덱 「만들어 보기」 장의 지시 상자(= `prompts.md` 같은 번호)를 붙여 넣고 [ ] 안만 바꾼다. 사용법 = `../docs/prompt_setup.md`(W01 54장). 지시 1개 = 대화 1개(다음 지시 전 `/clear`).
   | 순서 | 덱 장 | 지시 | Claude Code 가 실행하는 것 | 결과 (`out/`) |
   |---|---|---|---|---|
   | ① | 12장 (13-1) | P13-1 행 · 그룹 · 목표 변수 정의표 | `python ../run_nb.py notebooks/01_split_and_leak.ipynb`(셀 1 데이터 요약 → 셀 2 `split_compare.py` → 셀 3 바꿔 보기 · 약 15 s) | `split_compare.json` · 노트북 01 출력(노트북 파일에 저장) · `P13-1_result.md` |
   | ② | 24장 (13-2) | P13-2 분할 4종 표 · 보고 문장 | `python3 scripts/split_compare.py`(약 10 s · CPU) | `split_compare.json` · `P13-2_result.md` |
   | ③ | 53장 (13-5) | P13-3 깊이 선택 · 근거 2줄 | `python3 scripts/fit_linear_tree.py`(약 2 s) | `tree_depth.json` · `tree2d.json` · `P13-3_result.md` |
   | ④ | 43 · 48장 근거 | 노트북 02 「@notebooks/02_tree_depth.ipynb 를 실행하고 결과를 요약해」 | `python ../run_nb.py notebooks/02_tree_depth.ipynb`(셀 1 `fit_linear_tree.py` + 깊이 곡선 그림 → 셀 2 `learning_curve.py` · 약 15 s) | `tree_depth.png` · `tree_depth.json` · `learning_curve.json` |
   - 노트북 01 셀 3 은 `SPLIT` 한 줄만 `'random'` ↔ `'loago'` 로 바꿔 숲의 학습 · 시험 RMSE 배율을 본다(덱 20장 무작위 ↔ 노화 빼기). 직접 바꿔 보려면 `jupyter lab`.
   - 노트북 머리 · 주석의 「덱 NN장」은 70분판 번호다(2026-11-26 정리 · 54분판 7 · 12 · 13 · 23 · 24 · 25장 → 12 · 20 · 24 · 48 · 43 · 53장).
3. **승인**: 명령 실행 · 파일 저장 승인 창에서 명령 줄(`run_nb.py` 노트북 경로 · `scripts/` 이름 · `out/` 저장 경로)을 읽고 승인한다. `data/` · `scripts/` · 노트북을 고치자는 요청은 거절한다(다른 깊이 · 모델은 `out/` 아래 새 스크립트로).
4. **결과 위치**: 모두 `out/` 에 남는다 · 대화는 `claude -c` 로 이어서. 노트북은 출력이 노트북 파일에 저장된다(주차 폴더 기준 경로).
5. **기준 결과와 비교** (`expected_output/` · Claude Code 가 `out/` 과 비교해 보고)
   - 같은 mdai(scikit-learn 1.9.1 · seed 42)에서는 `out/` 의 JSON 이 `expected_output/` 의 같은 이름 파일과 내용까지 같다(①~④ 의 4개 + 아래 「스크립트만 한 번에」의 `_ced` · `_bulk_modulus` · `deck_data` 3개 · 2026-11-26 격리 환경 재실행 확인). 판 · 환경이 다르면 아래 값(표기 자릿수)으로 판정한다.
   - 노트북 01 셀 1: 행 336 · 셀 3 · 온도 18(133 ~ 433 K) · 조건 54 · 반복 SD 중앙값 밀도 0.0027 · CED 3.80 · 체적탄성률 0.436
   - `split_compare.json`: 숲 RMSE random 0.0036 · cond 0.0062 · loago 0.0299 g/cm³ · 선형 loago 0.0077 · R² 0.951 · 노트북 01 셀 3 배율 random 1.2 · loago 10.0
   - 보고 문장의 n: 반복 분할(random · cond)은 모델 칸 `n`(68 · 69) · 겹 분할(loago 3겹)은 모델 칸 `n` 336(3겹 시험 점을 모은 수). 분할 칸 `n_test`(loago 114)는 첫 겹의 시험 점 수다.
   - `tree_depth.json`: 최소 깊이 밀도 8 · CED 6 · 체적탄성률 2(검증 0.611 → 깊이 12 0.625 · 학습 0.483 · 반복 SD 0.436 GPa)
6. **제출** (덱 56장): `out/P13-1_result.md` ~ `P13-3_result.md` (Claude Code 가 저장) · `out/split_compare.json` · `out/tree_depth.json` · `out/tree_depth.png`(노트북 02 가 만든 그림 · P13-3 결과에 첨부)
- `scripts/` 는 기준 코드 · 다른 깊이 · 모델을 시험할 때는 `out/` 아래 새 스크립트로 만들어 강좌 결과와 비교한다(`../CLAUDE.md`).
- (선택) Colab: 노트북 첫 셀이 저장소를 받아 `week13` 으로 이동한다.

스크립트만 한 번에 돌릴 때(터미널 · Claude Code 안에서는 앞에 `!`) week13 폴더에서:
```
python3 scripts/split_compare.py && python3 scripts/split_compare.py --target ced && python3 scripts/split_compare.py --target bulk_modulus
python3 scripts/fit_linear_tree.py && python3 scripts/learning_curve.py && python3 scripts/export_deck_data.py
```

## 스크립트
| 파일 | 하는 일 | 출력 |
|---|---|---|
| `common.py` | 데이터 읽기(기본 = AAA1 노화 3셀 336행) · 특징 6개 · 지표 | · |
| `export_dataset.py` | 강사용 · 플랫폼 DB 읽기 전용 → CSV | `data/bulk_md_373.csv` (이미 포함) |
| `split_compare.py` | 모델 4(선형 · 나무 깊이 4 · 나무 제한 없음 · 숲 200) × 분할 4 · 누수 비율 · 파리티 점 | `out/split_compare[_ced·_bulk_modulus].json` |
| `fit_linear_tree.py` | 깊이 1 ~ 12 · 조건 그룹 5겹 vs 무작위 KFold · 2특징 깊이 3 나무 | `out/tree_depth.json` · `out/tree2d.json` |
| `learning_curve.py` | 학습 조건 10 ~ 100 % · 선형 · 숲 | `out/learning_curve.json` |
| `export_deck_data.py` | 위 결과 + 온도 외삽 곡선 → 덱 주입용 한 벌 | `out/deck_data.json` |

## 숫자의 출처
- 데이터 = COMID 플랫폼 벌크 MD 실행(GAFF2 · NPT · `status = completed` 373건 · 2026-07 ~ 09 캠페인). DB 는 읽기 전용으로 한 번 내보냈고 실행 ID 는 순번으로 바꿨다 → `data/README.md`
- 덱 표기(2026-11-14 · 18주 과정): 이 데이터 = **참고 사례 데이터(연구 플랫폼 결과)** · 숫자 그대로. 같은 종류의 내 데이터(분자 · 물성 표)는 W17 · W18 에서 MD 워크플로우(`../mdworkflow/`)와 폐루프(`../loop/`)로 직접 만든다(`loop/ws/<이름>/db/loop_results.csv`).
- 덱의 모든 성능 수치 = 이 폴더의 스크립트를 2026-11-08 에 scikit-learn 1.9.1 (conda env mdai · CPU · seed 42) 로 실제 실행한 값 → `expected_output/`. 노트북을 다시 돌려도 같은 값이 나온다(확인함 · 2026-11-26 격리 mdai 재실행에서도 7개 파일 모두 같음).
- 70분판 새 장 수치(R1 ~ R12 · 표준화 · 릿지 회귀 · 겹 수 · 편향–분산 · 중첩 교차검증) = `python3 docs/extra_calcs.py` → `docs/extra_calcs.json`(2026-11-26 재실행 같은 값).
- 분할 = 평가 질문 · 그룹 조회 실패 시 무작위 대체 금지 · R² 와 시험 범위 · 두 층위 오차: 원본 10주차 보충A #6 · #7 · #10 · #11 · #13 · #15 ~ #19
- 원본의 XGBoost/GP 결과표(프로토콜 8종 · 홀드아웃 · 오프그리드 파리티 · δ 편차 · MD vs 문헌) = `docs/metrics_notes.md`. 불확실성 · 적용 영역(원본 10-S3 · 10-S4)은 W15.

## 기대 결과 (`expected_output/`)
| 파일 | 내용 |
|---|---|
| `split_compare.json` | 밀도 · 336행 · 숲 R² random 0.989 · cond 0.954 · loago 0.268 · t_extrap 0.930 / 선형 loago RMSE 0.0077 · R² 0.951 · MD 반복 SD 0.0027 |
| `split_compare_ced.json` · `split_compare_bulk_modulus.json` | 같은 표 · CED(MJ/m³) · 체적탄성률(GPa) |
| `tree_depth.json` | 최소 깊이: 밀도 8 · CED 6 · 체적탄성률 2(검증 0.611 → 깊이 12 0.625 · 학습 0.483 · 반복 SD 0.436) |
| `tree2d.json` | T_K · aging 2특징 · 깊이 3 · 잎 8 · 학습 RMSE 0.01207 · R² 0.88 |
| `learning_curve.json` | 숲 검증 0.0319(27) → 0.0062(268) · 선형 0.0108 → 0.0064 |
| `deck_data.json` | 덱 주입용 모음 |

## 못 끝냈다면
`expected_output/` 의 JSON 으로 P13-2 · P13-3 을 하고 W14 로 간다. W14 는 이 폴더의 파일을 입력으로 읽지 않는다. 첨가제까지 든 더 큰 표(`week14/data/comid_core672_dataset.csv` · 672행)에 분자 표현자 열을 더하고, 오늘의 그룹 분할 원칙을 조성 그룹 5겹(54그룹)으로, 보고 5칸을 그대로 쓴다(덱 56장).
