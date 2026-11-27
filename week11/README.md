# week11 · 아스팔트: 혼합물 · PG · SARA 모델 · 첨가제 · 노화 MD (모듈 M3 · 물성 · 소재)

| 항목 | 내용 |
|---|---|
| 덱 | `slides/W11_아스팔트.html` (v3 · 70분판 57장 · 5차시 · 11-1 생산 · 등급 · 성능 요구 / 11-2 레올로지 · 바인더 시험 / 11-3 SARA · 콜로이드 · 화학 분석 / 11-4 첨가제 · 개질 원리 / 11-5 노화 · 재생) · 이전 54분판 = 4차시(11-1 혼합물과 바인더 특성 · 11-2 SARA 모델과 13분자 · 11-3 첨가제 라이브러리 · 11-4 노화와 점탄성 지표) |
| 학습목표 | ① 바인더의 성능 3(소성변형 · 저온 균열 · 수분 손상/노화)과 PG 등급(PG 64-22)을 모델의 표적으로 쓴다 ② SARA 4분획(용해도 기준)과 Li & Greenfield 12분자 + 고황 1 의 역할을 말하고, 측정 SARA wt% → 13분자 개수를 스크립트로 역산한다 ③ 첨가제 23종을 SMILES · RDKit 기술자(MW · logP · TPSA · 방향족 분율)로 표현한다 ④ 노화 = 조성 치환(U → S → L 변이 분자) 의 구조 변화를 숫자로 읽고, 점탄성 · 점착 지표의 MD ↔ 실험 대응 한계(시간 창)를 안다 |
| 선수 지식 | W01 두 재료 · W04 GAFF2 타입 · W06 Packmol · 개수 역산 · W08 라우팅 |
| 소요 시간 | 덱 83.5분(차시 19.1 · 16.2 · 18.0 · 14.6 · 15.6분 · 만들어 보기 3장 포함 · 11 · 35 · 45장 · 2026-11-27 용어 설명 · 이론 설명 보강으로 70분 → 83.5분) + 실습 20분(실행 시간: 노트북 01 약 3 s · 02 약 19 s · Packmol 포함 · 2026-11-26 격리 mdai 측정) · 54분판 기준은 강의 50분 + 실습 20분 |
| 새 용어 (5) | SARA 분획 · 콜로이드 모형 · PG 등급 · 분자 기술자(descriptor) · 조성 치환 노화 → `../GLOSSARY.md` |

## 실습 기본 순서 (처음부터 제출까지)
0. **준비물**
   - 환경 `mdai`(RDKit · Packmol 포함 · `../environment.yml`) · Claude Code · 설치 · 조작 = `../docs/claude_code_quickstart.md`
   - 이전 주차 산출물: 파일로 받는 것은 없다. P11-1 표의 MD 산출량 열이 W09 점도 · G(t) · Tg · CED 와 W10 분리일을 가리킨다(덱 2 · 3장 준비물 · 강좌 안의 위치).
   - 내 SARA 측정값 4개(S · A · R · As wt%) · 없으면 예 11 · 38 · 31 · 20(덱 25장 측정 예)
   - 내 첨가제 이름 · SMILES 1개 · 없으면 예 폴리인산 PPA `OP(=O)(O)OP(=O)(O)O`(P11-3 기본값)
