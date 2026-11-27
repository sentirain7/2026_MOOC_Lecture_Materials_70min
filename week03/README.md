# week03 · 원자 세계와 운동방정식 (모듈 M1 · MD 기초)

| 항목 | 내용 |
|---|---|
| 덱 | `slides/W03_원자세계와운동방정식.html` (v3 · 55장 · 89.7분 · 5차시 3-1 ~ 3-5) |
| 학습목표 | ① 거시 물성(강성 · 점도 · Tg · 부착 · 강도)을 원자 간 상호작용으로 설명한다 ② MD 의 정의 m d²r/dt² = F 와 4단계 순환(퍼텐셜 → 힘 → 적분 → 기록)을 말한다 ③ 퍼텐셜 에너지 5항(결합 3 + 비결합 2)의 역할을 구분한다 ④ velocity-Verlet 한 스텝을 코드로 쓴다 ⑤ Δt 를 가장 빠른 진동 주기의 1/10 규칙으로 고르고 발산을 에너지 오차로 판정한다 |
| 선수 지식 | 응력–변형률 곡선 · 미분 = 기울기 · Python 5요소 (W02) |
| 소요 시간 | 강의 89.7분(덱 · 차시 3-1 ~ 3-5 = 20.6 · 18.2 · 16.9 · 17.8 · 16.2분) + 실습 20분 |
| 새 용어 (6 + 6) | 덱 11장: 원자 · 분자 · 화학 결합 · 퍼텐셜 에너지 · 궤적 · 시간 간격 → `../GLOSSARY.md` · 덱 54장: 열에너지 · 퍼텐셜 에너지 곡면 · 위상 공간 · 시간 가역성 · 심플렉틱 적분 · 초기값 민감도 |

## Claude Code 지시문 (덱 「만들어 보기」 장)
`prompts.md` · P3-1 거시 물성 → 미시 원인 표(덱 12장) · P3-2 SMILES → 결합 · 각 · 이면각 · 쌍 수(덱 33장) · P3-3 lj_verlet.py 실행 → 질량을 수소로(덱 44장). 사용 환경 = 이 폴더에서 연 Claude Code (`../docs/claude_code_quickstart.md` · `../docs/prompt_setup.md`). 결과 → `out/P3-n_result.md` (Claude Code 가 저장).

## 실습 순서
실습 기본 정보는 아래 0 ~ 6 순서로 진행한다.

0. **준비물**
   - 환경: Claude Code(로그인 완료) · conda 강좌 환경 `mdai`(W01 설치 지시 I-1 · I-2 · `../docs/install_prompts.md`) · 노트북 실행기 `../run_nb.py`(W02 실습에서 사용)
   - 이전 주차 산출물: W02 논문 노트 · 수치 추출 표(W02 54장)의 물성 값 → P3-1 의 [물성 3개] 칸 · W01 27장 「원자(MD) 단」의 입출력 → 3-2 차시. 없으면 P3-1 의 기본 예시([SBS 개질 아스팔트 바인더])로 진행한다.
