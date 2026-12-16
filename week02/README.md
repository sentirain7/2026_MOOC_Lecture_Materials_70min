# week02 · 계산 환경과 문헌 도구 (도구 주차)

| 항목 | 내용 |
|---|---|
| 덱 | `slides/W02_계산환경과문헌도구.html` (슬라이드 60개 · 5차시) |
| 학습목표 | ① Claude Code 를 설치 · 로그인하고 주차 폴더에서 노트북 실행을 지시 · 승인한 뒤 `out/` 과 `expected_output/` 을 비교한다 (권한 모드 · CLAUDE.md · `!` · `@` · Esc · `/clear`) ② 셸 명령 6개(pwd · ls · cd · mkdir · cp · python3)를 쓴다 ③ Python 5요소(변수 · 리스트 · 반복 · 함수 · import)로 짧은 스크립트를 읽는다 ④ 저장소를 clone · pull 하고 주차 폴더 순서(README → notebooks → out → expected_output)를 따른다 ⑤ 불리언 검색식을 짜고 DOI 정규화로 중복을 제거한다 ⑥ Zotero 인용키와 Obsidian 위키링크의 역할을 안다 |
| 선수 지식 | W01 실습 완료 (mdai 환경 · `setup_report.json` ok) |
| 소요 시간 | 실습 20분 (+ 선택 10분) |
| 새 용어 (12) | 덱 슬라이드 11: 저장소 · 불리언 검색식 · 인용키 · 위키링크 · 셸 · Claude Code(CLAUDE.md · 권한 승인) / 덱 슬라이드 58: 체계적 문헌고찰 · 눈덩이 추적 · 서지 메타데이터 · 오픈 액세스 · 상대 경로 · 커밋 → `../GLOSSARY.md` |
| 준비물 | Claude 유료 요금제(Pro 이상) 또는 Console(API) 계정 · conda `mdai` · Zotero · Obsidian(설치 지시 I-3 · I-4 = `../docs/install_prompts.md`) · GitHub 계정 |

## 실습 순서 (처음부터 끝까지 이 차례대로)

### 1. 준비물 확인
- **환경** conda `mdai` · W01 P1-2 결과 `../week01/out/setup_report.json` 이 ok 인지 확인 (없으면 W01 덱 슬라이드 59 P1-2 부터)
- **이전 주차 산출물** W01 P1-1 조성 변수 · 표적 물성 표 `../week01/out/P1-1_result.md` → P2-1 의 블록(재료 · 물성)에 씀 (덱 슬라이드 2)
- **처음 1회 설치** Claude Code 설치 → `claude --version` · `claude doctor` → `git clone https://github.com/sentirain7/2026_MOOC_Lecture_Materials_70min.git` → `conda env create -f environment.yml` (설치 명령 · 요구 사양: `../docs/claude_code_quickstart.md` §1 · §2) · Zotero · Obsidian 은 P2-3 · 선택 실습 전에 설치 지시 I-3 · I-4

### 2. 폴더 열기 (매번 · 덱 슬라이드 14 · 22)
터미널 → `conda activate mdai` → `cd 2026_MOOC_Lecture_Materials_70min/week02` → `claude` (처음이면 로그인). 위 폴더의 강좌 규칙 `../CLAUDE.md` 가 자동으로 읽힌다(덱 슬라이드 17 · 18).

### 3. 지시 붙여 넣기 (덱 지시 상자 「복사」 또는 `prompts.md`)
[ ] 안만 바꾼다 · 지시 1개 = 대화 1개(주제가 바뀌면 `/clear`) · 사용법 = `../docs/prompt_setup.md`.

