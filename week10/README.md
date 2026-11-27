# week10 · 계면과 부착 (모듈 M3 · 물성 · 소재)

| 항목 | 내용 |
|---|---|
| 덱 | `slides/W10_계면과부착.html` (v3 · 70분판 56장 · 88.1분 · 5차시 · 10-1 계면 인장 프로토콜 / 10-2 분리일 두 경로 · 응집 영역 모델 / 10-3 표면에너지 · 접촉각 · 계면 구조 / 10-4 수분 손상 / 10-5 파괴 모드 · 속도 · 광물 · 보고) · 54분판(27장 · 4차시)에서 뺀 장 = `docs/덱에서_옮긴_내용.md` |
| 학습목표 | ① 인장용 셀이 W08 셀에서 바꾼 3가지(바인더 밀도 · 그립 · 결정 고정 · 덱 4장)를 말하고 인장 설정 5줄을 읽는다(계면 계 규칙 4 · 격자 정합 · 슬래브 두께 ≥ 2 rc · p p f + slab · 힘장 조합 = W08 · `docs/덱에서_옮긴_내용.md`) ② 분리일을 두 경로(힘–거리 적분 · 같은 좌표 에너지 차)로 계산하고 흔한 실수 3을 피한다 ③ 건조 · 습윤 셀을 같은 조건에서 비교하고 에너지비 정의 둘을 구분한다 ④ 노출률 e · 잔류 두께 t_res 로 파괴 모드를 판정하고 값 ± CI (n · 프로토콜) 형식으로 보고한다 ⑤ 표면에너지 · 응집일 · 부착일 · 접촉각으로 부착 값 3종(열역학 부착일 · MD 분리일 · 실험 부착강도)을 구분한다(덱 25 ~ 34장) |
| 선수 지식 | W08 3층 셀(stack_cell.py) · W05 시드 · 블록 평균 · W04 GAFF2 + ClayFF 조합 |
| 소요 시간 | 덱 88.1분(차시 20.6 · 17.8 · 15.2 · 16.4 · 18.1분 · 2026-11-27 스크립트 보강 · 만들어 보기 3장 포함 · 23 · 45 · 55장) + 실습 25분(실행: 인장 건조 약 40 s · 습윤 약 70 s · 노트북 01 약 2분(셀 빌드 2개 포함) · 02 약 4 s · 2026-11-26 격리 mdai 1코어 측정) · 54분판 기준은 강의 50분 + 실습 25분 |
| 새 용어 (5 + 6) | 분리일 · 견인력–분리 관계 · 에너지비 · 파괴 모드 · 노출률(덱 12장) + 표면에너지 · 응집일 · 부착일 · 계면에너지 · 접촉각 · 계면 밀도 분포(덱 34장) → `../GLOSSARY.md` |

## 실습 기본 순서 (처음부터 제출까지)
0. **준비물**
   - 환경 `mdai`(LAMMPS `lmp` · Packmol · numpy · matplotlib · nbclient · `../environment.yml`) · Claude Code · 설치 · 조작 = `../docs/claude_code_quickstart.md`
   - 저장소 전체(`2026_MOOC_Lecture_Materials_70min`): `--build` 로 셀을 새로 만들 때 `../week08/scripts/stack_cell.py` · `../week06/scripts` · `../week06/data/Toluene*.{mol,json}` 을 쓴다. week10 폴더만 따로 복사하면 `ModuleNotFoundError: build_toluene_box` 로 멈춘다(2026-11-26 확인).
   - 이전 주차 산출물: 파일로 받는 것은 없다. 셀은 W08 빌더(`stack_cell.py`)로 다시 만들거나 저장소 제공 셀(`data/dry_final.data` · `data/wet_final.data`)을 쓴다. 덱 2장 「지난 주차 →」 의 W08 3층 셀(`stack_cell.py`) · W09 4장 물성 5 갈래 가운데 「계면」 갈래(W09 `results.csv` 에는 계면 열이 없고 W10 은 그 파일을 읽지도 만들지도 않는다)와 선수 지식(W05 시드 · 블록 평균 · W04 GAFF2 + ClayFF 조합)은 개념으로 이어 받는다.
