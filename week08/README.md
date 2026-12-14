# week08 · 다층 구조와 다중 힘장 스택 (모듈 M2 · LAMMPS)

| 항목 | 내용 |
|---|---|
| 덱 | `slides/W08_다층구조와다중힘장스택.html` (슬라이드 62개 · 5차시: 8-1 계면 셀 3층 · 8-2 광물 슬래브 · 표면 · 8-3 물 · 바인더 · 경계 원자 · 8-4 토폴로지와 라우팅 · 8-5 혼용 · 재적합 · 스택) · 이전 덱에서 옮긴 내용 = `docs/덱에서_옮긴_내용.md` |
| 학습목표 | ① 광물 / 물 / 바인더 3층 셀의 구성(고정 슬래브 · 진공 ≥ 30 Å · p p f · slab 보정)을 말하고 조립 명령 5줄을 읽는다 ② FF-neutral 토폴로지(원소 · 좌표 · 결합 · 분자 ID)와 힘장 라우팅(organic → GAFF2 · mineral → ClayFF · water → SPC/E · unknown → blocked)을 구분한다 ③ 혼용 조건 4(함수 형태 · 조합 규칙 · 전하 척도 · 1-4 축소)로 힘장 짝을 가능 · 조건부 · 불가로 판정한다 ④ 스택 이름(clayff_gaff2_v1)과 검증 수준(validated · research_only · blocked)을 결과에 기록한다 ⑤ 석영 슬래브의 직교 초격자 · 표면 종단 · 슬래브 점검표 5와, 물 모델 짝(ClayFF = SPC 계열) · 고정 원자가 있을 때의 온도 계산(이동 원자만)을 설명한다(차시 8-2 · 8-3) |
| 선수 지식 | W04 이종쌍 · 조합 규칙 · PPPM · W06 data 파일 · Packmol · W07 템플릿 |
| 소요 시간 | 실습 25분 (계산 자체는 노트북 2개 약 12초 · 2026-11-26 격리 mdai 실측) |
| 새 용어 (11) | 밀러 지수 · 초격자 · 표면 종단 · 실라놀 · 강체 물 모델 · 구속(덱 슬라이드 37) · FF-neutral 토폴로지 · 힘장 라우팅 · 힘장 스택 · slab 보정 · 구조 해시(덱 슬라이드 49) → `../GLOSSARY.md` · 이전 덱의 「분리일」은 W10 소유라 덱에서 옮김(`docs/덱에서_옮긴_내용.md` 2) |

## 만들어 보기 · Claude Code 지시 (덱 슬라이드 38 · 50 · 61 · `prompts.md`)
- **P8-1** (덱 슬라이드 38 · 차시 8-3) 내 재료의 3층 셀 설계표 · 조건 3 판정 → `out/P8-1_result.md`
- **P8-2** (덱 슬라이드 50 · 차시 8-4) 토폴로지 → 힘장 3종 타입 표 → `out/P8-2_result.md`
- **P8-3** (덱 슬라이드 61 · 차시 8-5) in 파일 혼용 위험 점검 → `out/P8-3_result.md`
- 차시 8-1 · 8-2 에는 만들어 보기가 없다(개념 · 확인 차시). 결과 파일은 Claude Code 가 저장한다. 사용 환경 = `../docs/claude_code_quickstart.md` · `../docs/prompt_setup.md`.