1. **폴더 열기**: 터미널 → `conda activate mdai` → `cd 2026_MOOC_Lecture_Materials_70min/week11` → `claude`. 강좌 규칙 `../CLAUDE.md` 가 자동 적용된다.
2. **지시 붙여 넣기**: 덱 「만들어 보기」 장의 지시 상자(= `prompts.md` 같은 번호)를 붙여 넣고 [ ] 안만 바꾼다. 사용법 = `../docs/prompt_setup.md`(W01 54장).
   | 순서 | 덱 장 | 지시 | Claude Code 가 실행하는 것 | 결과 (`out/`) |
   |---|---|---|---|---|
   | ① | 11장 (11-1) | P11-1 성능 표적 표 | 없음(표 작성만) | `P11-1_result.md` |
   | ② | 28 · 48 · 49장 근거 | 노트북 01 「@notebooks/01_sara_library.ipynb 를 실행하고 결과를 요약해」 | `python ../run_nb.py notebooks/01_sara_library.ipynb` | `sara_library.csv` · `.json` · `svg/` · `aging_table.csv` |
   | ③ | 30 · 44장 근거 | 노트북 02 「@notebooks/02_composition_and_additives.ipynb 를 실행하고 결과를 요약해」 | `python ../run_nb.py notebooks/02_composition_and_additives.ipynb`(15/45/25/15 · `--atoms 3000 --tag mine`) | `composition_report_mine.json` · `mine.pdb` · `additive_library.csv` |
   | ④ | 35장 (11-3) | P11-2 개수 역산 검토 | `python3 scripts/composition_to_counts.py --sara 11,38,31,20 --atoms 3000 --tag mine`(③ 의 mine 파일을 내 값으로 덮어씀) | `composition_report_mine.json` · `mine.pdb` · `P11-2_result.md` |
   | ⑤ | 45장 (11-4) | P11-3 내 첨가제 1행 | `out/additive_library.csv` 가 없을 때만 `python3 scripts/additive_library.py` | `P11-3_result.md` |
3. **승인**: 명령 실행 · 파일 저장 승인 창에서 명령 줄(특히 `--sara` · `--atoms` · `--tag` 값)을 읽고 승인한다. `data/` · `scripts/` 를 고치자는 요청은 거절한다(P11-3 의 data/ 추가는 아래 「내 첨가제 다시 계산」 절차로만).
4. **결과 위치**: 모두 `out/` 에 남는다 · 대화는 `claude -c` 로 이어서. 노트북은 출력이 노트북 파일에 저장된다(주차 폴더 기준 경로).
5. **기준 결과와 비교** (`expected_output/` · 상세 = `expected_output/README.md`)
   - `out/sara_library.csv` 33행(비노화 13 + 노화 변이 20) · HighS13 의 S = 3 · `aging_table.csv` 10행 → 같은 이름 기준 파일과 내용이 같아야 한다.
   - 노트북 02 의 `out/composition_report_mine.json`(15/45/25/15 · `--atoms 3000`) = `expected_output/composition_report_mix.json` 과 같은 내용(40분자 · 3,220원자 · `wt_error_pct` 네 값 |오차| ≤ 1 · `packmol.success: true` · 분자간 최소 거리 3.297 Å ≥ tolerance 3.0).
   - P11-2 의 내 값(기본 11 · 38 · 31 · 20) 실행값: 42분자 · 3,371원자 · 오차 +0.4 / −0.2 / +0.4 / −0.6 · H/C 1.391 · S/C 0.0143 · L 54.5 Å · Packmol 통과(최소 거리 3.293 Å) · 기준 파일은 없음(2026-11-26 격리 mdai 실행값 · 덱 30장 조작형과 같은 개수).
   - `out/additive_library.csv` 23행 = `expected_output/additive_library.csv`.
   - `--atoms` 를 빼면 기본값 1,500원자로 계산되어 개수 · 오차가 기준 결과와 다르다(예 15/45/25/15 → 19분자 · 1,522원자). 기준 결과는 모두 `--atoms 3000` 이다.
6. **제출** (덱 57장): `out/composition_report_mine.json` · `out/additive_library.csv`(+ 내 첨가제 1행) · `out/aging_table.csv` · `out/P11-1_result.md` ~ `P11-3_result.md`

