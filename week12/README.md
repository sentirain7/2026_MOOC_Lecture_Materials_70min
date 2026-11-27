# week12 · 시멘트: 클링커 · 수화 · ReaxFF · C-S-H (모듈 M3 · 소재 2)

| 항목 | 내용 |
|---|---|
| 덱 | `slides/W12_시멘트.html` (v3 · 70분판 58장 · 5차시 · 12-1 시멘트 제조와 클링커 4상 / 12-2 수화 · 혼화재 · 내구성 / 12-3 ReaxFF 원리 · 실행 / 12-4 반응 MD 사례와 C-S-H 구조 / 12-5 ML 퍼텐셜 · 방법 선택) · 54분판 4차시 구성(12-1 시멘트 콘크리트와 클링커 모델 · 12-2 ReaxFF 수화 · 12-3 C-S-H 구조 · 물성 · 12-4 ML 힘장 대체)은 `보관/54분판_20261126/` |
| 학습목표 | ① 클링커 4상(C₃S · C₂S · C₃A · C₄AF)의 역할과 완전 수화 시 생성물 질량을 계산기로 구한다 ② ReaxFF 가 고전 힘장과 다른 두 가지(결합 차수 연속 · QEq 전하)를 식과 실행 결과로 말한다 ③ ReaxFF 의 비용 · 시간 규모 한계와 온도 가속(사례연구 1)을 설명한다 ④ C-S-H 층상 모델에서 Ca/Si · 층간 물이 설계 변수임을 안다 ⑤ ML 퍼텐셜이 ReaxFF 를 대체하는 흐름과 조건(적용 영역)을 안다 |
| 선수 지식 | W04 힘장 혼용 조건 · W06 LAMMPS in/data · W08 라우팅(ClayFF) · W01 두 재료 |
| 소요 시간 | 덱 86.5분(차시 17.2 · 16.4 · 18.5 · 18.6 · 15.8분 · 2026-11-27 강의 원고 용어 설명 · 이론 단락 보강으로 70 → 86.5분 · 만들어 보기 3장 포함 · 11 · 33 · 43장) + 실습 25분(실행 시간: P12-2 · 노트북 01 ReaxFF 약 40 ~ 50 s · 노트북 02 약 2 s · 2026-11-26 격리 mdai 1코어 측정 48 s) · 54분판 기준은 강의 50분 + 실습 25분 |
| 새 용어 (6 + 6) | 클링커 · 수화 · 결합 차수 · 전하 평형(QEq) · C-S-H · 토버모라이트(덱 57장) → `../GLOSSARY.md` · 공정 · 내구성 용어 탈탄산 · 보그 계산 · 물–시멘트비 · 혼화재 · 포졸란 반응 · 탄산화(덱 23장) |

## 실습 기본 순서 (처음부터 제출까지)
0. **준비물**
   - 환경 `mdai`(LAMMPS REAXFF 패키지 · 실행 파일 `lmp` · Packmol 포함 · `../environment.yml`) · Claude Code · 설치 · 조작 = `../docs/claude_code_quickstart.md`
   - 이전 주차 산출물: 파일로 받는 것은 없다. W11 53장 반응 모사(ReaxFF) · W08 힘장 혼용 조건을 개념으로 잇는다(덱 24장 강좌 안의 위치).
   - 내 시멘트 조성 4상 wt%(C₃S · C₂S · C₃A · C₄AF) · 없으면 조성 A 55 · 18 · 10 · 8(P12-1 기본값 · 덱 10장 계산기 조성 A)