## 실습 순서 (Claude Code · `../docs/claude_code_quickstart.md` · W01 슬라이드 54)
0. **준비물**: conda 환경 `mdai`(Python 3.12 · LAMMPS 22 Jul 2025 `lmp` · Packmol `packmol` · numpy 포함 · `../environment.yml`). 이전 주차에 내가 만든 산출물은 필요 없다. 다만 스크립트가 같은 저장소의 `../week04/data/`(ClayFF · GAFF2 표) · `../week06/scripts/build_toluene_box.py` · `../week06/data/Toluene.mol` · `../week06/data/Toluene_gaff2.json` 을 읽으므로, 저장소 전체를 받은 상태여야 한다(주차 폴더만 따로 복사하면 `ModuleNotFoundError: build_toluene_box`).
1. **폴더 열기**: 터미널 → `conda activate mdai` → `cd week08` → `claude`.
2. **지시 붙여 넣기**: `prompts.md` 의 지시를 차례로 붙여 넣는다 — P8-1(덱 슬라이드 38) → P8-2(덱 슬라이드 50) → P8-3(덱 슬라이드 61). [ ] 안만 바꾼다. **P8-2 를 붙여 넣기 전에 한 번** Claude Code 입력창에 `!cp expected_output/bad_summary.json out/` 을 친다(교육용 나쁜 예의 요약 · 진공 12 Å · 바인더 QEq · 스크립트가 만들지 않는 파일 · 없으면 나쁜 예의 R3 · R5 근거가 오늘 셀 값으로 바뀌어 ✗ 가 4개로 나옴). 노트북만 따로 돌릴 때는 「`@notebooks/01_stack_cell.ipynb` 를 실행하고 결과를 요약해」(= `python ../run_nb.py notebooks/<이름>.ipynb` · 강좌 실행기 · 직접 보려면 JupyterLab).
3. **승인**: 승인 창의 명령을 읽고 승인한다 — P8-1 = `python ../run_nb.py notebooks/01_stack_cell.ipynb`(안에서 `scripts/stack_cell.py --water 10.0 --ntol 20 --vac 30.0 --packmol … --lmp … --steps 500` · Packmol 배치 → 최소화 43회 → 500 스텝) · P8-2 = `python ../run_nb.py notebooks/02_route_and_check.ipynb`(make_topology → route_ff → check_mix 2회 · `data/topology_*.json` 3개를 같은 내용으로 다시 씀) · P8-3 = `python3 scripts/check_mix.py` 2회. 결과 파일 `out/P8-n_result.md` 저장도 승인한다. `scripts/` · `notebooks/` 를 고치겠다는 창은 거절한다. 실행 시간: 노트북 01 약 9초(LAMMPS 500 스텝 4초) · 노트북 02 약 3초 · check_mix 2회 1초 미만 · 2026-11-26 격리 mdai 실측.
4. **결과 위치** (`out/`):
   - P8-1 = `stack.data` · `in.stack` · `stack_summary.json` · `log.stack` · `stack_final.data` · `stack_last.dump` · `stack_sideview.json` · `pack_stack/`(Packmol 입력 · 로그)
   - P8-2 = `routed_toluene.json` · `routed_quartz.json` · `routed_water.json` · `check_mix_stack.json` · `check_mix_bad_mix.json`
   - P8-3 = `check_mix_stack.json` · `check_mix_bad_mix.json`(다시 씀)
   - `P8-1_result.md` · `P8-2_result.md` · `P8-3_result.md`
5. **기준 결과와 비교** (`expected_output/` 같은 이름):
   - `stack_summary.json` · `routed_*.json` · `check_mix_*.json` = 값이 같아야 한다(Packmol 시드 20240908 고정 · 결정론적). `charge_sum` 의 `0.0` ↔ `-0.0` 은 같은 값.
   - `in.stack` = 글자까지 같음.
   - `log.stack` = thermo 표(최소화 PE −130,670 → −135,320 · 500 스텝 T 298 → 307 K · PE −135,374 → −135,408)가 같은 LAMMPS 판(22 Jul 2025 · 1코어)에서 글자까지 같다. `Loop time` · `Total wall time` 줄은 컴퓨터마다 달라 비교하지 않는다. LAMMPS 판 · 코어 수가 다르면 끝자리가 달라질 수 있으므로 그때는 아래 체크리스트(층 z 범위 분리 · 판정 ✓/✗ 수)로 판정한다.
   - `stack_sideview.json` 의 `layers` = 석영 0 ~ 10.17 · 물 10.67 ~ 25.1 · 톨루엔 25.12 ~ 49.69 Å(`zmean` 끝자리 0.01 차이는 반올림 경계).
   - `check_mix_stack.json` 5 ✓ · `check_mix_bad_mix.json` 5 ✗(✗ 가 4개면 2. 의 `bad_summary.json` 복사를 빠뜨린 것).
