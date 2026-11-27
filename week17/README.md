# week17 · MD 워크플로우 조립: 분자에서 물성까지 (모듈 M5 · 파이프라인)

| 항목 | 내용 |
|---|---|
| 덱 | `slides/W17_MD워크플로우조립.html` (v3 · 56장 · 90.6분 · 5차시(19.4 · 19.3 · 18.1 · 17.5 · 16.3분): 17-1 워크플로우 설계 · 17-2 분자와 힘장 · 17-3 상자와 실행 · 17-4 물성과 검증 · 17-5 기록 · 근거 사슬 · 계산 시간) |
| 학습목표 | ① MD 워크플로우 6단계(mol → ff → build → run → analyze → store)의 넣는 것 · 나오는 것 파일과 자동 확인 항목을 말한다 ② SMILES 한 줄에서 GAFF2 · AM1-BCC 힘장 JSON 을 만들고 자동 검사 4(전하 합 · 타입 빠짐 · 대체 매개변수 · 개수)로 판정한다 ③ 초기 밀도에서 상자 한 변을 역산하고 표준 프로토콜 130 ps 와 실패 규칙 R1 · R2 를 설명한다 ④ 밀도(블록 표준오차) · CED(벌크 − 분자 하나씩 · 재계산)를 구해 NIST 실측 · 반복 흔들림 판정 폭으로 판정한다 ⑤ 후보 8개 시험 결과에서 두 표적을 동시에 맞추는 일이 왜 W18 폐루프로 넘어가는지 말한다 |
| 선수 지식 | W04 원자 타입 · 부분전하 · W05 블록 평균 · NPT · W06 Packmol 상자 · W07 실패 감지 · W09 CED 정의(Method A) |
| 소요 시간 | 강의 90.6분(차시 17-1 19.4 · 17-2 19.3 · 17-3 18.1 · 17-4 17.5 · 17-5 16.3분 · 만들어 보기 3장 포함 · 23 · 35 · 54장 · 2026-11-27 강의 원고 보강: 처음 나오는 용어 설명 · 차시별 이론 설명으로 69.6 → 90.6분) + 실습 약 30분(LAMMPS 실행 약 5분 · 4코어) |
| 새 용어 (6) | 워크플로우 · 부분전하 할당 · 대체 매개변수(ATTN) · 생산 구간 · 재계산(rerun) · 반복 흔들림 → `../GLOSSARY.md` |

## 실습 기본 순서 (처음부터 제출까지)
0. **준비물**
   - 환경 `mdai`: RDKit · AmberTools(antechamber · parmchk2 · tleap · sqm · packmol) · parmed · LAMMPS(`lmp`, OpenMP) · 확인 = `which antechamber packmol lmp` · 설치 = `../docs/install_prompts.md`(I-2)
   - Claude Code · 설치 · 조작 = `../docs/claude_code_quickstart.md`
   - 이전 주차 산출물: 내가 만든 파일은 필요 없다. 저장소에 들어 있는 `../mdworkflow/`(도구) · `../week04/data/Toluene_gaff2.json`(M-2 대조용 W04 참고 결과)만 쓴다. W16 의 다음 계산 고르기(추천 3건 · 바인더 조건)는 개념으로만 잇고 파일로 받지 않는다. 이번 주 연습 분자는 톨루엔이다(덱 2장).
   - 컴퓨터: 4코어 이상 · LAMMPS 실행 1번 약 5분(4코어 단독)
1. **폴더 열기**: 터미널 → `conda activate mdai` → `cd 2026_MOOC_Lecture_Materials_70min/week17` → `claude`. 강좌 규칙 `../CLAUDE.md` 가 자동 적용된다.
2. **지시 붙여 넣기**: 덱 「만들어 보기」 장의 지시 상자(= `prompts.md` 같은 번호)를 차례대로 붙여 넣고 [ ] 안만 바꾼다. 지시 1개 = 대화 1개(주제가 바뀌면 `/clear`). 사용법 = `../docs/prompt_setup.md`(W01 54장).

   | 순서 | 덱 장 | 지시 | Claude Code 가 실행하는 것 | 결과 |
   |---|---|---|---|---|
   | ① | 23장 (17-2) | M-1 분자 3D | `python ../mdworkflow/mdwf.py mol Toluene --ws out/ws` | `out/ws/mol/Toluene.json` · `out/M-1_result.md` |
   | ② | 23장 (17-2) | M-2 힘장 만들기와 검사 | `python ../mdworkflow/mdwf.py ff Toluene --ws out/ws` | `out/ws/ff/Toluene_gaff2.json` · `out/M-2_result.md` |
   | ③ | 35장 (17-3) | M-3 단분자 상자 | `python ../mdworkflow/mdwf.py build --id tol100 --comp Toluene=100 --ws out/ws` | `out/ws/cells/tol100/` · `out/M-3_result.md` |
   | ④ | 35장 (17-3) | M-4 실행과 판독(약 5분) | `python ../mdworkflow/mdwf.py run tol100 --threads 4 --seed 4928460 --ws out/ws` | `out/ws/runs/tol100/` · `out/M-4_result.md` |
   | ⑤ | 54장 (17-5) | M-5 밀도 · CED 판정 | `python ../mdworkflow/mdwf.py analyze tol100 --ws out/ws` | `out/ws/runs/tol100/props.json` · `ced_frames.csv` · `out/M-5_result.md` |
   | ⑥ | 54장 (17-5) | M-6 결과 표 | `python ../mdworkflow/mdwf.py store tol100 --source nist_toluene --ws out/ws` | `out/ws/db/results.csv` · `out/M-6_result.md` |
   | 선택 | 51장 (17-5) | 한 번에(n-데칸) | 아래 「실습 순서」 5 | `out/ws/runs/dec47/` · `results.csv` 한 줄 추가 |

