# week04 · 힘장 (모듈 M1 · MD 기초)

| 항목 | 내용 |
|---|---|
| 덱 | `slides/W04_힘장.html` (58장 · 89.5분 · 5차시 · v3 · 4-1 힘장 계보 · 4-2 원자 표현 · 타입 · 이면각 · 4-3 전하 · 조합 규칙 · 4-4 경계조건 · 장거리 · 4-5 검증 · 기록 · 만들어 보기) · 54분판 26장 = `docs/덱에서_옮긴_내용.md` §5 장 번호 대응 · v1 28장은 `decks/v1/` |
| 학습목표 | ① 힘장 상수(k · ε · σ · q)가 QM 과 실험 중 무엇으로 정해지는지 항별로 말한다 ② Class I/II · LJ 12-6/9-6 · GAFF2 · OPLS-AA · COMPASS · ClayFF · ReaxFF 를 용도로 구분한다 ③ 분자 준비 4단계(SMILES → 3D → 원자 타입 → AM1-BCC)를 톨루엔으로 설명한다 ④ 세 조합 규칙으로 이종쌍 ε · σ 를 계산한다 ⑤ 주기경계 · 컷오프 · 꼬리 보정 · PPPM · 이웃 목록의 역할과 LAMMPS 명령 세 줄을 읽는다 |
| 선수 지식 | W03 U 5항 식 · LJ 곡선 · 산술 · 기하 평균 |
| 소요 시간 | 강의 89.5분(차시 4-1 19.3 · 4-2 16.4 · 4-3 18.6 · 4-4 17.7 · 4-5 17.5분 · 스크립트 보강 2차 2026-11-27) + 실습 20분 |
| 새 용어 | 덱 26장(5): 원자 타입 · 조합 규칙 · 부분전하 · 1-4 축소 · 이웃 목록 / 덱 46장(6): 연합원자 · 부적절 이면각 · 정전 퍼텐셜 적합 · 분극 · 에너지 이동 · Ewald 분할 / 주기경계조건 · 컷오프(덱 36 · 37장) → `../GLOSSARY.md` |

## 실습 순서 (처음부터 끝까지 이 차례대로)

### 1. 준비물 확인
- **환경** conda `mdai` · RDKit · AmberTools(antechamber · parmchk2 · sqm)가 들어 있다(`../environment.yml`). W01 P1-2 결과 `../week01/out/setup_report.json` 이 ok 인지 확인.
- **이전 주차 산출물** W03 P3-2 결과 `../week03/out/P3-2_result.md`: 내 분자 SMILES(P4-1 의 `--smiles`) · 톨루엔 원자 15 · 결합 15 · 각 24 · 이면각 30(덱 22장에서 대조 · P4-1 결과의 결합 · 각 · 이면각 개수와 같다).
- **노트북** 01 · 02 는 W03 결과 없이 독립 실행된다(덱 2장).
- **MD 워크플로우** `../mdworkflow`(지시문 M-1 · M-2 · `../mdworkflow/README.md`). P4-1 은 ① mol · ② ff 단계만 쓴다.

### 2. 폴더 열기 (매번)
터미널 → `conda activate mdai` → `cd 2026_MOOC_Lecture_Materials_70min/week04` → `claude`. 위 폴더의 강좌 규칙 `../CLAUDE.md` 가 자동으로 읽힌다. 설명서: `../docs/claude_code_quickstart.md` · `../docs/prompt_setup.md`.

### 3. 지시 붙여 넣기 (덱 지시 상자 「복사」 또는 `prompts.md`)
[ ] 안만 바꾼다 · 지시 1개 = 대화 1개(주제가 바뀌면 `/clear`) · 결과 = `out/P4-n_result.md` (Claude Code 가 저장).

