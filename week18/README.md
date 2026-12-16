# week18 · 폐루프 통합 실습: 아스팔트 평균 분자 역설계 · 최종 프로젝트 (모듈 M5 · 18주 과정의 마지막 주)

| 항목 | 내용 |
|---|---|
| 덱 | `slides/W18_폐루프통합실습.html` (슬라이드 56개 · 5차시: 18-1 문제 · 표적 · 평균 분자 · 18-2 설계 후보 · 기술자 · 초기 설계 · 18-3 대리모델 · 다음 후보 선택 · 18-4 라운드 경로 · 정지 · 설정 · 18-5 볼트 기록 · 실패 원인 · 최종 프로젝트) |
| 학습목표 | ① 논문 노트(Obsidian 볼트)에서 표적 2개(밀도 1.018 g/cm³ · CED 354.2 MJ/m³)를 자동으로 뽑고, CED 표적이 실측 대신 바인더 값 7개의 중앙값인 이유를 말한다 ② 「평균 분자」 단순화의 뜻과 한계를 말하고, 후보 168개 · 기술자 5개 · 초기 설계 6개(최대 최소 거리)를 설명한다 ③ 관측 12개에서 대리모델 3종(gp · rf · xgb)을 단일 제외 교차검증(RMSE · 1σ 포함 비율)으로 비교한다 ④ 체비셰프 EI 로 다음 후보 2개를 고르는 원리를 말하고, 라운드별 경로(최선 d 3.04 → 3.04 → 2.64 → 1.97)와 EHVI 비교를 읽는다 ⑤ 재생 · 실행 모드의 「같은 결과」를 판정하고, 실행 노트 기록 · 한계(힘장 · 단순화 · 짧은 MD)를 최종 프로젝트 제출물로 옮긴다 |
| 선수 지식 | W02 Zotero · Obsidian 볼트 · W09 CED · W11 아스팔트 SARA · 분자 기술자 · W14 · W15 대리모델 · 불확실성 · 획득함수 · W16 체비셰프 스칼라화 · EHVI · 정지 규칙 · W17 MD 워크플로우 · 판정 폭 |
| 소요 시간 | 실습 약 20분(재생 모드 · 전체 약 2.5 s) · 실행 모드를 고르면 후보 1개 약 5분(4코어 · 단독 실행 기준 = `../mdworkflow/README.md`) · 12개 약 1시간. 다른 계산과 함께 돌면 더 걸린다: 기준 사례 12회의 `wall_s` 410.5 ~ 524.6 s(약 7 ~ 9분) · 2026-11-26 격리 mdai 재측정 L-3 naphthalene-1x4 약 8.6분(분자 준비 9 s + 513.8 s) |
| 새 용어 (6) | 평균 분자 · 체비셰프 스칼라화 · 단일 제외 교차검증(LOO) · 재생 모드 · 실행 노트 · 정지 규칙 (덱 슬라이드 14) → `../GLOSSARY.md` |

## 실습 기본 순서 (처음부터 제출까지)
0. **준비물**
   - 환경 `mdai`(RDKit · scikit-learn · XGBoost · PyYAML · 실행 모드는 AmberTools · Packmol · LAMMPS 도 · `../environment.yml`) · Claude Code · 설치 · 조작 = `../docs/claude_code_quickstart.md` · 전체 점검 = `../docs/install_prompts.md` I-5
   - 이전 주차 산출물: 내가 만든 파일은 필요 없다. 저장소에 들어 있는 `../loop/`(폐루프 코드 · 논문 노트 15편 · 서지 `lit/library.bib` · 기준 결과) · `../mdworkflow/`(W17 MD 워크플로우) · `../week17/expected_output/candidates/results.csv`(L-3 · L-8 대조) · `../week16/docs/final_project.md`(제출 형식)만 쓴다. W17 판정 폭 · W16 문제 정의 4칸 · 정지 규칙 · 제출 폴더는 개념으로 잇는다(덱 슬라이드 2 준비물 · 슬라이드 4 강좌 안의 위치).
   - (선택) Zotero · Obsidian: 내 문헌을 더하거나 볼트 그래프를 볼 때만(I-3 · I-4 · 없어도 루프는 돈다).