6. **제출**: `out/stack.data` · `out/in.stack` · `out/stack_summary.json` · `out/routed_toluene.json` · `out/check_mix_stack.json` · `out/P8-1_result.md` ~ `P8-3_result.md`(덱 슬라이드 62 산출물).
7. **바꿔 보기**: `python3 scripts/stack_cell.py --slab off --tag stack_noslab --packmol packmol --lmp lmp`(p p p · slab 보정 없음 · 약 6초) → `out/log.stack_noslab` 의 step 0 E_long · PotEng 를 `log.stack` 과 비교(덱 슬라이드 57 · 기준 = `expected_output/log.stack_noslab` · PE −135,251 vs −130,670 · E_long −37,685 vs −32,049). `--lmp lmp` 를 빼면 LAMMPS 를 돌리지 않아 로그가 생기지 않는다. 건조 계면 = `--water 0 --tag stack_dry --packmol packmol --lmp lmp`(840원자 · 약 3초 · 기준 결과 없음 · `--tag` 를 바꾸지 않으면 `out/stack.*` 제출 파일을 덮어씀).

스크립트를 직접 실행할 때: `python3 scripts/stack_cell.py --packmol packmol --lmp lmp` (week08 폴더에서 · numpy · packmol · lmp 는 `mdai` 에 포함 · Claude Code 안에서는 앞에 `!`). (선택) Colab 은 노트북 01 첫 셀의 clone 분기 사용 — 2026-11-26 점검: 분기가 찾는 폴더 이름(`construction…`)이 지금 공개 저장소 이름과 달라 그대로는 week08 로 이동하지 않음(실행 미확인 · 리더 확인 필요).

## 스크립트
| 파일 | 역할 |
|---|---|
| `scripts/stack_cell.py` | 석영 보정 단위격자 → 직교 초격자(p·a × q·√3·a) 슬래브 · Packmol 로 물 · 톨루엔 층 · 진공 → data + in (COMID clayff_gaff2_v1 설정) · `--lmp` 로 실행 · 측면 뷰 JSON |
| `scripts/make_topology.py` | FF-neutral 토폴로지 JSON 3개(톨루엔 · 석영 셀 · 물) · 구조 해시 |
| `scripts/route_ff.py` | 토폴로지 → GAFF2(규칙 타이핑 + 아티팩트 전하) · ClayFF · SPC/E · COMPASS(blocked) · ReaxFF(원소만) |
| `scripts/check_mix.py` | in 파일 혼용 위험 5규칙 ✓/✗ (R1 함수 형태 · R2 조합 규칙 · R3 전하 척도 · R4 special_bonds · R5 층상 셀) |
| `data/in_bad_mix.example` | 다섯 규칙을 전부 깨는 교육용 in 파일 |

## 숫자의 출처
- α-quartz 보정 단위격자(a 4.913 · c 5.405 · 9원자 · Levien 1980) · 직교 초격자 변환 A1 = p·a1 · A2 = q·(a1 + 2a2) · 물 0.0334 분자/Å³ · 슬래브 전체 고정 레인: COMID `src/builder/crystal_builder.py` · `crystal_std_termination.py` · `layer_builder.py`
- ClayFF Si +2.1 · O −1.05 · σ · ε: COMID `inorganic_profiles.yaml`(silica) · `week04/data/clayff_lj.csv`(Cygan 2004) · 주의: COMID 프로파일의 Si ε 는 4.0e−4, Cygan 원표는 1.84e−6 (이 강좌는 week04 표 값 사용 · 「확인 필요」 기록)
- SPC/E O −0.8476 · H +0.4238 · ε_O 0.1553 · σ_O 3.166 · O–H 1.0 Å · 109.47°: Berendsen 1987(원본 03주차 물 모델 표 · W04 슬라이드 12)
- 톨루엔 GAFF2 + AM1-BCC · ρ0 0.2: `week06/data/Toluene_gaff2.json` · W06 규칙
- 진공 ≥ 30 Å · boundary p p f · change_box · add append offset · shift · kspace_modify slab 3.0 · fix setforce · npt x y: 원본 04주차 #39 · #41 · 플랫폼 셀 23,124원자 · AAA1 216분자: 원본 04#40(paper10 Fig. 2)
- FF-neutral 토폴로지 · 메틸페놀 타입 대응(ca/c3a · oh/o2h · ho/h1o · c3/c4) · 라우팅 표 · 스택 레지스트리 · 라벨 사고: 원본 05주차 #22~#28 · COMID `src/forcefield/ff_stack.py` · `FF_AUDIT_REPORT_20260715.md`
- 혼용 조건 4 · 관계도 · 이종쌍 수치 예(σ_CO 3.283 · ε_CO 0.116 · 3.080/3.042 → 1.16 · 12-6 vs 9-6 r_min) · 재정의 4 · 검증 5: 원본 03주차 #31~#34
- 실행 결과(이 저장소에서 측정): 1,467원자 · 500 스텝 · T 298 → 307 K · PE −135,374 → −135,408 kcal/mol · 층 z 범위 0~10.2 / 10.7~25.1 / 25.1~49.7 Å · slab 보정 유 · 무 PE −130,670 vs −135,251(Δ 4,582) · E_long −32,049 vs −37,685
- 덱에서 옮긴 식 · hybrid/overlay 입력 예시(규칙 16 · 2026-11-14) → `docs/forcefield_stack_notes.md`