1. **폴더 열기**: 터미널 → `conda activate mdai` → `cd 2026_MOOC_Lecture_Materials_70min/week10` → `claude`. 강좌 규칙 `../CLAUDE.md` 가 자동 적용된다.
2. **지시 붙여 넣기**: 덱 「만들어 보기」 장의 지시 상자(= `prompts.md` 같은 번호)를 붙여 넣고 [ ] 안만 바꾼다. 사용법 = `../docs/prompt_setup.md`(W01 54장).
   | 순서 | 덱 장 | 지시 | Claude Code 가 실행하는 것 | 결과 (`out/`) | 걸리는 시간 |
   |---|---|---|---|---|---|
   | ① | 23장 (10-2) | P10-1 분리일 검산 · 보고 한 줄 | `python3 scripts/pull_test.py --water 0 --tag dry --build` → `python3 scripts/work_of_separation.py out/dry/pull.csv --smooth 15` | `dry/{in.pull, log.pull, pull.csv, pull.dump, pull_summary.json, wsep.json}` · `P10-1_result.md` | 약 45 s(셀 빌드 약 5 s 포함) |
   | ② | 45장 (10-4) | P10-2 건조 · 습윤 비교표 · ER 정의 | `python3 scripts/pull_test.py --water 10 --tag wet` → `python3 scripts/work_of_separation.py out/wet/pull.csv --smooth 15` → `python3 scripts/fracture_mode.py out/wet/pull.dump` · `… out/dry/pull.dump` | `wet/…` · `{dry,wet}/fracture.json` · `P10-2_result.md` | 약 70 s |
   | ③ | 55장 (10-5) | P10-3 파괴 모드 판정 · 보고 문단 | `python3 scripts/fracture_mode.py out/dry/pull.dump` · `… out/wet/pull.dump` | `{dry,wet}/fracture.json` · `P10-3_result.md` | 1 s 미만 |
   - 같은 계산을 노트북으로: `python ../run_nb.py notebooks/01_pull_test.ipynb`(건조 · 습윤 셀 빌드 + 인장 · 약 2분) → `python ../run_nb.py notebooks/02_wsep_fracture.ipynb`(분리일 · 모드 · 비교표 · 약 4 s). 노트북 02 의 분리일도 평활 기본값(15점)으로 계산해 기준 결과와 같다(아래 5 · 셋째 줄).
3. **승인**: 승인 창에서 명령 줄을 읽고 승인한다. 특히 `--water`(0 = 건조 · 10 = 습윤) · `--tag` · `--build` · `--smooth 15` 를 확인한다. LAMMPS · Packmol 실행은 1건씩 승인 창이 뜬다. `scripts/` · `data/` 를 고치자는 요청은 거절한다.
4. **결과 위치**: 모두 `out/` 에 남는다(`out/dry/` · `out/wet/` · `out/P10-n_result.md`) · 대화는 `claude -c` 로 이어서. 노트북은 출력이 노트북 파일에 저장된다(주차 폴더 기준 경로).
5. **기준 결과와 비교** (`expected_output/{dry,wet,dry_fast,wet_fast}/`)
   - 같은 결과 판정: 같은 mdai(lmp 22 Jul 2025 · 1코어 · `OMP_NUM_THREADS=1`)이면 `in.pull` · `pull.csv` · `pull_summary.json` · `fracture.json` 이 기준 파일과 **바이트 단위로 같다**(`--build` 로 셀을 새로 만들어도 Packmol 시드 20240908 고정이라 같은 셀 · 2026-11-26 4조건 확인). 다른 컴퓨터 · 다른 lmp 판 · 여러 코어에서는 궤적이 달라질 수 있다 → 그때는 모양(피크 뒤 급락)과 모드 판정(건조 = 계면 박리 · 습윤 = 응집)만 같으면 통과.
   - `wsep.json`(`--smooth 15`): 건조 σ_peak 151.5 MPa @ 2.4 Å · 분리 2.85 Å · W_mech 35.8 mJ/m² · W_E 6.3(sd 40.1 / 20.0) / 습윤 245.6 MPa @ 0.75 Å · 분리 2.55 Å · W_mech 77.4 · W_E −311.3(sd 46.9 / 23.9) → 기준 파일과 같아야 한다.
   - `--smooth` 기본값은 15점이다(2026-11-26 스크립트 기본값을 9 → 15 로 바꿈). 빼도 같은 결과이고, 지시문의 `--smooth 15` 는 평활 폭을 보이게 적은 것이다. 옛 기본값 9점으로 돌리면(`--smooth 9`) 건조 258.6 MPa · 45.0 mJ/m² · 습윤 356.9 MPa · 83.2 mJ/m² 로 기준 결과와 다르다. W_E · e · t_res · 모드는 평활과 무관해 같다.
   - `fracture.json`: 건조 e 0.701 · t_res 11.19 Å · `adhesive(계면 박리)` / 습윤 e 0.167 · t_res 11.84 Å · `cohesive(응집 파괴)`
   - 에너지 경로 W_E 는 두 조건 모두 「신뢰 불가」: 건조 = 열 요동 sd(40.1 · 20.0 kcal/mol)가 차이 ΔE(5.7 kcal/mol)보다 큼 · 습윤 = 음수(분리 뒤 에너지가 오히려 낮음 · 셀이 아직 이완 중). 보고는 면적 경로 W_mech 로 한다.
   - P10-1 직접 적분 검산: 15점 이동 평균 σ 의 음수를 0 으로 둔 뒤 사다리꼴 적분 × 0.1 → 35.8 mJ/m²(= W_mech). 원시 σ 를 그대로 적분하면 30.1 · 원시 σ 의 음수만 0 으로 하면 226.0 이라 일치하지 않는다.