### 내 첨가제 다시 계산 (P11-3 뒤 · 선택)
`scripts/additive_library.py` 는 `data/additives_comid.csv` 의 각 행마다 `data/mol/additives/<additive_id>.mol` 파일을 읽는다. CSV 에 행만 더하면 `OSError: Bad input file` 로 멈춘다(2026-11-26 확인). 승인 뒤 다음 순서로 한다.
1. mol 파일 만들기: `python3 -c "from rdkit import Chem; from rdkit.Chem import AllChem; m=Chem.AddHs(Chem.MolFromSmiles('OP(=O)(O)OP(=O)(O)O')); AllChem.EmbedMolecule(m, randomSeed=1); Chem.MolToMolFile(m,'data/mol/additives/PPA.mol')"`
2. `data/additives_comid.csv` 끝에 1행: `PPA,Polyphosphoric acid,chemical,,PPA.mol,`(열 = additive_id · name · category · molecular_weight_comid · mol_file · description · category 는 polymer · organic_polymer · organic_wax · chemical · inorganic 중)
3. `python3 scripts/additive_library.py` → 24종 · PPA 행 H4O7P2 · MW 178.0 · logP −0.81 · TPSA 124.3
- 스크립트의 `ff` 열은 규칙 표시다(SiO2 · NanoClay = clayff · 나머지 = gaff2). 인(P) 같은 원소의 타입이 실제로 있는지는 W04 · W08 방식으로 따로 확인하고, P11-3 결과의 「확인 필요」 표시는 지우지 않는다.
- 연습 뒤 원래 23종으로 되돌리려면 추가한 행과 mol 파일을 지우고 다시 실행한다.

## 못 끝냈다면
W12 · W14 실습은 이번 주 결과 파일을 입력으로 쓰지 않는다(W12 README 준비물 · W14 는 13분자 SMILES 와 노화 변이를 `week14/data/sara_molecules.csv` 로 따로 가진다). 못 끝낸 지시는 `expected_output/` 의 개수표(`composition_report_mix.json`) · `additive_library.csv` · `aging_table.csv` 와 대조해 읽고 W12 로 간다(덱 57장).

## 실행 환경 · Claude Code (기본)
1. 터미널 → `conda activate mdai` → `cd 2026_MOOC_Lecture_Materials_70min/week11` → `claude`. RDKit · Packmol 은 mdai(`../environment.yml`)에 포함 · 설치 · 조작은 `../docs/claude_code_quickstart.md`.
2. 지시 예: 「scripts/sara_library.py 와 scripts/aging_substitute.py 를 실행하고 out/sara_library.csv 를 expected_output/ 과 비교해」 → 승인 창에서 명령 확인 → 승인.
3. 결과는 `out/` 에 그대로 남는다 · 대화는 `claude -c` 로 이어서.
- 노트북(`notebooks/*.ipynb`)은 같은 스크립트를 부르는 묶음이다. 실행: 「@notebooks/01_sara_library.ipynb 를 실행하고 결과를 요약해」 → Claude Code 가 `python ../run_nb.py notebooks/01_sara_library.ipynb` 를 승인 후 실행(주차 폴더 기준 경로 · 출력은 노트북에 저장).
- 노트북 안 「덱 NN장」 표기는 70분판 장 번호다(2026-11-26 정리): 노트북 01 = 28장(13분자 그림) · 48 · 49장(노화 변이) / 노트북 02 = 30장(개수 역산) · 35장(P11-2) · 37 ~ 45장(P11-3) · 44장(아스팔텐 25 % 바꿔 보기).
- (선택) Colab: 노트북 첫 셀의 `google.colab` 분기가 저장소 받기 · RDKit 설치를 한다.

## Claude Code 지시 (덱 「만들어 보기」 장)
`prompts.md`: P11-1 내 바인더의 성능 표적 표(덱 11장) · P11-2 측정 SARA → 13분자 개수표 검토(덱 35장) · P11-3 내 첨가제 SMILES → 기술자 · 힘장 · 함량 표(덱 45장). 지시를 붙여 넣고 [ ] 안만 바꾼다 · 파일은 Claude Code 가 경로로 직접 읽는다. 결과 = `out/P11-n_result.md`. 사용법 = `../docs/prompt_setup.md`(W01 54장).

