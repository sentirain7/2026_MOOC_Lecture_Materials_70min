# week15 · 신경망 · 그래프 · 불확실성 (모듈 M4 · 도구 주차)

| 항목 | 내용 |
|---|---|
| 덱 | `slides/W15_신경망그래프불확실성.html` (60장 · 89.2분 · 5차시 · v3) |
| 학습목표 | ① 가중합 · 활성 · 손실 · 경사하강 · 역전파로 신경망 학습 한 걸음을 숫자로 읽는다 ② 분자를 노드 · 엣지 특징 그래프로 바꾸고 메시지 패싱 층 수와 도달 범위를 연결한다 ③ 스칼라 물성은 불변 설계로 충분함을 회전 대칭으로 판단한다 ④ GP 의 μ · σ 를 얻고 보정 곡선으로 σ 를 확인한다 ⑤ 획득함수 · κ 를 탐색 단계에 맞게 고르고 적용 영역 판정을 붙인다 |
| 선수 지식 | W13 학습 · 검증 분할 · 누수 · W14 표현자 · 트리 대리모델(이름만) · W09 밀도 · CED |
| 소요 시간 | 강의 89.2분(차시 15-1 20.8 · 15-2 17.8 · 15-3 16.9 · 15-4 16.3 · 15-5 17.4분 · 2026-11-27 용어 설명 · 이론 단락 보강으로 70 → 89.2분) + 실습 25분 |
| 새 용어 (10) | 덱 13장: 활성 함수 · 경사하강 · 학습률 · 역전파 · 에폭 / 덱 24장: 메시지 패싱 · 등변성 · 가우스 과정 · 보정 · 획득함수 → `../GLOSSARY.md` |
| 도구 주차 | 새 물리 없음 · W16 자율 탐색 루프에서 쓰는 모델 계열 · 불확실성 · 다음 계산 대상 선정만 |
| 환경 | numpy · scipy · scikit-learn · RDKit (torch 와 GPU 는 필요 없음 · 학습 없이 순전파와 GP 만) |

## 만들어 보기 (덱 25 · 48 · 58장 · `prompts.md`)
- **P15-1** 내 분자 그래프 → 3층 순전파 → 도달 원자 수 해석 → `out/P15-1_result.md`
- **P15-2** calibration.json → 물성별 보정 판정 · σ 배율 s → `out/P15-2_result.md`
- **P15-3** 획득함수 5종 비교 → 내 단계의 κ 선택 · 근거 → `out/P15-3_result.md`

## 실습 순서 (처음부터 끝까지 이 차례대로 · 기본 = 내 컴퓨터 · mdai · Claude Code · `../docs/claude_code_quickstart.md`)

### 1. 준비물 확인
- **환경** conda `mdai` (numpy · scipy · scikit-learn · RDKit · torch 와 GPU 는 필요 없음)
- **이전 주차 산출물** 필요 없음. 이 폴더의 `data/` 두 파일(`sara_molecules.csv` · `comid_coverage.csv`)만 쓴다. W13 · W14 는 개념만 이어진다(덱 2장).
- **내 분자 SMILES 1개** (P15-1 · 예: `data/sara_molecules.csv` 의 한 분자)

### 2. 폴더 열기 (매번 · W01 덱 54장 · W02 덱 14장)
터미널 → `conda activate mdai` → `cd 2026_MOOC_Lecture_Materials_70min/week15` → `claude` (저장소 `CLAUDE.md` 의 강좌 규칙을 자동으로 읽음).

### 3. 지시 붙여 넣기 (덱 지시 상자 「복사」 또는 `prompts.md`)
[ ] 안만 바꾼다 · 지시 1개 = 대화 1개(주제가 바뀌면 `/clear`) · 사용법 = `../docs/prompt_setup.md`.