| 차례 | 지시 | 덱 장 | 쓰는 파일 | 결과 위치 |
|---|---|---|---|---|
| ① | **P2-1** 내 주제의 검색식 (블록 4 · 두 DB 문법) | 슬라이드 12 | (실행 코드 없음 · W01 P1-1 표) | `out/P2-1_result.md` → 덱 슬라이드 38 조립기에서 블록 구조 재현 |
| ② | 연습(번호 없음) 「`@notebooks/01_colab_shell_python.ipynb` 를 실행하고 결과를 요약해」 · 셸 명령 6개 · Python 5요소 · CSV 267행 (10분) | 슬라이드 25 | `notebooks/01_colab_shell_python.ipynb` | 노트북 출력 · `out/copy_test.csv` |
| ③ | **P2-2** 노트북 실행 · 오류 조치 · `norm_doi()` → 서지 파일 2개 합치기(534행) → 중복 제거 → 267편 (10분) | 슬라이드 22 | `notebooks/02_dedup_doi.ipynb` (`scripts/norm_doi.py` 와 같은 계산) | `out/dedup_report.json` · `out/P2-2_result.md` |
| ④ | 바꿔 보기 「첫 셀 `YEAR_MIN` 을 2023 으로 바꿔 다시 실행」 | 슬라이드 23 | 같은 노트북 | `out/dedup_report.json` (unique 177) · 끝나면 2021 로 되돌려 다시 실행 |
| ⑤ | **P2-3** DOI + 초록 → 논문 노트 1장 → 강좌 볼트 (loop_role: none) | 슬라이드 59 | `../loop/vault/templates/논문노트.md` · `data/P2-3_papers.csv`(대상 논문 10편 · 초록은 논문 페이지에서 확보) · `../loop/scripts/lit_extract.py` | `../loop/vault/papers/<citekey>.md` · `out/P2-3_result.md` |

Zotero · Obsidian = 폐루프 ① 문헌 단계 (`docs/zotero_obsidian_loop.md` · 덱 슬라이드 55 · 56). 설명서: `../docs/claude_code_quickstart.md` · `../docs/git_quickstart.md` · `../docs/prompt_setup.md` (Colab 을 쓸 때만: `../docs/colab_quickstart.md`).

### 4. 승인 (덱 슬라이드 15 · 16)
- 승인 창에서 무엇을 실행 · 어느 경로 · 되돌릴 수 있나를 읽고 승인한다. 기본 모드에서는 명령 실행 · 파일 수정마다 승인 창이 뜬다.
- 노트북: `python ../run_nb.py notebooks/<이름>.ipynb` 인지 확인 · P2-3: `../loop/vault/papers/<citekey>.md` 쓰기 · `python ../loop/scripts/lit_extract.py` 인지 확인
- 오류가 나면 Claude Code 가 원인 · 조치 표를 먼저 보고한다 → 조치도 승인한 뒤에만 실행된다(P2-2).

### 5. 결과 위치
- `out/`: `P2-1_result.md` · `dedup_report.json` · `P2-2_result.md` · `P2-3_result.md` (노트북 01 의 복사 연습 `copy_test.csv`)
- 강좌 볼트: `../loop/vault/papers/<citekey>.md` (P2-3 노트) · `lit_extract.py` 기록 = `../loop/ws/avg_molecule_2target/lit_values.csv` · `lit_targets.json`

### 6. 기준 결과와 비교
| 결과 | 기준 | 판정 |
|---|---|---|
| `out/dedup_report.json` | `expected_output/dedup_report.json` · records 534 · unique_raw 267 · unique 267 · duplicates 267 · missing_doi 0 | 숫자 완전 일치(입력 · 규칙이 고정이라 차이 없음) |
| 바꿔 보기 YEAR_MIN 2023 | 덱 슬라이드 23 · records 354 · unique 177 | unique 177 일치 · 기준 파일 없음 |
| P2-3 `lit_extract.py` | 표적 밀도 1.018 g/cm³ · CED 354.2 MJ/m³ (새 노트 loop_role: none) | 두 값 그대로 |
| P2-1 · P2-3 결과 `.md` | 덱 슬라이드 12 · 59 아래 확인 2개 | 블록 사이 AND · 블록 안 OR 2개 이상 · 기록 표 5칸 / 모든 값에 조건 · 근거 또는 「미기재」 |

