# week06 · LAMMPS 입력과 구조 생성 (모듈 M2 · LAMMPS)

| 항목 | 내용 |
|---|---|
| 덱 | `slides/W06_LAMMPS입력과구조생성.html` (v3 · 61장 · 69.9분 · 5차시: 6-1 실행 · 명령 체계 · 문서 읽기 · 6-2 입력 스크립트 · 6-3 data · 힘장 파일 · 최소화 · 6-4 출력 · 재시작 · 병렬 · 6-5 Packmol 과 벌크 상자) · 54분판에서 뺀 장 = `docs/덱에서_옮긴_내용.md` · v1 28장은 `decks/v1/` |
| 학습목표 | ① in 스크립트를 5구간(초기화 · 원자 정의 · 힘장 · 실행 설정 · 출력 · 실행)으로 읽는다 ② data 파일의 6절과 타입 번호 ↔ 계수 대응을 말한다 ③ 4단계 프로토콜(최소화 · 어닐링 · 평형화 · 생산)의 조건과 판정을 말한다 ④ 분자 수 · 분자량 · 초기 밀도에서 상자 한 변을 역산한다 ⑤ Packmol 품질 게이트 3(수렴 보고 · 거리 검사 · 시드 변경)을 적용한다 |
| 선수 지식 | W05 실무 순서 5단계 · W02 셸 명령 6 · W04 pair_style · kspace · special_bonds 네 줄 |
| 소요 시간 | 강의 85.9분(차시 6-1 ~ 6-5 = 18.9 · 16.2 · 16.7 · 16.9 · 17.2분) + 실습 25분 |
| 새 용어 (12) | 입력 스크립트 · data 파일 · 패키지 · 초기 구조 · 허용 거리 · 고리 관통(덱 12장) · 명령행 옵션 · 즉시 치환 · 정지 기준 · 재시작 파일 · 유령 원자 · 목적 함수(덱 60장) → `../GLOSSARY.md` |

## 만들어 보기 · Claude Code 지시 (덱 13 · 36장 · `prompts.md`)
- **P6-1** (덱 13장 · 차시 6-1) LJ 유체 실행 · LAMMPS log 읽기 → `out/P6-1_result.md`
- **P6-2** (덱 36장 · 차시 6-3) 톨루엔 상자 실행 · 내 분자의 Packmol 입력 · in 수정 포인트 → `out/P6-2_result.md`
- 차시 6-2 · 6-4 · 6-5 에는 만들어 보기가 없다(6-5 의 상자 계산 = 덱 53장 계산기 · 선택 노트북 아래 7).
- 사용법 = `../docs/prompt_setup.md` · `../docs/claude_code_quickstart.md` (W01 54장).

## 실습 순서 (Claude Code · W01 54장)
0. **준비물**: conda 환경 `mdai`(LAMMPS 22 Jul 2025 Update 6 `lmp` · Packmol(AmberTools 안) 포함 · `../environment.yml`) · Claude Code. 이전 주차 산출물은 필요 없다(W05 결과 미사용 · 덱 2장) — LJ 상자는 `scripts/build_lj_lammps.py` 가 W03 과 같은 값으로 다시 만들고, 톨루엔 좌표 · 힘장은 이 폴더 `data/Toluene.mol` · `data/Toluene_gaff2.json` 에 있다. 아래 MD 워크플로우 연결(M-3)만 W04 M-2 산출물 `../mdworkflow/ws/ff/Toluene_gaff2.json` 이 필요하다.
1. **폴더 열기**: 터미널 → `conda activate mdai` → `cd week06` → `claude`. 확인 `lmp -h`(덱 5장) · `lmp` 가 없으면 Claude Code 가 원인 · 조치를 먼저 보고한다.
2. **지시 붙여 넣기**: `prompts.md` 의 P6-1(덱 13장 · 약 5분) → P6-2(덱 36장 · 약 10분) 순서 · 지시 1개 = 대화 1개(주제가 바뀌면 `/clear`) · [ ] 안만 바꾼다. P6-2 는 톨루엔 그대로 먼저 → `[분자 · SMILES · 분자량]` · `[개수]` 를 내 재료로 바꿔 같은 대화에서 다시. 노트북으로 돌리려면 「`@notebooks/01_lammps_first_run.ipynb` 를 실행하고 결과를 요약해」(= week06 폴더에서 `python ../run_nb.py notebooks/01_lammps_first_run.ipynb` · 02 도 같은 방식).
3. **승인**: 승인 창의 명령을 읽고 승인한다 — P6-1 = `python3 scripts/build_lj_lammps.py` → `cd out && lmp -in in.lj -log log.lj`(1초 안) · P6-2 = `python3 scripts/build_toluene_box.py --run-lammps lmp --nsteps 6000`(약 35초) · 결과 파일 `out/P6-n_result.md` · 새 Packmol 입력 저장도 승인한다. `scripts/` 를 고치겠다는 창은 거절한다. 노트북 01 약 3초 · 02 약 40초(2026-11-26 격리 mdai 실측 · 1코어).
4. **결과 위치** (`out/`):
   - P6-1 = `out/lj.data` · `in.lj` · `log.lj` · `lj.lammpstrj` · `lj_final.data`
   - P6-2 = `out/toluene.pdb` · `toluene.inp` · `packmol.log` · `toluene_box.pdb` · `toluene_box.data` · `in.toluene` · `build_report.json` · `log.toluene` · `density.txt` · `prod.lammpstrj` · `final.data` · `final.restart`
   - 노트북 02 로 돌리면 LAMMPS 실행 파일은 `out/run/` 에 생긴다(`out/run/in.toluene` · `log.toluene` · `density.txt` · `final.data` …) · 그림 `out/toluene_run.png`
   - `out/P6-1_result.md` · `P6-2_result.md`