| 차례 | 지시 | 덱 장 | Claude Code 가 실행하는 것 | 결과 위치 |
|---|---|---|---|---|
| ① | **P15-1** 내 분자 그래프 → 3층 순전파 해석 | 25장 | `scripts/mol_graph.py --smiles "[내 SMILES]"` → `scripts/mpnn_forward.py --graph out/graph_mine.json --layers 3` | `out/graph_mine.json` · `out/mpnn_forward.json` · `out/P15-1_result.md` |
| ② | **P15-2** 보정 판정 · σ 배율 s | 48장 | `scripts/gp_demo.py` → `scripts/calibration.py` | `out/gp_demo.json` · `out/calibration.json` · `out/P15-2_result.md` |
| ③ | **P15-3** 획득함수 5종 비교 → κ 선택 | 58장 | `scripts/acquisition.py --kappa 2 --rounds 5` | `out/acquisition.json` · `out/P15-3_result.md` |

노트북 `notebooks/01_graph_mpnn.ipynb` · `02_gp_calibration_acquisition.ipynb` 은 같은 순서 + 그림(P15-1 = 01 의 「3)」 셀 · P15-2 = 02 의 「1)」 「2)」 셀 · P15-3 = 02 의 「4)」 셀). 전체 약 30초(CPU).

### 4. 승인
- 승인 창에서 무엇을 실행 · 어느 경로 · 되돌릴 수 있나를 읽고 승인한다(W02 덱 15 · 16장). 기본 모드에서는 명령 실행 · 파일 쓰기마다 승인 창이 뜬다.
- 확인할 명령: 위 표의 `python3 scripts/….py` 와 `out/P15-n_result.md` 쓰기뿐이다. 다른 폴더를 쓰거나 지우는 명령은 거절한다.

### 5. 결과 위치 (`out/`)
- P15-1: `graph_mine.json` · `mpnn_forward.json` · `P15-1_result.md`
- P15-2: `gp_demo.json` · `calibration.json` · `P15-2_result.md`
- P15-3: `acquisition.json` · `P15-3_result.md`
- 기본 실행(아래 「직접 실행할 때」): `graph_toluene.json` · `graph_summary.csv` · 톨루엔 2층 `mpnn_forward.json` · (선택) `w15_deck_data.js`
- 주의: `mpnn_forward.json` 과 `acquisition.json` 은 실행할 때마다 덮어쓴다. P15-1 뒤의 `mpnn_forward.json` 은 내 분자 · 3층 값이라 톨루엔 기준(y −0.4244)과 다르다. 노트북 01 을 끝까지 돌리면 「3)」 셀의 예시 분자(AR-DOCHN) 값이 남는다.

### 6. 기준 결과와 비교 (`expected_output/`)
| 결과 | 기준 | 판정 |
|---|---|---|
| `out/mpnn_forward.json` (P15-1 · 내 분자) | `readout_y` = `readout_y_permuted` · `reach_from_node0` 이 `graph_distance_from_node0` 과 맞음 | 순열 불변 · 3층 = 3결합 거리 확인 |
| 톨루엔 기본 실행 `mol_graph.py` → `mpnn_forward.py` | `expected_output/graph_toluene.json` · `graph_summary.csv` · `mpnn_forward.json` · 노드 7 · 엣지 7 · y −0.4244 · 도달 L1 2 · L2 4 · L3 6 · L4 7 | 숫자 완전 일치 |
| `out/calibration.json` (P15-2) | `expected_output/calibration.json` · 적합 GP 68 % → 0.75 · 95 % → 0.943 · 잡음 과소 0.47 · 0.773 · 연구 플랫폼 밀도 s 1.175 | 숫자 완전 일치 |
| `out/gp_demo.json` (P15-2) | `expected_output/gp_demo.json` · σ 평균 0.423 → 0.114 | 숫자 완전 일치 |
| `out/acquisition.json` (P15-3) | `expected_output/acquisition.json` · UCB κ 2 의 x* 0.29 → 0.71 → 0.67 → 0.77 → 0.72 · 찾은 최고 참값 0.983 ↔ κ 0 0.607 | 숫자 완전 일치(`--kappa 2 --rounds 5` 일 때만) |
| `P15-n_result.md` | 덱 25 · 48 · 58장 아래 확인 2개 · 기대 결과 표 | 확인 항목 모두 충족 |