1. **폴더 열기** · 터미널 → `conda activate mdai` → `cd 2026_MOOC_Lecture_Materials_70min/week03` → `claude`. 저장소 맨 위 `CLAUDE.md`(강좌 규칙)를 Claude Code 가 자동으로 읽는다.
2. **지시 붙여 넣기** · 덱 장 · `prompts.md` 번호 순서

   | 차례 | 관련 덱 장 | 지시 | Claude Code 가 하는 일 | 결과 (`out/`) |
   |---|---|---|---|---|
   | ① | 12장 | P3-1 (`prompts.md` P3-1) | 거시 물성 3 → 미시 원인 · MD 대응량 표 | `P3-1_result.md` |
   | ② | 16 · 35 · 40장 | 「`@notebooks/01_lj_pair_verlet.ipynb` 를 실행하고 결과를 요약해」 | `python ../run_nb.py notebooks/01_lj_pair_verlet.ipynb` · 탄소 원자쌍 한 스텝(U −0.102 · F −0.0606 · a −2.11e−6 · r 4.00 → 4.01 Å) → velocity-Verlet 함수 → C–C 결합 Δt 스윕 (10분) | `dt_sweep.png` (수치는 노트북 출력) |
   | ③ | 2 · 19 · 49장 | 「`@notebooks/02_lj_fluid_nve.ipynb` 를 실행하고 결과를 요약해」 | `python ../run_nb.py notebooks/02_lj_fluid_nve.ipynb` · numpy LJ 유체 64입자 · 주기 상자 · NVE 1,000스텝 (10분 · 계산 1~3분) | `lj_energy.csv` · `lj_energy.png` · `lj_fluid_final.npz` |
   | ④ | 33장 | P3-2 (`prompts.md` P3-2) | 톨루엔(Cc1ccccc1)부터 원자 · 결합 · 각 · 이면각 · 쌍 수 · RDKit 대조 코드 | `P3-2_result.md` · RDKit 코드 1개 |
   | ⑤ | 44장 | P3-3 (`prompts.md` P3-3) | `python3 scripts/lj_verlet.py` → 5개 파일 · `bond_sweep(mu=0.930)` 재실행 | `P3-3_result.md` · `lj_pair_step.json` · `dt_sweep.json` · `lj_fluid_summary.json` · `lj_energy.csv` · `lj_fluid_final.npz` |

   - 주의: 노트북 02 의 마지막 셀(「선택: Δt 4 fs 비교」)도 `out/lj_energy.csv` 에 저장해, 노트북을 끝까지 실행하면 이 파일이 Δt 4 fs · 251행으로 바뀐다. 그림 `lj_energy.png` 와 노트북 출력의 에너지 표류는 Δt 1 fs 결과다. 제출 · 비교 전에 ⑤ 의 `python3 scripts/lj_verlet.py` 로 Δt 1 fs · 1,001행을 다시 만든다(⑤ 를 마쳤으면 이미 다시 만들어져 있음).
3. **승인** · 명령 실행 · 파일 생성 전에 승인 창이 뜬다. `python ../run_nb.py …` · `python3 scripts/lj_verlet.py` · RDKit 코드 실행인지 읽고 승인한다. `scripts/` 를 고치는 제안은 승인하지 않는다(P3-3 규칙).
4. **결과 위치** · 모든 결과는 `week03/out/` (git 제외). 지시 결과 보고 = `out/P3-1_result.md` · `P3-2_result.md` · `P3-3_result.md`.
5. **기준 결과와 비교** · Claude Code 에 「`out/` 의 json · csv 를 `expected_output/` 과 비교해」 라고 지시하거나 아래 체크리스트로 확인한다.
   - `lj_pair_step.json` · `dt_sweep.json` · `lj_fluid_summary.json` · `lj_energy.csv` 4개 = 같은 계산이라 값이 같아야 한다(시드 1 고정).
   - `out/lj_energy.csv` 의 전체 에너지 표류(energy drift) < 0.1 % (Δt 1 fs) · 1,001행
6. **제출** · `out/lj_energy.csv`(Δt 1 fs · 1,001행) · 에너지 그림 1장(`out/lj_energy.png`). P3-1 ~ P3-3 결과(`out/P3-n_result.md`)는 함께 보관한다.

**선택** `live/verlet_dt.ipynb` · 덱 40장 조작형과 같은 계산 (Δt · 초기 신장 · 총 시간) · 실행 = 「`@live/verlet_dt.ipynb` 를 실행하고 결과를 요약해」 → `python ../run_nb.py live/verlet_dt.ipynb`.

스크립트로 한 번에: `python3 scripts/lj_verlet.py` (week03 폴더 · mdai) → `out/` 에 5개 파일 (노트북 01 · 02 와 같은 계산 · P3-3 이 이 명령을 실행). 그림을 직접 보려면 `jupyter lab` 으로 연다.

(선택) Colab 에서 열 때: 노트북 첫 셀의 `google.colab` 분기가 저장소를 받아 week03 으로 이동한다. 이 강좌의 기본 경로는 위의 Claude Code.

