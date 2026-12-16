# week01 · 과정 개요: 배합 설계의 한계에서 역설계까지

| 항목 | 내용 |
|---|---|
| 덱 | `slides/W01_과정개요.html` (슬라이드 62개 · 5차시) |
| 학습목표 | ① 배합 설계의 세 가지 한계 설명 ② 순방향 설계와 역설계의 차이를 그림으로 설명 ③ 표적 물성이 갖춰야 할 네 요소(수치 · 단위 · 산출 방법 · 방향) 이해 ④ 네 스케일에서 분자동역학과 대리모델의 위치 이해 ⑤ 자율 탐색 파이프라인 6단계와 18주 지도 연결 (W17 MD 워크플로우 조립 · W18 폐루프 통합 실습 · 최종 프로젝트) |
| 선수 지식 | 배합 설계 경험 · 응력–변형률 · 스프레드시트. 이 셋이면 된다 |
| 소요 시간 | 실습 10분 (+ 선택 15분) |
| 새 용어 (11) | 덱 슬라이드 22 의 5개: 역설계 · 표적 물성 · 분자동역학 · 힘장 · 대리모델 (→ `../GLOSSARY.md`) / 덱 슬라이드 47 의 6개: 멀티스케일 · 조대입자 · 유한요소 · 디지털 섀도 · 고처리량 스크리닝 · 자율 실험실 / 그 밖에 이 주차에서 처음 나오는 말: 디지털 트윈(슬라이드 36) · 능동학습(슬라이드 41) |
| 준비물 | Claude 유료 요금제(Pro 이상) 또는 Console(API) 계정 · conda `mdai`(설치 지시 I-1 · I-2) · 운영체제 macOS · Linux · Windows(WSL2) |

## 만들어 보기 (덱 슬라이드 23 · 59 · Claude Code)
1. **P1-1** `prompts.md` 의 지시를 Claude Code 에 붙여 넣어 내 재료의 조성 변수 4개 · 표적 물성 2개 표 → 수준 수의 곱 = 조합 수 → `out/P1-1_result.md` → 덱 슬라이드 9 계산기 · `live/combination_space.ipynb` 로 자릿수 차 확인
2. **P1-2** 환경 점검: Claude Code 가 노트북 실행 → `out/setup_report.json` · `claude --version` · `lmp` · conda 환경 표 → 조치 필요 항목은 원인 · 조치 표 → 승인 후 실행 → `out/P1-2_result.md`

## 실습 순서 (처음부터 끝까지 이 차례대로)

### 1. 준비물 확인
| 항목 | 내용 |
|---|---|
| Claude Code | 유료 요금제(Pro 이상) 또는 Console(API) 계정 · 무료 요금제 불가 · 설치 · 로그인: `../docs/claude_code_quickstart.md` (덱 슬라이드 55) |
| 터미널 · conda | 강좌 환경 `mdai` (`../environment.yml`) · 손으로 설치하는 것은 Claude Code 하나 · conda · mdai 는 설치 지시 I-1 · I-2 · 전체 점검 I-5 (`../docs/install_prompts.md` · 덱 슬라이드 57) |
| 운영체제 | macOS · Linux · Windows 는 WSL2 Ubuntu 권장 (덱 슬라이드 56) |
| 이전 주차 산출물 | 없음 (첫 주차) · 이번 주 결과는 W02 에서 각각 따로 쓰인다: `P1-1_result.md` 의 표 → W02 P2-1 검색식 블록 · `setup_report.json` → W02 실행 환경 확인 (덱 슬라이드 62) · P1-1 과 P1-2 는 서로의 결과를 쓰지 않으므로 순서를 바꿔도 된다 |

### 2. 폴더 열기 (매번 · 덱 슬라이드 54)
터미널 → `conda activate mdai` → `cd week01` → `claude` (처음이면 로그인). 저장소 맨 위 `CLAUDE.md`(강좌 규칙)를 Claude Code 가 자동으로 읽는다.

### 3. 지시 붙여 넣기 (덱 지시 상자 「복사」 또는 `prompts.md`)
[ ] 안만 바꾼다 · 파일은 붙여 넣지 않고 `@경로` 로 가리킨다 · 사용법 = `../docs/prompt_setup.md`.

| 차례 | 지시 | 덱 장 | 쓰는 파일 | 결과 위치 |
|---|---|---|---|---|
| ① | **P1-1** 내 재료의 조성 변수 4개 · 표적 물성 2개 표 → 수준 수의 곱 = 후보 조합 수 | 슬라이드 23 | (실행 코드 없음 · 곱 계산만 python) | `out/P1-1_result.md` → 덱 슬라이드 9 계산기 · `live/combination_space.ipynb` 로 자릿수 차 확인 |
| ② | **P1-2** 환경 점검 노트북 실행 → `claude --version` · `lmp` · conda 환경 표 → 조치 필요 항목 = 원인 · 조치 표 | 슬라이드 59 | `notebooks/00_setup_check.ipynb` (`scripts/setup_check.py` 와 같은 점검) | `out/setup_report.json` · `out/papers_by_year.png` · `out/P1-2_result.md` |
| ③ | 선택 · 덱 슬라이드 9(조합 공간 계산기)와 같은 계산을 코드로 | 슬라이드 9 · 10 | `live/combination_space.ipynb` | 노트북 출력(파일 없음) |

P1-2 에서 Claude Code 는 week01 폴더에서 `python ../run_nb.py notebooks/00_setup_check.ipynb` 로 노트북을 실행한다. 파이썬 · 패키지 버전 확인 → 공개 데이터 101행 읽기 → 그림 1장 → 보고서 저장. 예상 소요 10분(노트북 실행 자체는 몇 초).