6. **제출** (덱 56장): `out/{dry,wet}/pull.csv` · `wsep.json` · `fracture.json` · `out/P10-1_result.md` ~ `P10-3_result.md`

## 못 끝냈다면
W11 실습은 이번 주 결과 파일을 입력으로 쓰지 않는다(W11 README 준비물 「파일로 받는 것은 없다」). 못 끝낸 지시는 `expected_output/{dry,wet}/` 의 `pull.csv` · `wsep.json` · `fracture.json` 과 대조해 읽고 W11 로 간다. 분리일 · 파괴 모드 판정 규칙은 W11 23장 노화 계면 지표로 개념만 이어진다(덱 56장).

## Claude Code 지시문 (덱 「만들어 보기」 장)
`prompts.md`: P10-1 분리일 검산 · 보고 한 줄(23장) · P10-2 건조 · 습윤 비교표 · ER 정의(45장) · P10-3 파괴 모드 판정 · 보고 문단(55장). 결과 = `out/P10-n_result.md`. 사용 환경 = `../docs/prompt_setup.md`.

## 실행 환경 · Claude Code (기본)
터미널 → `conda activate mdai` → `cd 2026_MOOC_Lecture_Materials_70min/week10` → `claude` (설치 · 조작 = `../docs/claude_code_quickstart.md` · 강좌 규칙 = `../CLAUDE.md` 자동 적용). 덱 지시 상자(= `prompts.md`)를 붙여 넣고 [ ] 안만 바꾼다 → LAMMPS · Packmol 명령은 승인 창에서 확인 → `out/` 결과와 `expected_output/` 비교 보고를 읽는다. lmp · packmol = mdai(`../environment.yml`).

## 실습 순서
1. **01** P10-1 · P10-2 지시(덱 23 · 45장) · 같은 계산 = `python ../run_nb.py notebooks/01_pull_test.ipynb`: W08 빌더로 인장용 셀(톨루엔 60분자 · 0.6 g/cm³)을 건조 · 습윤 두 벌 만들고 그립 정속 당김 4,000 스텝 → `out/{dry,wet}/pull.csv` (건조 약 40 s · 습윤 약 70 s · 1코어)
2. **02** P10-3 지시(덱 55장) · 같은 계산 = `python ../run_nb.py notebooks/02_wsep_fracture.ipynb`: `work_of_separation.py`(분리일 2경로) · `fracture_mode.py`(e · t_res · 모드) → `wsep.json` · `fracture.json`
3. **확인** 건조 = 계면 박리(e > 0.5) · 습윤 = 바인더 쪽 파단 · W_mech 가 pull.csv 직접 적분(15점 평활 · 음수 0)과 일치 · 에너지 경로는 「신뢰 불가」(건조 = sd > ΔE · 습윤 = 음수) · 상세 = 위 「실습 기본 순서」 5
4. **제출** `out/{dry,wet}/pull.csv` · `wsep.json` · `fracture.json` · P10-1~3 결과 (덱 56장)
5. **바꿔 보기** `--v 0.005 --steps 2000`(속도 2배 · `python3 scripts/pull_test.py --v 0.005 --steps 2000 --tag dry_fast --cell dry` · 습윤은 `--tag wet_fast --cell wet` · `out/*_fast` · 각 약 20 · 33 s · 덱 50장) · `--water 0 ↔ 10`(덱 42장)
- 노트북 안 「덱 NN장」 표기는 70분판 장 번호다(2026-11-26 정리 · 54분판 01 「5 · 14 · 21장」 → 5 · 23 · 45장 / 02 「11 · 14 · 20 · 26장」 → 15 · 23 · 42 · 55장).