5. **기준 결과와 비교** (`expected_output/` 같은 이름):
   - P6-1: `lj.data` · `in.lj` 글자까지 같음 · `log.lj` thermo 표 21줄 같음(TotEng 23.031 → 23.100 · Density 0.2394 고정) · Loop time 만 컴퓨터마다 다름.
   - P6-2: L 33.69 Å · 원자 750 · 결합 750 · 각 1200 · 이면각 1500 · Σq −5e−5(|Σq| < 1e−4) · 게이트 pass · `toluene.inp` · `in.toluene`(`--nsteps 6000` 일 때 thermo 간격 한 줄만 다름) 같음.
   - 좌표 · 분자간 최소 거리 · 최소화 반복 수 · 밀도 곡선은 Packmol 판 차이(기준 = 20.14.3 · mdai = AmberTools 26 의 21.0.1)로 조금 다르다: 기준 3.283 Å · 973회 · 6 ps 밀도 0.3085 ↔ mdai 실측 3.284 Å · 1,448회 · 0.2951. 판정 = `Total wall time` 이 찍히고 Density 가 0.2 보다 커졌는가.
6. **제출**: `out/log.lj` · `toluene_box.data` · `in.toluene` · `log.toluene` · `build_report.json` · `P6-1_result.md` · `P6-2_result.md` (덱 61장 산출물).
7. **선택** `live/box_calculator.ipynb`: 덱 25장(스크립트 7단락 · 상자 밀도) · 53장(개수 역산 계산기)과 같은 계산 · `python ../run_nb.py live/box_calculator.ipynb`.

노트북 없이 직접(week06 폴더 · mdai): `python3 scripts/build_lj_lammps.py --run lmp`(→ `out/log.lj`) · `python3 scripts/build_toluene_box.py --run-lammps lmp --nsteps 6000`(→ `expected_output/` 과 같은 길이 · `--nsteps` 를 빼면 기본 20000 = NPT 20 ps + NVT 10 ps · 약 2.5분). 덱 지시 P6-1 · P6-2 는 이 스크립트와 `lmp -in` 을 Claude Code 가 실행하게 한다. 노트북이 멈추면 이 명령으로 대신한다.

MD 워크플로우 연결(`../mdworkflow` · ③ build · 지시문 M-3 · 덱 53장 아래 줄): 같은 식 L = (N·M / (ρ0·N_A))^(1/3) 으로 한 변을 역산하고 한 종류 분자만 채운 단분자 상자 → 같은 품질 게이트(분자간 최소 거리 ≥ 0.9 × tolerance · 시드 바꿔 3회) → LAMMPS data. `python ../mdworkflow/mdwf.py build --id tol50 --comp Toluene=50 --rho0 0.2 --tol 3.0` → L 33.69 Å(이 주차와 같은 조건). build 의 기본값은 ρ0 0.5 · tolerance 2.0 Å 이므로 이 주차 권장 조건은 옵션으로 준다. 힘장 파일은 W04 P4-1(M-2)에서 만든 `../mdworkflow/ws/ff/Toluene_gaff2.json` 을 쓴다. W04 M-2 를 하지 않았으면 먼저 `python ../mdworkflow/mdwf.py mol Toluene` → `python ../mdworkflow/mdwf.py ff Toluene`(① · ② · 실측 수 초)을 돌린다. 이 폴더의 `data/Toluene_gaff2.json` 은 좌표 열이 없는 다른 형식이라 `ws/ff/` 에 복사해 쓸 수 없다(`KeyError: 'xyz'` · 2026-11-26 실측).