### 4. 승인 (덱 슬라이드 54 · 55)
- 명령 · 설치 승인 창에서 무엇을 실행 · 어느 경로 · 되돌릴 수 있나를 읽고 승인한다.
- P1-2: 실행 명령이 `python ../run_nb.py notebooks/00_setup_check.ipynb` 인지 확인한다. 노트북과 `scripts/` 는 고치지 않는다.
- 조치 필요 항목(예: `lmp` 없음)은 Claude Code 가 원인 · 조치 표를 먼저 보고한다 → 설치 · 변경도 승인한 뒤에만 실행된다(mdai 안에서만).

### 5. 결과 위치
- `out/`: `P1-1_result.md` · `setup_report.json` · `papers_by_year.png` · `P1-2_result.md`
- (W01 끝) 설치 지시 I-5 결과 = 저장소 맨 위 `out/I-5_result.md`

### 6. 기준 결과와 비교
`out/setup_report.json` 의 ok · data_rows(보고서의 `data.rows`)를 `expected_output/` 과 비교한 보고를 읽는다.

| 결과 | 기준 | 판정 |
|---|---|---|
| `out/setup_report.json` | `expected_output/setup_report.json` · `"ok": true` · `data.rows` 101 · `data.years` [2020, 2026] · `data.columns` 8개 | 이 네 값이 같으면 통과 · `python` · `packages` 버전은 설치 시점에 따라 다를 수 있다(비교 제외) · 기준 파일은 `scripts/setup_check.py` 로 만들어 `created` · `figure` 칸이 더 있다(노트북 결과에는 없음 · 비교 제외) |
| `out/papers_by_year.png` | `expected_output/papers_by_year.png` · 2020 ~ 2026 막대 7개 · 6 · 10 · 23 · 15 · 16 · 19 · 12편 | 막대 높이가 같으면 통과 · 그림 크기는 노트북(여백 자름)과 스크립트(960 × 540)가 다르다 |
| `out/P1-1_result.md` | 덱 슬라이드 23 아래 확인 2개 · 예시 5 × 3 × 5 × 4 = 300 후보 | 표적 2개에 수치 · 단위 · 산출 방법 · 방향이 모두 있는가 · 조합 수가 연간 실험 수(예시 100)를 넘는가 · 수치는 「확인 필요」 표시 유지 |
| `live/combination_space.ipynb` (선택) | 덱 슬라이드 2 · 9 · 종류 13 · 단계 5 · 온도 4 → 4.88 × 10⁹ · 실험 대비 7.7 자릿수 | 같은 숫자가 나오면 통과 |

### 7. 제출
- `out/setup_report.json` 1개 (W01 덱 슬라이드 50 주차별 제출 파일)
- 함께 보관: `out/P1-1_result.md`(조성 변수 · 표적 표 · 조합 수 → W02 P2-1 검색식 블록) · `out/P1-2_result.md`(덱 슬라이드 62 오늘의 산출물)

Claude Code 없이 확인할 때: mdai 환경의 week01 폴더에서 `python3 scripts/setup_check.py` · 노트북을 직접 보려면 `jupyter lab`. (선택 경로) Colab: `../docs/colab_quickstart.md`.
`run_nb.py` 는 주차 폴더 기준으로 실행해 결과가 `week01/out/` 에 생긴다(`jupyter nbconvert --execute` 는 notebooks/ 에서 실행되어 경로가 어긋나므로 쓰지 않는다).

## 체크리스트
- [ ] `claude --version` 이 출력되고 `conda activate mdai` 이 된다
- [ ] `out/setup_report.json` 의 `"ok": true`
- [ ] `out/papers_by_year.png` 가 만들어졌다
- [ ] 퀴즈 5문항 (`quiz.md`) 을 풀고 해설을 읽었다 · 주차 평가문항 10문항은 따로 있다 (덱 슬라이드 53 · 61)
- [ ] (W01 끝) 설치 지시 I-5 전체 점검 → 저장소 맨 위 `out/I-5_result.md`
- [ ] 다음 주 준비: GitHub 계정 · Zotero · Obsidian 은 W02 에서 설치 지시 I-3 · I-4

## 못 끝냈다면
- P1-1 표가 없으면 W02 P2-1 의 기본 예시(`week02/prompts.md` 의 [ ] 안 주제)로 진행하고, 내 표는 나중에 채운다.
- 환경 점검(P1-2)은 기준 파일로 대신할 수 없다. `expected_output/setup_report.json` 은 비교용이다. W02 를 시작하기 전에 설치 지시 I-6(`../docs/install_prompts.md` · 덱 슬라이드 58)으로 원인을 찾고 P1-2 를 다시 실행해 `"ok": true` 를 만든다(W02 README 준비물과 같은 조건).

## 폴더
```
week01/
  README.md                     이 문서
  prompts.md                    Claude Code 지시 원문 (P1-1 · P1-2 · 덱 슬라이드 23 · 59 지시 상자와 같음)
  slides/W01_과정개요.html       덱 (슬라이드 62개 · 파일 하나 · 글꼴 · 스타일 내장)
  notebooks/00_setup_check.ipynb  환경 점검 (10분)
  live/combination_space.ipynb    덱 슬라이드 9 와 같은 계산
  scripts/setup_check.py          노트북과 같은 일을 하는 스크립트
  data/asphalt_ml_101.csv         공개 데이터 · 아스팔트 × 기계학습 논문 101편 서지 (22 KB)
  expected_output/setup_report.json  정답 산출물 (+ papers_by_year.png)
  quiz.md                         5문항 + 해설 (스스로 점검용)
  docs/덱에서_옮긴_내용.md        덱 밖으로 옮긴 슬라이드의 원문
  out/                            내 실행 결과 (P1-1 · P1-2)
```