Claude Code 없이 터미널에서 직접(week10 폴더): `python3 scripts/pull_test.py --water 0 --tag dry --build --packmol packmol --lmp lmp` (mdai · numpy · packmol · lmp = `../environment.yml`). Colab 은 선택 경로(노트북 첫 셀 주석).

## 스크립트
| 파일 | 역할 |
|---|---|
| `scripts/pull_test.py` | W08 `stack_cell.py` 호출(--ntol 60 --rho0 0.6) → `in.pull`(슬래브 고정 · 그립 = 바인더 상단 6 Å · fix move linear v · 반력 fix ave/time 20) → LAMMPS 실행 → `pull.csv`(변위 · 반력 · σ MPa · PE · 평균 z) · `pull_summary.json` |
| `scripts/work_of_separation.py` | σ(d) 평활(기본 15점 = 기준 결과 · 덱 수치) · W_mech = ∫σ dd(1 MPa·Å = 0.1 mJ/m²) · W_E = (E_sep − E_int)/A × 694.77 · 피크 · 분리점(피크의 10 %) → `wsep.json` |
| `scripts/fracture_mode.py` | 마지막 덤프 → 노출률 e(2 Å 격자 · 5 Å 안 원자) · t_res(12 Å 안 바인더 z 90 백분위) → e > 0.5 계면 박리 · t_res ≥ z1 응집 · 사이 박층 → `fracture.json` |

## 숫자의 출처
- 실행(이 저장소 · mdai lmp 22 Jul 2025 · 1코어): `expected_output/{dry,wet,dry_fast,wet_fast}/`: 셀 요약 · in.pull · pull.csv · wsep.json(`--smooth 15`) · fracture.json · 로그 머리. 2026-11-26 격리 mdai 재실행으로 4조건 모두 같은 파일임을 확인(`qa/W10/실습점검.md`). 건조 1,440원자(석영 540 · 톨루엔 900) · 습윤 2,067원자(+ 물 627) · 단면 627.1 Å² · v 0.0025 Å/fs(≈ 10¹¹ s⁻¹) · 4,000 스텝. **교육용 축소 실행**: 속도가 캠페인(10⁸~10¹⁰)의 10~1,000배 · 석영 표면 수산화 미적용 · 시드 1 → 값은 모양 확인용 · 정량은 W16.
- 셀 밀도 변경 이유: W08 기본 톨루엔 20분자 · 0.2 g/cm³ 는 기체처럼 성겨 당기면 그냥 흩어진다 → 같은 빌더에 `--ntol 60 --rho0 0.6`(두께 24.4 Å 유지).
- 프로토콜 · 규칙: 원본 06주차 보충A #6~#10(계면 계 규칙 · 인장 설정 · 속도 환산) · #12~#17(분리일 · 같은 좌표 규약 · 견인력–분리 · Weibull 피크) · #19~#22(수분 · ER · 수산화) · #24~#37(파괴 모드 · 변동 · 시드 · 보고) · 07주차 #29~#35(702회 실행 결과 · 스냅샷 · 곡선 · 속도 의존) · 연구 플랫폼 `docs/theory/interface-adhesion-energy.md` §1~§3
- 캠페인 수치(MD 계산값 · 실험값 아님): 연구 플랫폼 `docs/papers/paper13_standard_dry_hydro/data/agg_dry_vs_oh_20260920.csv` · `agg_failure_mode_20260920.csv` · `agg_sio2_hydroxylation_by_T_20260920.csv`(광물 · 표면당 n 117 · 702회 실행) · Weibull 피크 150/185/248 vs 원시 163/199/307 MPa · 요인 효과 45.2/24.2/15.0/11.6 MPa · 시드 CI 표 = 선행 연구 R6
- 덱에서 뺀 원본 내용(전단 식 · 셀 크기 의존성 · 시간 상관 · 조건 격자 · 측면도 · 평면도 규칙 · 결정면 선택) · 덱에서 옮긴 식(분리일 기호식 · 단위 환산 · 에너지비 식 · 2026-11-14) → `docs/interface_notes.md`