| 차례 | 지시 | 덱 장 | 쓰는 파일 | 결과 위치 |
|---|---|---|---|---|
| ① | **P4-1** 내 분자의 GAFF2 타입 · AM1-BCC 전하 직접 생성(MD 워크플로우 mol · ff) · 톨루엔 먼저 → 같은 대화에서 내 재료 분자(`--smiles` 와 이름) | 34장 | `../mdworkflow/mdwf.py` · `data/Toluene_gaff2.json`(비교 기준) | `out/P4-1_result.md` · `../mdworkflow/ws/mol/<이름>.*` · `../mdworkflow/ws/ff/<이름>_gaff2.json` |
| ② | **P4-2** 노트북 01 · 02 실행 → 이종쌍 표 · 컷오프 스캔 결과 읽기 → 최대 컷오프 · 1 % 이내 최소 컷오프 | 55장 | `notebooks/01_mixing_rules.ipynb` · `notebooks/02_pbc_cutoff.ipynb` (`scripts/ff_tools.py` 와 같은 계산) | `out/mixing_table.csv` · `out/cutoff_scan.json` · 그림 2개 · `out/P4-2_result.md` |
| ③ | 바꿔 보기(번호 없음) 컷오프 8 → 12 Å · 10 Å 행(보정 후 −0.05 % · 쌍 5,373) 확인 | 56장 | `out/cutoff_scan.json` | (제출 안 함) |
| ④ | **P4-3** 내 재료의 힘장 설정 표 · in 파일 네 줄 · 혼용 위험 3가지 | 57장 | `out/cutoff_scan.json` (없으면 `expected_output/cutoff_scan.json`) | `out/P4-3_result.md` |
| 선택 | 「`@live/mixing_rules.ipynb` 를 실행하고 결과를 요약해」 | 33장 조작형 | `live/mixing_rules.ipynb` | 노트북 출력 |

- 노트북 차례 · 시간: **01** GAFF2 32타입 + ClayFF 4원소 → 세 규칙 이종쌍 표 666쌍 · 멱평균 부등식 확인 · ca–hc 곡선 (8분) → **02** LJ 유체 216입자 · 최소 이미지 · 컷오프 6/8/10/12 Å · 꼬리 보정 → `out/cutoff_scan.json` (10분 · 계산 30초 이내 · 격리 mdai 실측 약 5 s)
- 노트북 지시는 「`@notebooks/01_mixing_rules.ipynb` 를 실행하고 결과를 요약해」 처럼 한다. Claude Code 가 주차 폴더에서 `python ../run_nb.py notebooks/<이름>.ipynb` 로 실행한다. 그림을 직접 보려면 `jupyter lab` 으로 연다.
- P4-1 은 MD 워크플로우의 `python ../mdworkflow/mdwf.py mol` · `ff` 로 톨루엔의 GAFF2 타입 · AM1-BCC 전하를 직접 만든다. 만든 톨루엔은 `data/Toluene_gaff2.json`(참고 사례 · 연구 플랫폼 결과)과 타입 · 전하 · 결합 매개변수가 같다(원자 번호 순서만 다름). 결과 파일 `../mdworkflow/ws/ff/Toluene_gaff2.json` 은 W06 의 MD 워크플로우 ③ build 에서 쓴다.
- 보충 표: `docs/forcefield_tables.md` · v1 덱의 표 7장(힘장 8종 · 전하 방법 7종 · 네 힘장 비교 · 계 크기 · 이웃 목록 인수 · Ewald 세부) 전문.

### 4. 승인
- 승인 창에서 무엇을 실행 · 어느 경로에 쓰는지 읽고 승인한다(W02 덱 15 · 16장).
- P4-1: `python ../mdworkflow/mdwf.py mol Toluene` · `python ../mdworkflow/mdwf.py ff Toluene` 인지 확인(antechamber · parmchk2 · tleap 실행 · `../mdworkflow/ws/` 에 씀). `mdwf/` 코드를 고치자고 하면 거절한다(지시문 「mdwf/ 는 고치지 말고」).
- P4-2: `python ../run_nb.py notebooks/01_mixing_rules.ipynb notebooks/02_pbc_cutoff.ipynb` 인지 확인 · 이어서 `python3 scripts/ff_tools.py` (아래 5절 주의).
- 오류가 나면 Claude Code 가 마지막 오류 줄과 원인을 먼저 보고한다 → 조치도 승인한 뒤에만 실행된다.