### 7. 제출
- `out/dedup_report.json` 1개 + 논문 노트 1장 `../loop/vault/papers/<citekey>.md` (W01 덱 슬라이드 50 주차별 제출 파일)
- 선택: Zotero 「식별자로 항목 추가」에 `data/md_corpus_267.csv` 의 DOI 10개 붙여넣기 → Better BibTeX 인용키 확인 · `live/cooccurrence.ipynb` 로 덱 슬라이드 50 지도 재현

직접 실행(터미널 · week02 폴더): `python ../run_nb.py notebooks/02_dedup_doi.ipynb` 또는 스크립트만 `python3 scripts/norm_doi.py data/md_corpus_267.csv data/md_asphalt_literature_2021_2026.csv`. Claude Code 안에서는 앞에 `!` 를 붙인다.

## 체크리스트
- [ ] `claude --version` 이 버전을 보여 주고, week02 에서 `claude` 가 열린다
- [ ] Claude Code 안에서 `!ls data` 가 CSV 파일을 보여 준다
- [ ] `out/dedup_report.json` 의 `unique = 267`, `duplicates = 267`
- [ ] P2-3 노트 1장 저장 · `lit_extract.py` 표적 1.018 · 354.2 그대로
- [ ] 퀴즈 5문항 (`quiz.md`)
- [ ] (선택) Zotero 라이브러리에 항목 10개 · 인용키 표시

## 못 끝냈다면
`expected_output/dedup_report.json` 을 `out/` 에 복사하고 W03 으로 간다. W03 은 이 파일을 읽지 않는다. P3-1 의 [물성 3개] 칸은 P2-3 논문 노트 · 수치 추출 표(덱 슬라이드 54)에서 가져오고, 없으면 P3-1 의 기본 예시로 진행한다. W03 노트북도 같은 3단계(`week03` 에서 `claude` → 실행 지시 → 승인)로 실행된다.

## 폴더
```
week02/
  README.md
  prompts.md                               P2-1 ~ P2-3 지시 원문 (덱 슬라이드 12 · 22 · 59 지시 상자와 같음)
  slides/W02_계산환경과문헌도구.html
  notebooks/01_colab_shell_python.ipynb   02_dedup_doi.ipynb
  live/cooccurrence.ipynb                  덱 슬라이드 50 과 같은 계산 (주제 동시출현)
  live/query_builder.ipynb                 덱 슬라이드 38 조립기와 같은 규칙 (공개 267편 태그)
  scripts/norm_doi.py                      노트북 02 와 같은 계산
  data/md_corpus_267.csv  P2-3_papers.csv  md_asphalt_literature_2021_2026.csv  md_construction_literature_2021_2026.csv  comid_unified_bibliography.csv
  docs/literature_map.md                   문헌맵 · 기관 분포 · 공백 분석 · 노벨티 판정 (원본 11주차 #9 · #11 · #12 · #13 · #18)
  docs/scraping_and_extraction.md          자동 수집 · 코퍼스 색인 · 전문 확보 · LLM 추출 · 후보 등록 (원본 11주차 #20 · #22 ~ #27)
  docs/obsidian_template.md                논문 노트 템플릿 (W02 판 · 폐루프 판 = ../loop/vault/templates/논문노트.md)
  docs/zotero_obsidian_loop.md             폐루프 ① 문헌: Zotero → library.bib → 볼트 → 표적 2개 · 덱 슬라이드 55 · 56 · 59 보충 (이전 덱 슬라이드 24 ~ 26 에서 옮긴 내용)
  docs/덱에서_옮긴_내용.md                  지금 덱으로 바꾸며 덱 화면에서 빠진 문장 · 노트 원문
  out/                                     내 결과 (P2-n_result.md · dedup_report.json)
  expected_output/dedup_report.json
  quiz.md
```