(선택) Colab 을 쓸 때: 노트북 01 · 02 의 첫 셀이 Colab 에서만 저장소를 받고 LAMMPS · Packmol 을 설치한다(약 3분 · `docs/checklist_and_commands.md` §7 · `../docs/colab_quickstart.md`).

## 숫자의 출처
- 톨루엔 셀: `data/Toluene.mol` · `data/Toluene_gaff2.json` (GAFF2 + AM1-BCC 공개 파라미터) → N 50 · ρ0 0.2 → L 33.69 Å · Packmol 최소 분자간 거리 3.283 Å · 750/750/1200/1500 · Σq −5e−5 (`out/build_report.json`)
- 실제 실행(mdai · LAMMPS 22 Jul 2025 Update 6 · 1코어): 최소화 973스텝 E 993 → −276 kcal/mol · NPT 6 ps 밀도 0.200 → 0.309 g/cm³ · 6,000스텝 15.2 s(1 ns ≈ 39 분) · LJ 64원자 1,000스텝 0.021 s (`expected_output/log.toluene` · `log.lj`)
- 스타일 선언 순서: `pair_style` 등이 `read_data` 보다 뒤에 있으면 `ERROR: Must define pair_style before Pair Coeffs` (1차 실행에서 실제 발생 → 스크립트 수정)
- in 스크립트 7단락 · 구간별 셀 밀도(M 82,950 · L 62/55/54 → 0.58/0.83/0.87) · 프로토콜 조건 · 개수 역산 예(80 Å · ρ 1.0 · M̄ 480 → 640) · 품질 게이트 스윕(25 · 58 · 92 %) · 165건 중 96건 관통: 원본 04주차 덱 #20 · #23 · #25 · #34 · #37
- 패키지 4 · 설치 명령: 원본 04#7 · #10 · `../environment.yml` · mdai `lmp -h` 출력 · 이전 버전 고정 명령 = `docs/checklist_and_commands.md` §7

## 기대 결과 (`expected_output/`)
| 파일 | 내용 |
|---|---|
| `lj.data` · `in.lj` · `log.lj` | LJ 유체 64원자 · NVE 1,000스텝 · TotEng 23.031 → 23.100 · Density 0.2394 |
| `toluene.inp` · `packmol.log` · `toluene_box.data` · `build_report.json` | Packmol 입력 · 로그 · data 750원자 · 게이트 pass |
| `in.toluene` · `log.toluene` · `density.txt` · `final.data` · `prod.lammpstrj` | 최소화 + NPT 6 ps + NVT 3 ps (단축 실행 = 노트북 02 · `--nsteps 6000`) · `final.restart` 는 넣지 않음(이진 파일) |

기준 결과는 Packmol 20.14.3 · LAMMPS 22 Jul 2025 Update 6 · 1코어로 만들었다. 강좌 환경 mdai 의 Packmol(21.0.1)로 다시 돌리면 톨루엔 좌표가 조금 달라진다(비교 폭 = 위 실습 순서 5).

## 보충
`docs/checklist_and_commands.md`: v1 덱의 표 · 체크리스트 6 · 출력 4종 · 프로토콜 표 · 메탄 data 예 · 설치 규칙 전문 · 이전 버전 고정 설치 명령. `docs/install_gpu.md`: 소스 빌드 · GPU · KOKKOS(선택).

## 체크리스트
- [ ] `log.lj` 에 `Total wall time` · Density 열 일정
- [ ] `build_report.json` `pass: true` · atoms 750
- [ ] `log.toluene` Density 0.2 → 상승
- [ ] 퀴즈 5문항 (`quiz.md`)

## 못 끝냈다면
W07 실습은 이번 주 결과 파일을 입력으로 쓰지 않는다. W07 의 템플릿은 `week07/data/in.lj.template`(LJ 유체)이고 `in.toluene` 은 같은 방식의 본보기로만 본다(W07 README 준비물). 못 끝낸 지시는 `expected_output/` 의 data · in · log 와 대조해 읽고 W07 로 간다. 이 폴더의 `scripts/` · `data/` 는 W08 · W10 이 그대로 읽으므로 지우거나 옮기지 않는다.