### 5. 결과 위치
- `out/`: `P4-1_result.md` · `mixing_table.csv` · `mixing_ca_hc.png` · `cutoff_scan.json` · `cutoff_scan.png` · `P4-2_result.md` · `P4-3_result.md` · (스크립트를 돌리면) `mixing_examples.json`
- MD 워크플로우: `../mdworkflow/ws/mol/<이름>.mol · .pdb · .json` · `../mdworkflow/ws/ff/<이름>_gaff2.json`
- **주의** 노트북 02 의 마지막 셀(선택 · W03 상자 64입자 스캔)이 `out/cutoff_scan.json` 을 64입자 값(N 64 · L_A 17.472)으로 덮어쓴다. 노트북을 실행한 뒤 `python3 scripts/ff_tools.py` 를 한 번 더 돌리면 `out/` 세 파일(`mixing_table.csv` · `mixing_examples.json` · `cutoff_scan.json`)이 216입자 기준으로 다시 만들어진다(실측 약 2 s). P4-2 답 · P4-3 근거는 N 216 파일로 읽는다.

### 6. 기준 결과와 비교 (`expected_output/`)
| 결과 | 기준 | 판정 |
|---|---|---|
| `out/mixing_table.csv` | `expected_output/mixing_table.csv` · 36타입 × 3규칙 = 666쌍 | 파일 전체 동일(입력 · 식 고정) |
| `out/cutoff_scan.json` | `expected_output/cutoff_scan.json` · N 216 · L 26.207 Å · 절단만 6 Å 30.2 % → 12 Å 3.9 % · 꼬리 보정 후 8 Å −0.101 % · 12 Å −0.003 % | 파일 전체 동일(시드 고정) · N 64 이면 5절 주의대로 다시 만든다 |
| `out/mixing_examples.json` (스크립트) | `expected_output/mixing_examples.json` · ca–hc: LB σ 2.958 ε 0.0453 · geo 2.936 · WH 3.058 ε 0.0355 / ca–Si(ClayFF) ε 4.3e−4 | 파일 전체 동일 · 노트북만 돌리면 이 파일은 생기지 않음 |
| P4-1 `../mdworkflow/ws/ff/Toluene_gaff2.json` | `data/Toluene_gaff2.json` · ca 6 · c3 1 · ha 5 · hc 3 · Σq = −1e−6 ≈ 0 · 결합 4종 · 각 5종 · 이면각 6종 · ATTN 0 | 타입 수 · Σq 일치 필수 · 전하 소수 셋째 자리 차이 허용(AM1-BCC 버전 차이 · 덱 34장) |
| P4-2 답 | 덱 55장 · 최대 컷오프 12 Å(2 r_c 24 < L 26.207) · 1 % 이내 최소 8 Å(−0.101 %) | 파일의 L_A 로 계산했는가 |
| P4-3 네 줄 | 덱 57장 · `pair_style lj/cut/coul/long 12.0` · `pair_modify mix arithmetic` · `kspace_style pppm 1.0e-4` · `special_bonds lj 0 0 0.5 coul 0 0 0.833333` | 네 줄 같음 · special_bonds 계 전체 한 줄 |

| 파일 | 내용 |
|---|---|
| `mixing_table.csv` | 36타입 × 3규칙 = 666쌍 |
| `mixing_examples.json` | ca–hc: LB σ 2.958 ε 0.0453 · geo 2.936 · WH 3.058 ε 0.0355 / ca–Si(ClayFF) ε 4.3e−4 |
| `cutoff_scan.json` | N 216 · L 26.2 Å · 절단만 6 Å 30 % → 12 Å 3.9 % · 꼬리 보정 후 8 Å −0.10 % · 12 Å −0.003 % |

### 7. 제출
- `out/mixing_table.csv` · `out/cutoff_scan.json` (N 216) 2개 (W01 덱 50장 주차별 제출 파일)
- 오늘의 산출물(덱 58장): `out/P4-1_result.md` · `mixing_table.csv` · `cutoff_scan.json` · `P4-3_result.md` · P4-1 힘장 파일 `../mdworkflow/ws/ff/<이름>_gaff2.json` 은 W06 build 입력(제출 아님)
- 선택: `live/mixing_rules.ipynb` · 덱 33장 조작형과 같은 계산