1. **폴더 열기**: 터미널 → `conda activate mdai` → `cd 2026_MOOC_Lecture_Materials_70min/week18` → `claude`. 강좌 규칙 `../CLAUDE.md` 가 자동 적용된다. 폐루프 명령은 Claude Code 가 `cd ../loop && python scripts/<이름>.py …` 로 실행한다.
2. **지시 붙여 넣기**: 덱 「만들어 보기」 장의 지시 상자(= `prompts.md` 같은 번호)를 아래 순서로 붙여 넣고 [ ] 안만 바꾼다. 지시 1개 = 대화 1개(주제가 바뀌면 `/clear`). 사용법 = `../docs/prompt_setup.md`(W01 슬라이드 54).
   | 순서 | 덱 장 | 지시 | Claude Code 가 실행하는 것 | 결과 |
   |---|---|---|---|---|
   | ① | 슬라이드 23 (18-2) | L-1 문헌 → 표적 | `cd ../loop && python scripts/lit_extract.py` | `../loop/ws/avg_molecule_2target/lit_values.csv` · `lit_targets.json` · `out/L-1_result.md` |
   | ② | 슬라이드 23 (18-2) | L-2 후보 표 | `cd ../loop && python scripts/library.py` | `../loop/ws/avg_molecule_2target/library.csv` · `out/L-2_result.md` |
   | ③ | 슬라이드 33 (18-3) | L-6 한 라운드(라운드 0) | `cd ../loop && python scripts/loop_step.py` | `db/loop_results.csv` 6행 · `state.json` · `../loop/vault/runs/r0_1 ~ r0_6.md` · `../loop/vault/rounds/round_0.md` · `out/L-6_result.md` |
   | ④ | 슬라이드 33 (18-3) | L-5 다음 후보 2개(MD 없음) | `out/` 에 새로 만든 스크립트(`../loop/scripts` 의 surrogate · acquire 함수를 불러 씀 · seed 7 + 1) | `out/L-5_result.md` |
   | ⑤ | 슬라이드 33 (18-3) | 정지까지(L-6 의 `--all`) | `cd ../loop && python scripts/loop_step.py --all` | 결과 표 12행 · 라운드 1 ~ 3 · 실행 노트 12 · 라운드 노트 4 |
   | ⑥ | 슬라이드 25 (18-3) | L-4 대리모델 고르기(관측 12) | `cd ../loop && python scripts/surrogate.py compare` (약 15 s) | `../loop/ws/avg_molecule_2target/model_compare.json` · `out/L-4_result.md` |
   | ⑦ | 슬라이드 54 (18-5) | L-7 볼트 기록 확인 | 노트 읽기 | `out/L-7_result.md` |
   | ⑧ | 슬라이드 54 (18-5) | L-8 기준 사례와 같은지 | 파일 비교 | `out/L-8_result.md` |
   | (선택) | 슬라이드 42 (18-4) | L-3 후보 하나를 MD 로(실행 모드) | `python ../mdworkflow/mdwf.py mol` → `ff` → `all --comp naphthalene-1x4=50 --threads 4 --ws out/ws` | `out/ws/` · `out/L-3_result.md` |
   | (선택) | 슬라이드 39 (18-4) | EHVI 로 바꿔 보기 | 기준 파일 읽기 · 설정 제안 | `out/ehvi.yaml` · `out/L-ehvi_result.md` |
   - 덱에서는 L-4(슬라이드 25)가 L-6(슬라이드 33)보다 앞에 나온다. 관측 0개에서 L-4 를 붙이면 `surrogate.py compare` 가 「관측이 4개 미만 · 초기 설계를 먼저 돌린다」로 멈춘다. 지시가 이때는 실행하지 않고 기준 `model_compare.json` 으로 같은 표를 만들게 하므로 덱 순서대로 붙여도 된다. 실제 비교는 ⑤ 정지까지 돌린 뒤(관측 12) 다시 붙인다. 라운드 0 뒤(관측 6)에도 돌지만, 그 값은 기준 `model_compare.json`(n 12)과 비교하지 않는다.
   - 처음부터 다시 하려면 `../loop/ws/avg_molecule_2target/` 와 `../loop/vault/runs` · `../loop/vault/rounds` 의 생성 파일을 지운다(지우기 전에 승인).