1. **폴더 열기**: 터미널 → `conda activate mdai` → `cd 2026_MOOC_Lecture_Materials_70min/week12` → `claude`. 강좌 규칙 `../CLAUDE.md` 가 자동 적용된다.
2. **지시 붙여 넣기**: 덱 「만들어 보기」 장의 지시 상자(= `prompts.md` 같은 번호)를 붙여 넣고 [ ] 안만 바꾼다. 사용법 = `../docs/prompt_setup.md`(W01 54장).
   | 순서 | 덱 장 | 지시 | Claude Code 가 실행하는 것 | 결과 (`out/`) |
   |---|---|---|---|---|
   | ① | 11장 (12-1) | P12-1 내 조성 → 생성물 표 | `python3 scripts/clinker_phases.py --c3s 55 --c2s 18 --c3a 10 --c4af 8 --json out/hydration_products.json` + ③ C₃A 를 올린 조성 1회(새 파일 이름) | `hydration_products.json` · `P12-1_result.md` |
   | ② | 33장 (12-3) | P12-2 ReaxFF 실행 → 결합 차수 · 전하 | `python3 scripts/reaxff_input.py --packmol packmol --lmp lmp --steps 2000`(1코어 약 40 ~ 50 s) · 노트북 01 과 같은 계산이라 둘 중 하나만 실행해도 된다 | `reaxff_summary.json` · `log.reaxff` · `bonds.reaxff` · `dump.q` · `P12-2_result.md` |
   | ③ | 43장 (12-4) | P12-3 Ca/Si 1.0 ↔ 1.7 층 구성 비교 | `python3 scripts/csh_layer_model.py --ca-si 1.0 --json out/csh_1.0.json` · `--ca-si 1.7 --json out/csh_1.7.json` | `csh_1.0.json` · `csh_1.7.json` · `P12-3_result.md` |
   | ④ | 10 · 39 · 44장 근거 | 노트북 02 「@notebooks/02_hydration_and_csh.ipynb 를 실행하고 결과를 요약해」 | `python ../run_nb.py notebooks/02_hydration_and_csh.ipynb` | `hydration_products.json`(노트북의 `MY` 조성) · `csh_model.json` |
   - 노트북 02 는 `out/hydration_products.json` 을 `MY` 셀의 조성(기본 55 · 18 · 10 · 8)으로 다시 쓴다. ① 에서 내 조성을 넣었다면 `MY` 를 같은 값으로 바꾼 뒤 실행한다.
   - (선택) 노트북 01 「@notebooks/01_reaxff_portlandite.ipynb 를 실행하고 결과를 요약해」 → `python ../run_nb.py notebooks/01_reaxff_portlandite.ipynb` → ② 와 같은 `reaxff_summary.json` + `reaxff_thermo.png`(온도 · 퍼텐셜 에너지 그림)
3. **승인**: 명령 실행 · 파일 저장 승인 창에서 명령 줄(`--c3s` ~ `--c4af` 값 · `--steps 2000` · `--ca-si` · `--json` 경로)을 읽고 승인한다. `data/` · `scripts/` 를 고치자는 요청은 거절한다(바꾼 조성의 결과는 `out/` 아래 새 파일 이름으로).
4. **결과 위치**: 모두 `out/` 에 남는다 · 대화는 `claude -c` 로 이어서. 노트북은 출력이 노트북 파일에 저장된다(주차 폴더 기준 경로).
5. **기준 결과와 비교** (`expected_output/`)
   - `out/hydration_products.json`(55 · 18 · 10 · 8) = `expected_output/hydration_products.json`(= `hydration_products_A.json`) · C-S-H 59.1 · CH 순생성 28.2 · 에트린자이트 46.5 · C₃AH₆ + C₃FH₆ 13.4 · 석고 19.1 · 결합수 37.1 g · 결합수/클링커 0.371. 소수 14째 자리 이하의 부동소수 차이는 같은 결과로 본다.
   - P12-1 ③ C₃A 10 → 15(기준 파일 없음 · 2026-11-26 격리 mdai 실행값): 에트린자이트 46.5 → 69.7 g(+23.2 · 가장 큰 변화) · 석고 19.1 → 28.7 g(+9.6) · 결합수 37.1 → 45.8 g(+8.7) · 결합수/클링커 0.458 · C-S-H · CH · C₃AH₆ + C₃FH₆ 은 그대로.
   - `out/reaxff_summary.json` = `expected_output/reaxff_summary.json`: 373원자 · 물 71 · 9프레임 모두 Ca–O_w 결합 0 · 0 스텝만 H 3개 O 4건(초기 접촉) · 250 스텝부터 H 2개 71 · 전하 Ca 1.30 → 1.27 · O_w −0.66 → −0.71 · T 171 → 321 K · PE −33,488 → −35,052 kcal/mol. 같은 mdai(LAMMPS 22 Jul 2025 · 1코어)에서는 `frames` · `charges` · `thermo` 가 기준과 숫자까지 같다(2026-11-26 재실행 확인). `loop_time_s` 만 컴퓨터마다 다르다(기준 38 s · 재측정 48 s). LAMMPS 판 · 코어 수가 다르면 궤적 숫자가 조금 달라질 수 있으니 이때는 결합 0 · H 2개 71 · 전하 소수 둘째 자리로 판정한다.
   - `out/csh_1.0.json` · `csh_1.7.json` = `expected_output/csh_model_1.0.json` · `csh_model_1.7.json` 같은 내용: 가교 사면체 제거 0 · 7(남은 가교 8 · 1 / 8) · 평균 사슬 길이 12 · 2.1 · 층간 Ca 9 · 14 · 층간 물 24 · 17 · Ca/Si 1.0 · 1.706.
   - 노트북 02 의 `out/csh_model.json` = `expected_output/csh_model.json`.