## 실습 순서
1. **01** `notebooks/01_sara_library.ipynb`: 13분자 라이브러리(SMILES → 분자량 · 원소 · 기술자 · 2D 그림) → 노화 변이 표 (5분 · 실행 약 3 s)
2. **02** `notebooks/02_composition_and_additives.ipynb`: SARA wt% → 개수 역산(`--atoms 3000 --tag mine`) → Packmol 작은 셀 → 첨가제 23종 기술자 표 (10분 · 실행 약 19 s · Packmol 약 15 s)
3. **확인** `out/sara_library.csv` 비노화 13행(전체 33행) · `out/composition_report_mine.json`(노트북 02 · = `expected_output/composition_report_mix.json`) 의 `wt_error_pct` 절대값 ≤ 1 · `packmol.success` · `out/additive_library.csv` 23행
4. **제출** `composition_report_mine.json` · `additive_library.csv`(+1행) · `aging_table.csv` · P11-1 ~ P11-3 결과 (덱 57장 · 54분판 표기 = `composition_report_mix.json` · `additive_library.csv` · P11-1 ~ P11-3 결과)
5. **바꿔 보기** `python3 scripts/composition_to_counts.py --sara 15,45,15,25 --atoms 3000 --tag asp25 --no-pack` (아스팔텐 15 → 25 wt% · 덱 44장 · = `expected_output/composition_report_asp25.json`) · `--sara 11,32,40,17 --atoms 3000 --tag aaa1like --no-pack` (Li & Greenfield AAA-1 의 질량 분율 · = `expected_output/composition_report_aaa1like.json`)

Claude Code 없이 직접 실행: `conda activate mdai` 뒤 `python3 scripts/sara_library.py` → `aging_substitute.py` → `composition_to_counts.py --atoms 3000` → `additive_library.py` 순서 (RDKit · Packmol = mdai 포함 · 세 번째 명령의 결과 `out/composition_report_mix.json` · `mix.inp` = `expected_output/` 같은 이름 파일).

## 스크립트
| 파일 | 역할 |
|---|---|
| `scripts/sara_library.py` | `data/sara_molecules.csv`(12분자 U/S/L 32행) + 고황 분자 mol → 분자량 · 원소 · H/C · 방향족 C 분율 · logP · TPSA · 2D SVG |
| `scripts/aging_substitute.py` | 같은 골격 U → S → L 의 O 수 · 분자량 · TPSA 변화 표 (노화 = 조성 치환의 근거) |
| `scripts/additive_library.py` | 연구 플랫폼 첨가제 mol 23종 → SMILES · 기술자 · 군(고분자 · 계면 · 왁스 · 나노) · 힘장 표시 |
| `scripts/composition_to_counts.py` | SARA wt% → 13분자 개수(분획 내 배분 = AAA-1 비율 · 탐욕 ±1 조정) → 원소비 · 상자 길이 → RDKit 3D → Packmol 상자 → 분자간 최소 거리 |

## 숫자의 출처
- 12분자 SMILES · 노화 변이(S = RTFOT 단기 · L = PAV 장기): 연구 플랫폼 `paper_exports/molecule_id_map_20260716.csv` · `data/molecules/asphalt_binder.yaml`: 원전 Li & Greenfield (2014) Table 1
- 고황 13번째 분자 HighS13: 연구 플랫폼 선행 연구 S6422 세트(`paper7_s6422_moles/S6422-AS-HighS13.mol`)
- AAA-1 · AAK-1 · AAM-1 개수표(X1 72 · 60 · 90 분자) · 분획 분율: 같은 yaml(Li & Greenfield 2014 Table 1 · 2026-10-12 보정)
- 첨가제 23종 · 분자량 · 분류: 연구 플랫폼 `data/molecules/additives.yaml` + mol 파일(NanoClay 는 CTAB 형식 오류로 분자량만)
- 바인더 성능 3 · PG 64-22 · RTFO/PAV · G*/sinδ · S · m-value · SARA wt% 범위(S 5~15 · A 30~45 · R 25~35 · As 5~20) · 측정 예(S 11 A 38 R 31 As 20) · 3.6 Å 적층: 원본 07주차 덱 #6~#11 · #19 · #20
- 이 저장소에서 계산한 값(RDKit 2026.09 · Packmol 20.x · 2026-11-26 RDKit 2026.09.2 · Packmol 21.0.1 재실행에서도 같음): 13분자 분자량 · 원소 · 기술자 · 15/45/25/15 wt% `--atoms 3000` → 40분자 3,220원자 · L 53.4 Å(ρ0 0.2) · wt% 오차 ≤ 0.8 · Packmol 분자간 최소 거리 3.297 Å · AAA-1 X1 질량 분율 11.1/31.9/39.7/17.2(개수 분율 11/33/44/11 과 다름) · 노화 ΔMW(L) +14 ~ +98 · O 0 → 최대 7