같은 결과 판정 폭: 입력 · 시드가 고정이라 숫자 완전 일치가 기준이다(2026-11-26 격리 mdai · numpy 2.5 에서 7개 파일 모두 바이트 동일).

### 7. 제출
- `out/mpnn_forward.json`(P15-1 의 내 분자 · 3층) · `out/calibration.json` · `out/acquisition.json`(κ 2 · 5라운드) + `out/P15-1_result.md` ~ `P15-3_result.md` (W01 덱 52장 주차별 제출 파일 「JSON 3개」)
- 6단계에서 톨루엔 기본 실행을 했다면 `mpnn_forward.json` 이 톨루엔 값으로 바뀌어 있다. P15-1 의 두 명령(`mol_graph.py --smiles …` → `mpnn_forward.py --graph out/graph_mine.json --layers 3`)을 다시 실행해 내 분자 값으로 되돌린다.
- 바꿔 보기로 `acquisition.py --kappa 3` 등을 돌렸다면 제출 전에 `--kappa 2 --rounds 5` 로 다시 실행한다. 다른 κ 로 돌려도 JSON 키 이름은 `ucb_k2` 그대로이고 실제 값은 그 안의 `kappa` 에 적힌다.
- 못 끝냈다면 `expected_output/` 의 같은 이름 JSON 으로 W16 진행 가능(덱 60장).

### 바꿔 보기 (선택)
`mol_graph.py --smiles` 에 내 분자 · `acquisition.py --kappa 0 / 3` (덱 58장 `--kappa 3 · --rounds 8`) · 덱 42장 GP 손잡이 슬라이더 · 덱 07장 학습률 조작형 · 덱 52장 EI 분해 조작형.

직접 실행할 때는 week15 폴더에서(Claude Code 안에서는 명령 앞에 `!`):
```
python3 scripts/mol_graph.py && python3 scripts/mpnn_forward.py
python3 scripts/gp_demo.py && python3 scripts/calibration.py && python3 scripts/acquisition.py
python3 scripts/export_deck_data.py          # 덱용 데이터(선택)
```
선택 경로: Claude Code 를 쓸 수 없으면 노트북 첫 셀(Colab 에서 저장소 받기)과 `../docs/colab_quickstart.md` · 채팅형 지시 사용법 `../docs/prompt_setup.md` §5.
노트북 전체 실행(출력이 노트북에 저장 · 그림 확인용): week15 폴더에서 `python ../run_nb.py notebooks/01_graph_mpnn.ipynb notebooks/02_gp_calibration_acquisition.ipynb` · Claude Code 에는 「`@notebooks/…ipynb` 를 실행하고 결과를 요약해」. `jupyter nbconvert --execute` 는 notebooks/ 에서 실행되어 경로가 어긋나므로 쓰지 않는다. 노트북 첫 셀(저장소 받기 · pip 설치)은 Colab 용 · 로컬 mdai 에는 패키지가 이미 있음. 노트북 안의 「덱 N장」 표기는 70분판(60장) 덱 번호다(P15-1 = 25장 · P15-2 = 48장 · P15-3 = 58장). 노트북 02 의 그림 셀 앞 글꼴 셀이 저장소 맨 위 `kfont.py` 로 한글 글꼴을 등록한다.