## 숫자의 출처
- LJ 탄소: ε 0.109 kcal/mol · σ 3.40 Å · m 12.011 g/mol · 원본 02주차 덱 #8
- C–C 결합: K 478.4 kcal/mol·Å² · r₀ 1.387 Å · 원본 02주차 덱 #16 노트 값 (연구 플랫폼 GAFF2 결과 `Toluene.json` 의 ca–ca 는 354.25 · 1.3986 · 원본 노트 값은 GAFF 1세대)
- 단위 환산 1 (kcal/mol/Å)/(g/mol) = 4.184 × 10⁻⁴ Å/fs² · k_B 0.0019872 kcal/mol/K

## 기대 결과 (`expected_output/`)
| 파일 | 내용 |
|---|---|
| `lj_pair_step.json` | 한 스텝: U −0.1024 · F −0.0606 · a −2.111e−6 → v½ 0.00999894 · r 4.00999894 · 새 위치의 a −2.169e−6 · v 0.00999786 |
| `dt_sweep.json` | 주기 24.3 fs · 안정 한계 7.75 fs · 최대 에너지 오차 0.5 fs 0.4 % · 1 fs 1.7 % · 2 fs 6.7 % · 4 fs 27 % · 8 fs 발산 |
| `lj_fluid_summary.json` | N 64 · L 17.47 Å · 에너지 표류 −1e−5 · T 평균 211.1 K(초기 130 스텝 뺀 시간 평균) |
| `lj_energy.csv` | 1,001행 시계열 (Δt 1 fs · 머리줄 제외) |

## 체크리스트
- [ ] 노트북 01 「1. 퍼텐셜 · 힘 · 가속도」 출력이 `U −0.1024 · F −0.0606 · a −2.111e−06` 과 같다
- [ ] Δt 8 fs 행이 `발산` 이다
- [ ] `out/lj_energy.csv` 에너지 표류 < 0.1 % · 1,001행(251행이면 노트북 02 마지막 셀의 Δt 4 fs 결과 → `python3 scripts/lj_verlet.py` 다시 실행)
- [ ] P3-2 톨루엔 = 원자 15 · 결합 15 · 각 24 · 이면각 30 · 쌍 105 (손 계산 = RDKit)
- [ ] P3-3 재실행 `bond_sweep(mu=0.930)` = 주기 9.6 fs · 안정 한계 3.05 fs · K 와 `scripts/` 는 그대로
- [ ] 퀴즈 5문항 (`quiz.md`)

## 못 끝냈다면
`expected_output/` 과 대조하고 W04 로 간다. W04 노트북은 이 폴더의 파일을 읽지 않고 같은 LJ 유체를 다시 만든다(P4-1 의 `--smiles` 는 P3-2 의 SMILES · 없으면 톨루엔). `out/lj_energy.csv` 는 W05 P5-1 의 입력이고, 없으면 W05 가 `week05/data/T_series_week03.csv`(= `expected_output/lj_energy.csv` 사본)를 쓴다.

## 폴더
```
week03/
  README.md
  prompts.md                          Claude Code 지시문 P3-1 ~ P3-3 원문 (덱 12 · 33 · 44장)
  slides/W03_원자세계와운동방정식.html
  notebooks/01_lj_pair_verlet.ipynb   02_lj_fluid_nve.ipynb
  live/verlet_dt.ipynb                덱 40장 조작형과 같은 계산
  docs/motion_notes.md                덱에서 옮긴 식 · 기호표 · Verlet 7단계 표 (규칙 16)
  docs/덱에서_옮긴_내용.md            70분판에서 뺀 장(54분판 14장) 원문 보존
  docs/w03_70min_numbers.py · .json   70분판 새 장 숫자 재현 스크립트 · 결과
  scripts/lj_verlet.py                노트북 01 · 02 와 같은 계산 (한 파일)
  data/README.md                      이번 주 입력 데이터 없음 (모든 수치는 스크립트 상수)
  expected_output/                    lj_pair_step.json · dt_sweep.json · lj_fluid_summary.json · lj_energy.csv
  out/                                실행 결과 (git 제외)
  quiz.md
```