## 기대 결과 (`expected_output/`)
| 파일 | 내용 |
|---|---|
| `stack_summary.json` · `stack_sideview.json` | 셀 24.565 × 25.529 × 82.2 Å(z = −2.0 ~ 80.2 · 요약의 `Lz_A` 80.208 = 위 끝) · 540 / 627 / 300 원자 · 층 z 범위 |
| `in.stack` · `log.stack` · `in.stack_noslab` · `log.stack_noslab` | 조립 in 파일 · 500 스텝 로그(slab 보정 유 · 무) |
| `routed_toluene.json` · `routed_quartz.json` · `routed_water.json` | 힘장 라우팅 결과(아티팩트 일치) |
| `bad_summary.json` | 교육용 나쁜 예(`data/in_bad_mix.example`)의 요약(진공 12 Å · 바인더 QEq) · 스크립트가 만들지 않으므로 P8-2 전에 `out/` 으로 복사해 씀 |
| `stack_noslab_summary.json` | 바꿔 보기(slab 보정 없음) 요약 |
| `check_mix_stack.json` · `check_mix_bad_mix.json` | 5 ✓ · 5 ✗ |

## 체크리스트
- [ ] `stack_summary.json` 의 `min_edge_over_2rc ≥ 1` · `slab.charge_sum = 0` · `packmol.success`
- [ ] 500 스텝 뒤 세 층의 z 범위가 겹치지 않음(측면 뷰)
- [ ] `routed_toluene.json` 의 `artifact_check.all_match = true`
- [ ] `check_mix_stack.json` 5 ✓ · `in_bad_mix.example` 의 ✗ 5개를 줄과 대응시킬 수 있음
- [ ] P8-1 ~ P8-3 결과 파일 3개 · 퀴즈 5문항

## 못 끝냈다면
W09 실습은 이번 주 결과 파일을 입력으로 쓰지 않는다(W09 의 출발 구조 = W06 톨루엔 final.data 사본 `week09/data/toluene_eq.data`). 못 끝낸 지시는 `expected_output/` 과 대조해 읽고 W09 로 간다. 3층 셀은 W10 이 이 폴더의 `scripts/stack_cell.py` 로 다시 만들거나 W10 제공 셀을 쓰므로(W10 README 준비물), 이 폴더의 `scripts/` 는 지우거나 옮기지 않는다. 덱 슬라이드 62 제목의 「→ W09 벌크 검증 · W10 셀 재생성」이 이 관계다: 혼용 스택의 검증은 W09 의 벌크 물성(W06 상자에서 계산)으로 하고, 3층 셀은 W10 이 같은 빌더 `stack_cell.py` 로 다시 만든다(인장용 · 바인더 밀도만 바꿈). 이번 주 파일을 W09 · W10 이 입력으로 읽지는 않는다.