3. **승인**: 명령 실행 · 파일 저장 승인 창에서 명령 줄(`cd ../loop && python scripts/…` · `--all` · `--mode live` 여부 · `--config`)과 저장 경로(`../loop/ws/…` · `../loop/vault/runs` · `rounds` · `out/`)를 읽고 승인한다. `../loop/scripts/` · `../mdworkflow/mdwf/` · `../loop/config/loop.yaml` · `../loop/vault/papers/` 의 값을 고치자는 요청은 거절한다(설정을 바꿀 때는 `out/` 이나 `config/my.yaml` 같은 새 파일로). `--mode live` 는 후보 1개 약 5분 · 12개 약 1시간이 걸리므로 승인 전에 확인한다.
4. **결과 위치**: Claude Code 보고서 = `out/L-n_result.md`(week18/out) · 루프 파일 = `../loop/ws/avg_molecule_2target/`(lit_values.csv · lit_targets.json · library.csv · db/loop_results.csv · state.json · model_compare.json) · 볼트 노트 = `../loop/vault/runs/r*_*.md` · `../loop/vault/rounds/round_*.md` · L-3 = `out/ws/` · 대화는 `claude -c` 로 이어서.
5. **기준 결과와 비교** (`../loop/expected_output/avg_molecule_2target/` · 안내 = `expected_output/README.md`)
   - L-1 · L-2: `lit_values.csv` · `lit_targets.json` · `library.csv` 가 기준 파일과 글자까지 같다.
   - 재생(L-6 · L-8): `loop_results.csv` 12행 = 기준과 `mode` 열(replay ↔ live)만 다르다. `state.json` 의 라운드별 후보 · 순서 · `best_dist`(3.04 → 3.04 → 2.64 → 1.965) · `picks` 가 같다. 라운드 0 의 `acq`(기준 ehvi ↔ 재생 cheb) · `note`(기준에만 있음) · `mode` 는 달라도 된다(기준 라운드 0 = EHVI 비교 실행과 함께 쓴 같은 6개 MD 결과 · 라운드 0 은 획득함수를 쓰지 않음). 실행 노트는 「계산」 행의 replay ↔ live 한 낱말만 다르고, 라운드 노트 4개는 같다.
   - L-5: tetralin-1x1 점수 0.173 · benzene-1x3 0.159 = 기준 `state.json` 라운드 1 `picks`(μ · σ 도 같음).
   - L-4(관측 12): `model_compare.json` = 기준 파일과 같은 값.
   - 실행 모드(L-3 · `--mode live`): 판정 폭 밀도 ±0.015 g/cm³ · CED ±15 MJ/m³ 안이면 같은 결과(`../mdworkflow/README.md`).
6. **제출** (덱 슬라이드 56 · 아래 「제출」 절): `out/L-1_result.md` ~ `out/L-8_result.md`(L-3 은 실행 모드를 고른 경우) · `quiz.md` 답 · 최종 프로젝트 제출 폴더(`../week16/docs/final_project.md`)

## 실행 환경 · Claude Code (기본)
터미널 → `conda activate mdai` → `cd 2026_MOOC_Lecture_Materials_70min/week18` → `claude` (설치 · 조작 = `../docs/claude_code_quickstart.md` · 강좌 규칙 = `../CLAUDE.md` 자동 적용 · 설치 지시문 I-3 Zotero · I-4 Obsidian · I-5 전체 점검 = `../docs/install_prompts.md`). 이 주차의 도구는 저장소 맨 위의 `../loop/`(폐루프 · 설명 = `../loop/README.md`)와 `../mdworkflow/`(MD 워크플로우 · W17)이다. 폐루프 명령은 week18 폴더에서 `cd ../loop && python scripts/<이름>.py …` 로 실행하고, 결과는 `../loop/ws/avg_molecule_2target/`(library · lit_values · lit_targets · db/loop_results.csv · state.json) 과 볼트 `../loop/vault/runs` · `../loop/vault/rounds` 에 남는다. Claude Code 의 보고서는 `out/L-n_result.md` (week18/out) 에 둔다. `../loop/scripts/` · `../mdworkflow/mdwf/` 의 강좌 코드는 고치지 않는다.

필요한 패키지(mdai 에 포함): RDKit · scikit-learn · XGBoost · PyYAML · (실행 모드) AmberTools · Packmol · LAMMPS. Obsidian · Zotero 는 볼트를 눈으로 보거나 내 문헌을 더할 때만 필요하다(강좌 저장소에 사례 서지 `../loop/lit/library.bib` 와 논문 노트 15편이 들어 있어 없어도 루프는 돈다).