6. **제출** (덱 58장): `out/hydration_products.json` · `out/reaxff_summary.json` · `out/csh_model.json`(노트북 02 · 덱 58장 표기) · `out/csh_1.0.json` · `csh_1.7.json`(P12-3 이 만드는 두 파일 · 비교 표의 근거) · `out/P12-1_result.md` ~ `P12-3_result.md`

## 실행 환경 · Claude Code (기본)
1. 터미널 → `conda activate mdai` → `cd 2026_MOOC_Lecture_Materials_70min/week12` → `claude`. LAMMPS(REAXFF 패키지 · 실행 파일 `lmp`) · Packmol 은 mdai(`../environment.yml`)에 포함 · 설치 · 조작은 `../docs/claude_code_quickstart.md`.
2. 지시 예: 「@notebooks/01_reaxff_portlandite.ipynb 를 실행하고 결과를 요약해」 → Claude Code 가 `python ../run_nb.py notebooks/01_reaxff_portlandite.ipynb` 를 승인 후 실행 → `out/reaxff_summary.json` 을 `expected_output/` 과 비교.
3. 결과는 `out/` 에 그대로 남는다 · 그림을 직접 보려면 `jupyter lab` · 대화는 `claude -c` 로 이어서.
- (선택) Colab: 노트북 01 첫 셀의 설치 주석(condacolab · LAMMPS · Packmol)을 푼다.

## Claude Code 지시 (덱 「만들어 보기」 장)
`prompts.md`: P12-1 내 조성의 수화 생성물 표(덱 11장) · P12-2 ReaxFF 실행 결과 읽기(덱 33장) · P12-3 C-S-H 층 모델 Ca/Si 바꾸기(덱 43장). 지시를 붙여 넣고 [ ] 안만 바꾼다 · 스크립트 실행과 결과 파일 읽기는 Claude Code 가 한다. 결과 = `out/P12-n_result.md`. 사용법 = `../docs/prompt_setup.md`.

## 실습 순서
1. **01** `notebooks/01_reaxff_portlandite.ipynb`: 포틀란다이트 Ca(OH)₂ 슬래브(160원자) + 물 71분자 → ReaxFF 2,000스텝(Δt 0.25 fs · 0.5 ps) → `out/reaxff_summary.json` (결합 차수 · 전하 · thermo) · 1코어 약 40초(2026-11-26 격리 mdai 재측정 48 s)
2. **02** `notebooks/02_hydration_and_csh.ipynb`: 수화 화학량론 계산기(조성 A · B · 내 조성) · C-S-H 층 모델(Ca/Si 0.83 · 1.0 · 1.5 · 1.7)
3. **확인** `reaxff_summary.json` 의 `frames` 마지막 행(Ca–O_w 결합 수 · 물 O 의 H 개수 분포) · `charges` 처음 · 끝 · `hydration_products.json` 의 결합수/클링커 0.371(조성 A)
4. **제출** `reaxff_summary.json` · `hydration_products.json` · `csh_1.0.json` · `csh_1.7.json`(P12-3) · `csh_model.json`(노트북 02) · P12-1~3 결과
5. **바꿔 보기** `--steps 8000`(2 ps · 약 3분) · `--nwater 40` · `clinker_phases.py --c3a 15` · `csh_layer_model.py --water 1`