## 기대 결과 (`expected_output/`)
| 파일 | 내용 |
|---|---|
| `sara_library.csv` · `.json` · `svg/` | 33행(13 비노화 + 20 노화 변이) · 2D 구조 13 |
| `aging_table.csv` | 10 골격의 U → S → L 변화 |
| `additive_library.csv` | 23종 기술자 |
| `composition_report_{mix,asp25,aaa1like}.json` · `mix.inp` · `mix_packmol.log` | 개수 · 오차 · 원소비 · 상자 · Packmol 결과 · 모두 `--atoms 3000`(mix = 노트북 02 의 `composition_report_mine.json` 과 같은 내용) |
| `mol2d.json` | 덱 그림용 2D 좌표(원자 · 결합) · 실습 스크립트가 만들지 않음(비교 대상 아님 · W14 `export_deck_data.py` 가 읽음) |

## 체크리스트
- [ ] `sara_library.csv` 13 비노화 행 · HighS13 의 S = 3
- [ ] `composition_report_mine.json`(54분판 표기 `composition_report_mix.json`) 의 `wt_error_pct` 네 값 모두 |오차| ≤ 1 · `packmol.success: true`
- [ ] `additive_library.csv` 에 내 첨가제 1행 추가(P11-3) · ff 열이 비어 있지 않음
- [ ] 노화 표에서 포화분 2종에 변이가 없는 이유 설명
- [ ] P11-1 ~ P11-3 결과 파일 3개 · 퀴즈 5문항(`quiz.md`) · 평가문항 10문항

## 13분자 혼합 셀과 W18 「아스팔트 평균 분자」 (2026-11-14 · 18주 과정)
- 이번 주의 13분자 혼합 셀(Li & Greenfield 12분자 + HighS13 · Packmol 상자)은 **조성 · 구조 학습용**이다. LAMMPS 로 계산하지 않는다 · 강좌의 LAMMPS 계산 사례는 단순화 분자 한 종류를 채운 상자(W06 톨루엔 상자 방식 · `../mdworkflow/`)만 쓴다. 12분자 혼합 셀 계산은 `../mdworkflow/README.md` 「확장(강의 밖 · 선택)」.
- W18 폐루프(`../loop/`)는 바인더를 **평균 분자(average molecule) 한 종류**로 나타낸다: 후보 168개 = 방향족 핵 7(벤젠 · 테트랄린 · 나프탈렌 · 페난트렌 · 벤조티오펜 · 디벤조티오펜 · 퀴놀린) × 알킬 사슬 1 · 2개 × 길이 1 ~ 12 · 대리모델 입력 = RDKit 기술자 5개(MW · fa · H/C · het · rot).
- 만드는 법: `../loop/scripts/library.py` · Claude Code 지시문 L-2(`../loop/prompts.md`). 덱 28장 아래 띠(한 줄 · 54분판 11장 띠의 원문 = `docs/덱에서_옮긴_내용.md` §2).

## 덱에서 뺀 내용
`docs/case_wet_bulk.md`: 원본 07주차 부록 사례연구(물 · 염수 열화 MD · 습윤 벌크 물 군집) · `docs/rheology_notes.md`: 점탄성 식 · 마스터커브 · 실측 대조(W16 에서 다룸) · `docs/덱에서_옮긴_내용.md`: 70분판에서 옮긴 장 · 띠(화면 문장 · 노트 · 이유) · `docs/w70_calc.py`: 70분판 새 계산값(CII · Mn · Mw · 재생제 · WLF) 재현 → `docs/w70_calc_result.txt`(`python3 docs/w70_calc.py` · 2026-11-26 재실행 결과 같음)