## Claude Code 지시문 (덱 「만들어 보기」 장)
`prompts.md`: L-1 문헌 → 표적 · L-2 후보 표(슬라이드 23) · L-4 대리모델 고르기(슬라이드 25) · L-5 다음 후보 · L-6 한 라운드(슬라이드 33) · L-7 볼트 기록 · L-8 기준과 같은지(슬라이드 54) · L-3 후보 하나를 MD 로(실행 모드 · 덱 슬라이드 42 에서 안내) · 선택 EHVI 로 바꿔 보기(슬라이드 39). 결과 = `out/L-n_result.md`. 기준 원문 = `../loop/prompts.md` (loop 폴더에서 실행하는 판) · 이 파일은 week18 폴더에서 실행하도록 경로를 옮긴 판. 사용 환경 = `../docs/prompt_setup.md`.

## 실습 순서
1. **표적 · 후보** (18-2 · 약 1분) L-1 · L-2 → `../loop/ws/avg_molecule_2target/lit_values.csv`(30행) · `lit_targets.json`(밀도 1.018 · n 22 · CED 354.2 · n 7) · `library.csv`(168행 · 원자 15 ~ 96 · 분자량 92 ~ 521).
2. **라운드 0** (18-3) L-6 → 초기 설계 6개(quinoline-2x3 · tetralin-2x12 · phenanthrene-1x1 · benzene-1x9 · benzothiophene-1x1 · tetralin-2x1) · 최선 quinoline-2x3 d 3.04.
3. **다음 후보 예측** (18-3) L-5 → 라운드 1 선택 tetralin-1x1(점수 0.173) · benzene-1x3(0.159) 와 같은지.
4. **정지까지** (18-3) `cd ../loop && python scripts/loop_step.py --all` → 12회 · 최선 dibenzothiophene-2x6 d 1.97 · 정지(MD 12회 · 3라운드).
5. **모델 비교** (18-3 · 관측 12개 뒤) L-4 → `model_compare.json` (gp · rf · xgb).
6. **볼트 기록 · 대조** (18-5) L-7 · L-8 → 실행 노트 12 · 라운드 노트 4 · 기준 사례와 같음.
7. **선택 · 실행 모드** `loop.yaml` 의 `mode: live` 또는 `--mode live` (후보 1개 약 5분 · 4코어) · 후보 하나만 = L-3.

Claude Code 없이 터미널에서 직접(week18 폴더 · mdai):
```bash
cd ../loop && python scripts/lit_extract.py && python scripts/library.py
cd ../loop && python scripts/loop_step.py          # 라운드 0
cd ../loop && python scripts/loop_step.py --all    # 라운드 1 ~ 3 · 정지까지
cd ../loop && python scripts/surrogate.py compare  # 모델 3종 비교(관측 12)
```
처음부터 다시 하려면 `../loop/ws/avg_molecule_2target/` 와 `../loop/vault/runs` · `../loop/vault/rounds` 의 생성 파일을 지운다(Claude Code 에서는 지우기 전에 승인).

## 확인
- 표적: `lit_targets.json` 의 density.value 1.018 · mean 1.0208 · n 22(11편) · ced.value 354.2 · n 7 (용해도 시험 1 · MD 문헌 6) · 뺀 행 1(MD 밀도 0.947 · 「표적 아님」)
- 후보: 168행 = 핵 7 × 사슬 1 · 2 × 길이 1 ~ 12 · 열 11개(cand · core · n_chain · chain_len · smiles · n_atoms · MW · fa · HC · het · rot)
- 재생: 라운드별 후보 이름 · 순서 · 최선 거리(3.04 → 3.04 → 2.64 → 1.97)가 `../loop/expected_output/avg_molecule_2target/state.json` 과 같음 · 두 표적 안 0개
- 실행: 라운드 0 의 6개 = 같은 후보 · 밀도 차 ≤ 0.015 g/cm³ · CED 차 ≤ 15 MJ/m³
- 볼트: 실행 노트 12개 · 라운드 노트 4개 · 노트마다 근거 문헌 링크 15편 · `[[round_k]]` 링크

## 제출
`out/L-1_result.md` ~ `out/L-8_result.md`(L-3 은 실행 모드를 고른 경우) · 퀴즈 `quiz.md` 답 · 최종 프로젝트 제출 폴더(형식 = `../week16/docs/final_project.md` 「제출 폴더」 · 「W18 폐루프 결과 사용」 절 · 7파일 + slides · 평가 100점 = 문제 정의 20 · 계산 · 검증 설계 30 · 탐색 결과 25 · 재현성 15 · 한계 논의 10)