3. **승인**: 명령 실행 · 파일 저장 승인 창에서 명령 줄(분자 이름 · `--id` · `--comp` · `--threads` · `--seed` · `--ws out/ws`)을 읽고 승인한다. `../mdworkflow/mdwf/` 의 강좌 코드를 고치자는 요청은 거절한다. M-4 는 끝날 때까지 약 5분 기다린다.
4. **결과 위치**: 계산 파일 = `out/ws/`(mol · ff · cells · runs · db) · 보고 = `out/M-1_result.md` ~ `out/M-6_result.md` · 대화는 `claude -c` 로 이어서.
5. **기준 결과와 비교** (`expected_output/` · 상세 = `expected_output/README.md` · 항목별 기준 = 아래 「확인」)
   - 분자 · 힘장 · 상자(`mol` · `ff` · `build`): 값이 기준과 같아야 한다(Toluene · tol100 은 숫자까지 같음).
   - 실행 · 물성(`run` · `analyze`): OpenMP 합산 순서 때문에 비트 단위로 같지 않다 → 내 값 − 기준 값이 판정 폭(밀도 ±0.015 g/cm³ · CED ±15 MJ/m³) 안이면 「같은 결과」.
   - 벽시계 · AM1-BCC 시간: 컴퓨터 · 코어 수 · 동시 실행 수에 따라 다르다(비교 대상 아님).
6. **제출** (덱 56장): 아래 「제출」의 파일 · 막힌 단계는 「못 끝냈다면」(재개 지점 = 덱 10장)

## 실행 환경 · Claude Code (기본)
터미널 → `conda activate mdai` → `cd 2026_MOOC_Lecture_Materials_70min/week17` → `claude` (설치 · 조작 = `../docs/claude_code_quickstart.md` · 강좌 규칙 = `../CLAUDE.md` 자동 적용 · 설치 지시문 I-2 = `../docs/install_prompts.md`). 이 주차의 도구는 저장소 맨 위의 `../mdworkflow/` 이다(설명 = `../mdworkflow/README.md`). 모든 명령은 week17 폴더에서 `python ../mdworkflow/mdwf.py <단계> … --ws out/ws` 로 실행하고, 결과는 `out/ws/` (mol · ff · cells · runs · db) 에 남는다. `../mdworkflow/mdwf/` 의 강좌 코드는 고치지 않는다.

필요한 실행 파일(mdai 에 포함): RDKit · AmberTools(antechamber · parmchk2 · tleap · sqm · packmol) · parmed · LAMMPS(`lmp`, OpenMP). 확인: `which antechamber packmol lmp`.

## Claude Code 지시문 (덱 「만들어 보기」 장)
`prompts.md`: M-1 분자 3D · M-2 힘장 만들기와 검사(23장) · M-3 단분자 상자 · M-4 실행과 판독(35장) · M-5 밀도 · CED 판정 · M-6 결과 표(54장) · 한 번에(선택 · 51장). 결과 = `out/M-n_result.md`. 기준 원문 = `../mdworkflow/prompts.md` (week17 경로로 옮긴 판). 사용 환경 = `../docs/prompt_setup.md`.

## 실습 순서
1. **분자 · 힘장** (17-2 · 약 5분) M-1 · M-2 → `out/ws/mol/Toluene.json` · `out/ws/ff/Toluene_gaff2.json` · AM1-BCC 0.2 s. 결과를 `expected_output/Toluene_gaff2.json` 과 `../week04/data/Toluene_gaff2.json` 에 대조.
2. **상자** (17-3) M-3 → `out/ws/cells/tol100/` (Toluene 100분자 · 1,500 원자 · ρ0 0.5 → L 31.278 Å). M-2 를 건너뛰었으면 `expected_output/Toluene_gaff2.json` 을 `out/ws/ff/` 로 복사한 뒤 진행.
3. **실행** (17-3 · 약 5분 · 4코어) M-4 → `out/ws/runs/tol100/` (log.lammps · prod.lammpstrj · status.json). seed 4928460 = 기준 결과와 같은 값.
4. **물성 · 기록** (17-5) M-5 · M-6 → `props.json` · `ced_frames.csv` · `out/ws/db/results.csv` 한 줄. LAMMPS 를 돌리지 못했으면 `expected_output/tol100/props.json` 으로 M-5 의 판정 표만 만든다.
5. **선택** 같은 순서를 n-데칸(`Decane --smiles CCCCCCCCCC` · 47분자) 으로 반복해 덱 41장의 +21 % 를 재현(원인 좁히기 = 45장). 한 번에: `python ../mdworkflow/mdwf.py all --id dec47 --comp Decane=47 --threads 4 --ws out/ws` (mol · ff 는 먼저).