## 숫자의 출처
- 그래프 · 메시지 패싱 · GP · 보정 · 획득함수 수치 = 이 폴더의 스크립트를 2026-11-08 에 conda env mdai(numpy 2.4 · scikit-learn 1.9 · RDKit 2026.09)으로 실제 실행한 값 → `expected_output/` (2026-11-26 격리 mdai · numpy 2.5 · scikit-learn 1.9 · RDKit 2026.09 재실행 · 같은 값)
- GP · 보정 · 획득함수 예제의 함수는 **가정 함수**(`scripts/common_gp.py` · 봉우리 2개 · 실측 아님 · 원본 10주차 보충A #22 「가정 예시」와 같은 성격)
- COMID 실측: 커버리지 4물성(밀도 68 → 62 · 95 → 88 % 등)과 LOGO R² = `claude_science_export/comid_reliability.md` §1 · §2 → `data/comid_coverage.csv` · RMSE 0.0078 · 0.0085 · 0.0109 · 행 수 5,346 · 165 · Graphormer-3D 4층 · 4헤드 · 엣지 특징 6 = 원본 10주차 #13 ~ #20 · 콜드스타트 라벨 12 · 시드 8 = COMID `contracts/policies/inverse_pipeline.py`(원본 보충B #10)
- σ 배율 s = COMID 커버리지 두 점에 정규 가정 포함률 2Φ(r · z_p) − 1 을 맞춘 r 의 역수(`calibration.py`)

## 기대 결과 (`expected_output/`)
| 파일 | 내용 |
|---|---|
| `graph_toluene.json` · `graph_summary.csv` | 톨루엔 노드 7 · 엣지 7 · 특징 11 + 3 · SARA 12분자 + 톨루엔 노드 20 ~ 67 · 엣지 24 ~ 77 |
| `mpnn_forward.json` | 은닉 4 · 2층 · y −0.4244 · 섞은 입력 동일 · 노드 0 도달 L1 2 · L2 4 · L3 6 · L4 7 (톨루엔 기본 실행 · P15-1 뒤 `out/` 값과는 다름) |
| `gp_demo.json` | 점 2 → 6 · σ 평균 0.423 → 0.114 · 2D 적용 영역 d 0.12 안 \|오차\| 0.048 · 밖 0.173 |
| `calibration.json` | 적합 GP 68 → 0.75 · 95 → 0.943 · 잡음 과소 0.47 · 0.773 · COMID r · s |
| `acquisition.json` | UCB κ 2 · κ 0 · κ 0.1 · EI · 최대 분산 5라운드 · 찾은 최고 참값 0.983 ↔ 0.607 |
| `w15_deck_data.js` | 덱이 읽는 데이터(위 JSON 요약) |

## W18 폐루프와의 연결 (2026-11-14 · 18주 과정)
- 덱 표기: 연구 플랫폼의 커버리지 · LOGO R² · GP 설정 · 콜드스타트 정책 · 기본 κ 0.1 = **참고 사례(연구 플랫폼 결과)** · 숫자 그대로.
- 이번 주 획득함수는 W18 폐루프(`../loop/`)에서 실제로 돈다: 대리모델의 μ · σ → 두 표적(밀도 · CED) 중 더 먼 쪽 거리를 줄일 기대 개선(체비셰프 EI · 기본 `acquisition: cheb` · 선택: 두 표적에 동시에 가까워질 기대 초부피 개선 EHVI · UCB · `../loop/scripts/acquire.py`) → 다음 후보 2개 → MD 워크플로우(`../mdworkflow/`)로 계산 → 결과를 대리모델 학습 데이터로 되돌림. Claude Code 지시문 L-5(`../loop/prompts.md`) · 덱 49장 「강좌 안의 위치」.

## 보충 문서
- `docs/gnn_notes.md` · 덱에서 뺀 내용: 결정 그래프 엣지 규칙 · 등변 GNN 식 · Graphormer-3D 어텐션 식 · 학습 루프 코드 · 불확실성 추정 3종 · 오차 합성 사슬 · 외삽 사례 · κ 선택 표 · 콜드스타트
- `docs/덱에서_옮긴_내용.md` · 54분판 → 70분판 보강 때 바꾼 화면 문장 원문