스크립트로 한 번에: `python3 scripts/ff_tools.py` (week04 폴더 · mdai) → `out/` 에 3개 파일 (노트북 01 · 02 와 같은 계산). Claude Code 안에서는 앞에 `!` 를 붙인다.

(선택) Colab 에서 열 때: 노트북 첫 셀의 `google.colab` 분기가 저장소를 받아 week04 로 이동한다. 이 강좌의 기본 경로는 위의 Claude Code. P4-1(AmberTools)은 Colab 에서 돌리지 않는다.

## 숫자의 출처
- GAFF2 타입별 ε · σ · 톨루엔 AM1-BCC 전하 · 결합 상수: 참고 사례(연구 플랫폼 결과) `data/forcefield_artifacts/organic_gaff2/*.json` (→ `data/`)
- ClayFF σ · ε · 전하: 연구 플랫폼 `data/forcefields/mineral_lj_catalog.yaml` · `mineral_charge_catalog.yaml` (Cygan 2004)
- 1-4 축소 lj 0.5 / coul 0.833333 · `pair_modify mix arithmetic` · `pair_style lj/cut/coul/long 12.0` · `kspace_style pppm 1.0e-4` · `kspace_modify slab 3.0`: 연구 플랫폼 `src/forcefield/ff_stack.py` · `src/protocols/lammps_force_field.py`
- 12 Å 정규화 값(0.0002 · 0.25) · erfc(3) ≈ 2.2e−5 · neighbor 2.0 bin · 계 크기 권장: 원본 02주차 덱 #24~#27
- 불일치 기록: 원본 02주차 #16 노트의 「GAFF2 ca–ca K 478.4 · r₀ 1.387」은 GAFF 1세대 값. GAFF2 아티팩트(`data/Toluene_gaff2.json`)는 K 354.25 · r₀ 1.3986.

## 체크리스트
- [ ] P4-1 톨루엔: 15원자 전부 타입(ca 6 · c3 1 · ha 5 · hc 3) · Σq = 형식전하 0 · ATTN 0
- [ ] 노트북 01 의 「부등식 위반 0」
- [ ] 노트북 02 의 꼬리 보정 후 8 Å 오차 절댓값 < 1 %
- [ ] W03 상자에서 rc 10 · 12 Å 가 `valid_rc_le_L2 = False`
- [ ] 제출 `out/cutoff_scan.json` 의 N = 216 (64 이면 `python3 scripts/ff_tools.py`)
- [ ] 퀴즈 5문항 (`quiz.md` · 장 번호 = 70분판 덱) · 평가문항 10문항은 따로

## 못 끝냈다면
`expected_output/` 과 대조하고 W05 로 간다. W05 는 이 폴더의 파일을 읽지 않는다. P4-1 의 힘장 파일 `../mdworkflow/ws/ff/Toluene_gaff2.json` 은 W06 MD 워크플로우 build(M-3)가 쓴다. 못 만들었으면 W06 전에 `python ../mdworkflow/mdwf.py mol Toluene` → `python ../mdworkflow/mdwf.py ff Toluene` 을 돌린다(W06 README · 이 폴더의 `data/Toluene_gaff2.json` 은 형식이 달라 대신 쓸 수 없다).

## 폴더
```
week04/
  README.md
  slides/W04_힘장.html
  notebooks/01_mixing_rules.ipynb   02_pbc_cutoff.ipynb
  live/mixing_rules.ipynb           덱 33장 조작형과 같은 계산
  prompts.md                        P4-1 · P4-2 · P4-3 Claude Code 지시문 원문 (덱 34 · 55 · 57장 지시 상자와 같음)
  docs/forcefield_tables.md         v1 표 7장 전문
  docs/덱에서_옮긴_내용.md            70분판에서 뺀 장 · 줄인 문구 · 54분판 → 70분판 장 번호
  scripts/ff_tools.py               노트북 01 · 02 와 같은 계산
  data/gaff2_atom_types.csv  clayff_lj.csv  Toluene_gaff2.json  README.md
  expected_output/mixing_table.csv  mixing_examples.json  cutoff_scan.json
  out/                              실행 결과 (git 제외)
  quiz.md
```