Claude Code 없이 터미널에서 직접(week17 폴더 · mdai): `python ../mdworkflow/mdwf.py mol Toluene --ws out/ws` → `ff Toluene` → `build --id tol100 --comp Toluene=100` → `run tol100 --threads 4 --seed 4928460` → `analyze tol100` → `store tol100 --source nist_toluene` (모두 `--ws out/ws`).

## 확인
- 힘장: `checks.pass` true · 전하 합 −0.000001 · 대체 매개변수 ATTN 0(터미널 요약 줄의 코드 출력 표시 = `빌린 값(ATTN)`) · 결합 15 · 각 24 · 이면각 30 · 비정규 6 · W04 참고 결과와 타입 · 전하 · 결합 값 같음(원자 순서만 다름)
- 상자: Packmol 게이트 1번째 시도 통과 · 분자간 최소 거리 ≥ 1.8 Å (기준 2.166 Å) · 전하 합 |Σq| < 0.01
- 실행: `status.json` 의 attempts 1개 · ok true · 프레임 21
- 물성: 내 값 − 기준 값(`expected_output/tol100/props.json` 0.8703 · 352.3) 이 판정 폭 밀도 ±0.015 g/cm³ · CED ±15 MJ/m³ 안 · 전반/후반 밀도 차 < 1 %
- 기록: `results.csv` 의 열 24개 · 같은 id 재기록 거부

## 제출
`out/ws/ff/Toluene_gaff2.json` · `out/ws/cells/tol100/cell.json` · `out/ws/runs/tol100/status.json` · `out/ws/runs/tol100/props.json` · `out/ws/db/results.csv` · `out/M-1_result.md` ~ `out/M-6_result.md` · 퀴즈 `quiz.md` 답

## 못 끝냈다면
막힌 단계는 `expected_output/` 의 기준 파일로 대신한다(재개 지점 = 덱 10장 · 힘장 → `out/ws/ff/` 복사 · LAMMPS → `expected_output/tol100/props.json` 으로 M-5 판정 표). W18 은 이번 주에 내가 만든 파일을 읽지 않으므로 못 끝냈어도 그대로 진행된다(덱 56장 04).
- W18 재생 모드: `../loop/expected_output/avg_molecule_2target/loop_results.csv` 의 기준 MD 값을 관측 자리에 넣는다(`../loop/scripts/loop_step.py` `run_md()`).
- W18 실행 모드: 같은 `../mdworkflow/` 로 후보마다 새로 계산한다(원자 약 1,500 · 표준 프로토콜 · `../loop/config/loop.yaml` 의 `md`). 계산 1건 = 관측 1개 = `../loop/ws/avg_molecule_2target/db/loop_results.csv` 한 줄(열 13개 · 이 주차 `results.csv` 열 24개와 다른 표).
- 이 폴더에서 W18 이 읽는 파일은 `expected_output/candidates/results.csv`(W18 L-3 실행 모드 대조 기준) 하나다.
- W17 에서 W18 로 가져가는 것(덱 56장 03): 판정 폭 밀도 ±0.015 · CED ±15(W18 42장 재생 · 실행 같은 결과 판정) · 원자 약 1,500 규칙(덱 34장) · 계산 1건 시간(덱 53장).

## 숫자의 출처
- 모든 실행값: `expected_output/` (2026-11-14 · mdai · LAMMPS 22 Jul 2025 - Update 6 · OpenMP 4코어 · 표준 프로토콜 130 ps · seed 4928460) · 각 파일 설명 = `expected_output/README.md`
- 힘장 검증표 · 반복 흔들림 · 판정 폭: `../mdworkflow/README.md` (톨루엔 · n-데칸 NIST 298 K · 밀도 = Lemmon & Span 2006 상태식 · ΔvapH = Majer–Svoboda 식 · NIST Chemistry WebBook)
- 단독 실행 속도 455 스텝/s(약 5분) · 동시 실행 벽시계(검증 3개 405 ~ 454 s · 후보 8개 431 ~ 509 s) · 환경 버전: 0단계 사전 검증 기록
- 표적(밀도 1.018 g/cm³ · CED 354.2 MJ/m³ · 폭 ±0.02 · ±20) · 후보 표(168개 · 원자 15 ~ 96): `../loop/README.md` · `../loop/config/loop.yaml`
- 후보 8개 이름 = 핵-사슬 수 x 사슬 탄소 수 (naph = naphthalene · phen = phenanthrene · dbt = dibenzothiophene · bt = benzothiophene · quin = quinoline · tet = tetralin) · SMILES 규칙 = `../loop/scripts/library.py`
- 덱의 W04 대조: `../week04/data/Toluene_gaff2.json` ↔ `expected_output/Toluene_gaff2.json`