## 못 끝냈다면
W13 실습은 이번 주 결과 파일을 입력으로 쓰지 않는다(W13 README 준비물 · 데이터는 `week13/data/` 에 있음). LAMMPS 가 없거나 못 끝낸 지시는 `expected_output/` 의 같은 이름 파일과 대조해 읽고 W13 으로 간다(덱 58장).

## 스크립트
| 파일 | 역할 |
|---|---|
| `scripts/clinker_phases.py` | 4상 wt% → 완전 수화 생성물 · 석고 · 결합수(g) · Mindess · Taylor 표준 반응식 4개 |
| `scripts/reaxff_input.py` | 포틀란다이트 직교 초격자 슬래브(4 × 2 × 2 · P-3m1 a 3.5853 · c 4.895) + Packmol 물 층 → data · in(ReaxFF · QEq) · 실행 · `bonds.reaxff` · `dump.q` 파싱 |
| `scripts/csh_layer_model.py` | 토버모라이트형 층 구성 단위 수 모델 · Ca/Si 목표 → 가교 사면체 제거 수 · 층간 Ca · 평균 사슬 길이 · 층간 물 |
| `data/ffield.reax.cement` | 연구실 보관 ReaxFF(머리글 Si/O/H Fogarty 2010 + Ca · Fe · Cl · Na 확장 · **확장분 출처 미표기 → 확인 필요** · `docs/reaxff_lineage.md` §2) |
| `data/control.reax` | ReaxFF 제어 파일(연구실 페라이트 계 템플릿) |

## 숫자의 출처
- 클링커 4상 wt% 55 · 20 · 10 · 8(W01 21장 · 보통포틀랜드 대표값) · 수화 반응식 4개 · 몰질량 · 예시 조성 A(55 · 18 · 10 · 8) · B(30 · 45 · 4 · 12): 원본 08주차 덱 12장(Mindess · Young · Darwin 2판 · Taylor 2판)
- 결합 차수 파라미터(O–H · Ca–O · Si–O) · 판정 거리 2.8 · 2.2 Å: 원본 08주차 15장 노트 = `data/ffield.reax.cement` 결합 · off-diagonal 항
- ReaxFF 9식: 참조 덱 Part I 14~22장 → `docs/reaxff_equations.md`
- 사례연구 1(Shimelis · Yang · Haider · Yun · Bae, CBM 537 (2026) 147150): 가속 300 → 600 → 1000 K 10 ps · 1300 K 300 ps · ~10⁶배 · Ea 45 kJ/mol(역산) · 결합 생성 C₃S 4.20 · C₃A 2.40 bonds/ps · 알라이트/벨라이트 1.75 · 용출 Ca 1.40 ± 0.08 · 0.60 ± 0.05 · Al 1.30 ± 0.11 ions/ps: 원본 08주차 18~23장
- 사례연구 2(Bae · Kil · Yun · Yang, CBM 489 (2025) 142297) γ_por 1.12e−3 · γ_tob 6.8e−5 · E 입력값: 원본 26~36장 → `docs/case_csh_precipitation.md`
- MLIP 수치(힘 RMSE 2662 → 218 meV/Å · 2000배 · 302 구조 · 115,000 원자) · 비용 10~10³배 · 문헌 분포 93 · 13 · 5편: 원본 38~42장 → `docs/reaxff_lineage.md`
- 덱에 싣지 않은 원본 7장(강도 · 내구성) · 19장(계면 모델 준비 절차 ③④): `docs/original_preserved.md`
- 실행 결과(이 저장소에서 측정 · mdai LAMMPS 22 Jul 2025 · 1코어): `expected_output/reaxff_summary.json`