## 내 문제로 바꾸기 (최종 프로젝트 · 덱 슬라이드 51)
- 강좌 스크립트는 고치지 않는다. 바꾸는 곳은 세 곳이다.
  1. 표적: `../loop/vault/papers/` 에 내 논문 노트(형식 = `../loop/vault/templates/논문노트.md` · `loop_role: target` · 「보고 물성」 표)
  2. 후보: `../loop/ws/<새 이름>/library.csv` (같은 열 이름 · 생성 스크립트는 `out/` 에 새로 · `../loop/scripts/library.py` 는 기준 코드)
  3. 설정: `../loop/config/loop.yaml` 을 `../loop/config/my.yaml` 로 복사 → `name` · `targets.*.tol` · `model` · `acquisition` · `batch` · `rounds` · `stop` 수정 → 명령마다 `--config config/my.yaml`
- 재생 모드는 `../loop/expected_output/<name>/` 이 있는 기준 사례 이름에서만 돈다 → 내 문제는 실행 모드(`mode: live`).
- 관측 12개 기준으로는 rf 의 1σ 포함 비율(0.58 · 0.75)이 68 % 에 가장 가깝다(L-4) · 모델을 바꾸면 `model` 이름만 바꾼다.

## 못 끝냈다면
`../loop/expected_output/avg_molecule_2target/` (재생 모드 기준 · 12회 실제 MD) 와 `_ehvi/`(같은 초기 6개 + EHVI) 로 덱 · 퀴즈 · 최종 프로젝트 기준선을 진행할 수 있다(`expected_output/README.md`).

## 숫자의 출처
- 표적 · 문헌: `../loop/expected_output/avg_molecule_2target/lit_targets.json` · `lit_values.csv`(30행) · `../loop/lit/library.bib`(15편) · `../loop/vault/papers/*.md`(15편) · δ → CED = δ² (19.15² = 366.7 · 17.96² = 322.6)
- 폭: `../loop/config/loop.yaml`(밀도 ±0.02 · CED ±20 · 사분위 약 1.01 ~ 1.04 주석) · 판정 폭(밀도 ±0.015 · CED ±15) = `../mdworkflow/README.md`
- 후보 · 기술자: `library.csv` (MW 92 ~ 521 · fa 0.18 ~ 0.93 · H/C 0.77 ~ 1.80 · het 0 ~ 0.10 · rot 0 ~ 0.73) · 계산 12개 = 168개의 약 7 % (12 ÷ 168 = 0.071)
- 라운드 · 예측 · 점수: `state.json` (picks 의 mu · sd · score · best_dist) · 실측: `loop_results.csv` · `md_results.csv` · `runs/*/props.json`
- 모델 비교: `model_compare.json` (n 12)
- EHVI 비교: `../loop/expected_output/avg_molecule_2target_ehvi/` (loop_results.csv · state.json) · 알킬벤젠 3개의 밀도 차를 폭으로 나눈 값 = (1.018 − 0.8796) ÷ 0.02 = 6.92 · (1.018 − 0.8649) ÷ 0.02 = 7.655
- 재생 모드 시간 약 2.5 s(기준 사례 12회 전체) · 실행 모드 후보 1개 약 5분(4코어 · `../mdworkflow/README.md` 표준 프로토콜 130 ps · 1,500 원자) · 12개 × 5분 = 약 1시간
- dibenzothiophene-2x6 두 번 계산: `../week17/expected_output/candidates/results.csv` (0.9817 · 386.4) ↔ 루프 r3_2 (0.9893 · 393.5) → 차 0.0076 · 7.1
- 힘장 CED 과대: `../mdworkflow/README.md` 힘장 검증(톨루엔 +6 % · n-데칸 +21 %) · 덱 슬라이드 48 의 나눗셈(393.5 ÷ 1.06 = 371.2 · 393.5 ÷ 1.21 = 325.2)은 같은 비율을 가정한 계산
- 체비셰프 거리 예: r3_2 = max(|0.9893 − 1.018| ÷ 0.02, |393.5 − 354.2| ÷ 20) = max(1.435, 1.965) = 1.965 (state.json best_dist · 덱 표기 1.97)
- 최종 프로젝트: `../week16/docs/final_project.md`
