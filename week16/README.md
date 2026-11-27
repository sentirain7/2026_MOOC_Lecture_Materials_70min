# week16 · 자율 탐색 파이프라인과 검증: 큐레이션 · 파레토 · EHVI · 에이전트 · MD ↔ 실측 · 최종 프로젝트 (모듈 M5 · 다음 = W17 MD 워크플로우 조립 · W18 폐루프 통합)

| 항목 | 내용 |
|---|---|
| 덱 | `slides/W16_자율탐색파이프라인과검증.html` (v3 · 70분판 56장 · 5차시 · 16-1 큐레이션 / 16-2 다목적 최적화 / 16-3 제약 · 배치 · 예산 / 16-4 에이전트 · 자동 루프 / 16-5 검증 · 최종 프로젝트) · 이전 54분판 = 27장 · 4차시(16-1 큐레이션 / 16-2 다목적 최적화 / 16-3 에이전트 · 자동 루프 / 16-4 검증 · 최종 프로젝트) |
| 학습목표 | ① 역설계 문제를 4칸(설계 변수 · 목표 · 제약 · 방향)으로 적고, MD 결과 표를 지우지 않고 큐레이션한다(672 → 612 · 이유 기록) ② 파레토 전선 · 초부피(HV)로 두 목표의 교환 관계를 보고, EHVI 로 다음 계산 3개를 골라 무작위와 비교한다 ③ 에이전트 루프의 역할 분리 · 사람 승인 · 정지 규칙 3종을 내 프로젝트 숫자로 적는다 ④ MD 를 실측과 대조할 때 크기와 부호(밀도) · 방향(Tg) · 시간축(강성)을 구분하고, 최종 프로젝트 폴더를 점검한다 |
| 선수 지식 | W05 오차 · W09 물성 표 · W13 ~ W15 대리모델 · 불확실성 · 획득함수 |
| 소요 시간 | 덱 88분(차시 16-1 19.0 · 16-2 16.6 · 16-3 17.6 · 16-4 16.7 · 16-5 18.1분 · 만들어 보기 3장 포함 · 11 · 33 · 54장 · 2026-11-27 용어 설명 · 이론 단락 보강으로 70 → 88분) + 실습 25분(CPU · 실행 시간: 노트북 01 약 22 s · 02 약 4 s · 그중 `ehvi_select.py` 약 17 s · 2026-11-26 격리 mdai 측정) · 54분판 기준은 강의 50분(+ 확인 5분) + 실습 25분 |
| 새 용어 (5) | 파레토 전선(Pareto front) · 초부피(hypervolume · HV) · EHVI(expected hypervolume improvement) · 사용성 게이트(desirability gate) · 삼각 대조(triangulation) → `docs/glossary_w16.md` |

## 실습 기본 순서 (처음부터 제출까지)
0. **준비물**
   - 환경 `mdai`(scikit-learn · numpy · matplotlib 포함 · `../environment.yml`) · Claude Code · 설치 · 조작 = `../docs/claude_code_quickstart.md`
   - 이전 주차 산출물(덱 2장 「지난 주차에서」): W09 결과 표 `../week09/out/results.csv`(P16-1 ④ 의 [ ] 칸 · 없으면 `../week09/expected_output/results.csv`) · W15 획득함수(P15-3) · 보정 배율(P15-2) 결과는 17 · 47장 설명의 연결이며 이번 실습 명령의 입력은 아니다.
   - 이번 주 입력은 모두 `data/`(코어 672행 · 특징 614행 · 밀도 짝 28점 · Tg 8쌍 · Δ)에 있다 · 이전 주차를 못 끝냈어도 진행된다.
   - 내 주제 한 줄(P16-2 ④ · P16-3 ③ 의 [ ] 칸) · 없으면 지시의 기본값을 그대로 쓴다.
1. **폴더 열기**: 터미널 → `conda activate mdai` → `cd 2026_MOOC_Lecture_Materials_70min/week16` → `claude`. 강좌 규칙 `../CLAUDE.md` 가 자동 적용된다.
2. **지시 붙여 넣기**: 덱 「만들어 보기」 장의 지시 상자(= `prompts.md` 같은 번호)를 붙여 넣고 [ ] 안만 바꾼다. 지시 1개 = 대화 1개(바뀌면 `/clear`). 사용법 = `../docs/prompt_setup.md`(W01 54장).
   | 순서 | 덱 장 | 지시 | Claude Code 가 실행하는 것 | 결과 (`out/`) |
   |---|---|---|---|---|
   | ① | 11장 (16-1) | P16-1 깔때기 단계표 · 큐레이션 보고 | `python3 scripts/curate.py data/core672.csv --out out/curation.json --csv out/curated612.csv` | `curation.json` · `curated612.csv` · `P16-1_result.md` |
   | ② | 13 · 17장 근거 | 노트북 01 「@notebooks/01_curate_pareto.ipynb 를 실행하고 결과를 요약해」 | `python ../run_nb.py notebooks/01_curate_pareto.ipynb`(curate → pareto → ehvi_select) | `curation.json` · `curated612.csv` · `pareto.json` · `ehvi.json` |
   | ③ | 33장 (16-3) | P16-2 추천 3건 보고서 | `python3 scripts/ehvi_select.py data/features614.csv out/curated612.csv --obs 400 --batch 3 --out out/ehvi.json`(약 17 s · 수렴 경고 5건은 오류 아님) | `ehvi.json` · `P16-2_result.md` |
   | ④ | 48 · 51 · 55장 근거 | 노트북 02 「@notebooks/02_validate_submit.ipynb 를 실행하고 결과를 요약해」 | `python ../run_nb.py notebooks/02_validate_submit.ipynb`(md_vs_exp → 예시 폴더를 `out/my_project` 로 복사 → final_project_check) | `md_vs_exp.json` · `my_project/` · `checklist.json` |
   | ⑤ | 54장 (16-5) | P16-3 보완 목록 · 발표 10장 계획 | `python3 scripts/final_project_check.py out/my_project --out out/checklist.json`(폴더가 없으면 예시 폴더 복사를 먼저 제안) | `checklist.json` · `P16-3_result.md` |
3. **승인**: 명령 실행 · 파일 저장 승인 창에서 명령 줄(입력 파일 · `--obs` · `--batch` · `--ref` 값)을 읽고 승인한다. 사람이 정하는 지점 = 제외 규칙 변경(P16-1 ④ 는 제안만) · 예시 폴더 복사(P16-3) · 내 제출 폴더 수정(덱 39장 승인 지점 4). `data/` · `scripts/` 를 고치자는 요청은 거절한다.
4. **결과 위치**: 모두 `out/` 에 남는다(새로 받은 저장소에는 `out/` 이 없고, 스크립트가 처음 실행 때 만든다) · 대화는 `claude -c` 로 이어서. 노트북은 출력이 노트북 파일에 저장된다(주차 폴더 기준 경로).
5. **기준 결과와 비교** (`expected_output/` · 상세 = `expected_output/README.md`)
   - `out/curation.json` · `curated612.csv` · `pareto.json` · `md_vs_exp.json` = 같은 이름 기준 파일과 바이트까지 같아야 한다(672 → 614 → 612 · 전선 6점 · HV 871.28 · 밀도 중앙 2.33 % · 26 / 28 낮음).
   - `out/ehvi.json` = 추천 3건 · μ · σ · 실제값 · HV 865.06 → 871.28(+6.22) · 무작위 +0.09 · 1.5 % · 홀드아웃 RMSE 가 같으면 일치. 거의 쓰이지 않는 특징의 길이척도 문자열과 비추천 후보 몇 개의 예측 평균 셋째 자리(±0.001)는 환경(파이썬 · scikit-learn 판)에 따라 다를 수 있다.
   - `out/checklist.json` = 요건 100 / 100 · 슬라이드 0장 ✗ 이면 일치(`project` 경로 이름만 `out/my_project` ↔ `out/example_project` 로 다름).
6. **제출** (덱 56장 01): `out/curation.json` · `out/ehvi.json` · `out/checklist.json` · `out/P16-1_result.md` ~ `P16-3_result.md`. 최종 프로젝트 폴더 `out/my_project/`(형식 = `docs/final_project.md`)는 W18 뒤 제출한다(덱 56장 02 · W01 53장).

## Claude Code 지시 (덱 「만들어 보기」 장)
`prompts.md` · P16-1 curation.json → 단계표 · 큐레이션 보고(11장) · P16-2 ehvi.json → 추천 3건 보고서(33장) · P16-3 checklist.json → 보완 목록 · 발표 10장 계획(54장). 결과 = `out/P16-n_result.md`. 사용 환경 = `../docs/prompt_setup.md`.

## 실습 순서 (기본 = 내 컴퓨터 · mdai · Claude Code · `../docs/claude_code_quickstart.md`)
0. **시작** 터미널 → `conda activate mdai` → `cd 2026_MOOC_Lecture_Materials_70min/week16` → `claude` · 덱 지시 P16-1 ~ P16-3 을 붙여 넣으면 Claude Code 가 아래 스크립트를 실행 · 승인 창에서 명령 확인 후 승인
1. **01** `notebooks/01_curate_pareto.ipynb` · curate → pareto → ehvi_select (`out/curation.json` · `pareto.json` · `ehvi.json`)
2. **02** `notebooks/02_validate_submit.ipynb` · md_vs_exp → final_project_check (`out/md_vs_exp.json` · `checklist.json`)
3. **제출** 이번 주 = `out/curation.json` · `ehvi.json` · `checklist.json` · P16-1 ~ P16-3 결과(덱 56장 01) · 최종 프로젝트 = `out/my_project/`(형식 = `docs/final_project.md` · W18 뒤) · 내 파이프라인을 Claude Code 로 돌리는 방법(프로젝트 규칙 `CLAUDE.md` · `claude -p` 한 번 실행 · 승인 지점) = `docs/final_project.md` 「Claude Code 로 내 파이프라인 돌리기」
4. **바꿔 보기** `pareto.py --ref 3.0,350`(덱 13장 애니 ③ · HV 180.97) · `ehvi_select.py --obs 300 --batch 5`(출력 줄의 「after 3 EHVI picks」 · 「random 3」 은 고정 문구 · 실제 배치 · 무작위 비교 수 = `--batch` 값) · 덱 19장 가중치 슬라이더(같은 612점)

직접 실행할 때는 week16 폴더에서(mdai · Claude Code 안에서는 명령 앞에 `!`):
```bash
python3 scripts/curate.py data/core672.csv --fixed data/features614.csv --out out/curation.json --csv out/curated612.csv
python3 scripts/pareto.py out/curated612.csv --ref 1.0,250 --out out/pareto.json
python3 scripts/ehvi_select.py data/features614.csv out/curated612.csv --obs 400 --batch 3 --out out/ehvi.json
python3 scripts/md_vs_exp.py data/density_match28.csv data/tg_pairs8.csv --delta data/an116_exp_unified.json --out out/md_vs_exp.json
cp -rn expected_output/example_project out/my_project   # 내 폴더가 없을 때만 · 없으면 아래 점검이 0 / 100
python3 scripts/final_project_check.py out/my_project --out out/checklist.json
python3 scripts/export_deck_data.py out --out out/w16_deck_data.json   # 덱이 읽는 묶음(새 값 없음)
```
선택 경로: Claude Code 를 쓸 수 없으면 노트북 첫 셀(Colab 에서 저장소 받기)과 `../docs/colab_quickstart.md` · 채팅형 지시 사용법 `../docs/prompt_setup.md` §5.
노트북 전체 실행(출력이 노트북에 저장 · 그림 확인용): week16 폴더에서 `python ../run_nb.py notebooks/01_curate_pareto.ipynb notebooks/02_validate_submit.ipynb` · Claude Code 에는 「`@notebooks/…ipynb` 를 실행하고 결과를 요약해」. `jupyter nbconvert --execute` 는 notebooks/ 에서 실행되어 경로가 어긋나므로 쓰지 않는다. 노트북 첫 셀(저장소 받기 · pip 설치)은 Colab 용 · 로컬 mdai 에는 패키지가 이미 있음.
노트북 안 「덱 NN장」 표기는 70분판 장 번호다(2026-11-26 정리 · 노트북 01 = 6 · 11 · 13 · 14 · 17 · 20 · 33장 · 02 = 48 · 51 · 54 · 55장). 노트북 02 의 밀도 그림 앞 셀은 강좌 공통 한글 글꼴 도우미(`../kfont.py`)를 불러 한글 축 이름이 글꼴 없는 환경에서도 보이게 한다.

## 스크립트
| 파일 | 역할 | 산출 |
|---|---|---|
| `scripts/curate.py` | 코어 672행 → 물리 게이트(0.1~50 GPa · CED ≥ 0 · 표시만) → 점도(전단) 실행의 K · CED 제외 → 노화 라벨 복원 · K 재백필 수 대조(COMID 정리 스냅샷과 비교 · 재계산 안 함) → 중복 조건 → 두 목표 완비 | `curation.json` · `curated612.csv` |
| `scripts/pareto.py` | 두 목표 최대화 전선 · HV(참조점 1.0 GPa · 250 MJ/m³) · 참조점 (3, 350) HV · 고정 난수 7 순서로 하나씩 넣은 회차별 HV | `pareto.json` |
| `scripts/ehvi_select.py` | 관측 400 / 후보 212 · 목표별 GP(상수 × RBF ARD 12 + 백색 잡음) · 몬테카를로 EHVI 512 · 가상 관측 배치 3 · 실제값 공개 · 무작위 3개 200회 비교 | `ehvi.json` |
| `scripts/md_vs_exp.py` | 밀도 짝 28점(크기 · 부호 · 온도별) · Tg 실험–MD 8쌍(방향) · 마스터커브 Δ | `md_vs_exp.json` |
| `scripts/final_project_check.py` | 제출 폴더의 파일 · 필드 → 평가 5항목 요건 체크리스트 | `checklist.json` |
| `scripts/export_deck_data.py` | 위 JSON 5개 → 덱 데이터 1개 | `w16_deck_data.json` |

## 이번 주 실행값 (`expected_output/` · 2026-11-08 · mdai Python 3.11 · scikit-learn · 재실행 일치 확인 · 2026-11-26 격리 mdai Python 3.12 · scikit-learn 1.9.1 재실행 = 아래 값 모두 같음)
| 단계 | 값 |
|---|---|
| 큐레이션 | 672 → 표시 56(K > 50 GPa 50 · CED < 0 48) → 점도 실행 58 제외 614 → 노화 재라벨 182 · K 재백필 36 → 중복 0 → 완비 612(결측 2) |
| 파레토 | 612점 · 전선 6점 · HV 871.28 · 참조점 (3, 350) HV 180.97 |
| EHVI | GP 홀드아웃 RMSE K 0.415 GPa · CED 6.4 · HV 865.06 → 871.28(+6.22) · 무작위 3개 평균 +0.09 · 무작위 ≥ EHVI 1.5 % · 추천 3건 모두 SiO₂ |
| 대조 | 밀도 28점 중앙 |상대오차| 2.33 % · MAE 0.033 g/cm³ · 26점 MD 낮음 · Tg 차이 11.1 ~ 65.5 K · Δ 4.72 ± 0.39 decade |
| 점검 | 예시 폴더 요건 100 / 100 · 슬라이드 0장(✗ · 형식 요건) |

GP 학습 때 sklearn ConvergenceWarning(길이척도 상한) 5건이 나온다 · 해당 특징이 거의 쓰이지 않는다는 뜻이며 `example_project/limits.md` 의 한계 1로 기록했다.

## W17 · W18 과의 연결 (2026-11-14 · 18주 과정)
- 덱 표기: 이번 주 데이터(612건 · 672행)와 연구 플랫폼 문서 · 정책 출처 = **참고 사례 데이터 · 참고 사례(연구 플랫폼 결과)** · 숫자 그대로.
- 이번 주 EHVI 는 이미 계산된 값 안에서 고르고 실제값을 공개한다(덱 17장 · 47장 사후 대조). 추천 3건(바인더 · 첨가제 · 노화 · 온도 조건)을 MD 로 다시 계산하지는 않는다.
- **고른 후보 → MD 계산 → 다시 학습** 순환은 W18 폐루프(`../loop/`)에서 MD 워크플로우(`../mdworkflow/`)로 실제로 돈다(덱 12장 · 56장 05). 다만 W18 이 계산하는 후보는 W18 의 문제(문헌 표적 2개 · 평균 분자 후보 168 · MD 12회 · W18 덱 1 · 12장)이고, W16 추천 3건은 W18 의 입력이 아니다.
- 덱 48장 그림 오른쪽 「힘장 점검」 칸 = 강좌 MD 워크플로우의 힘장 점검(톨루엔 · n-데칸 MD ↔ NIST: 밀도 +1 % 안 · CED 방향족 +6 % · 포화 +21 % · 출처 `../mdworkflow/README.md`). 연구 플랫폼 MD 는 밀도를 낮게, 강좌 GAFF2 단분자 액체는 높게 낸다 → 치우침의 부호는 계와 힘장마다 따로 확인.
- 최종 프로젝트는 W18 폐루프 결과(`loop_results.csv` · `state.json` · 볼트 노트)를 쓴다 → `docs/final_project.md` 「W18 폐루프 결과 사용」.

## 숫자의 출처
- MD 계산값: COMID `comid_core672_dataset.csv`(672행) · `final_feature_dataset`(614행 · 재라벨 · 재백필 완료 스냅샷) · 함량확장 재실행 전 값.
- 측정값: 밀도 실측 28점 = 문헌 12편(원본 13주차 #25) · Tg 8쌍 = jclepro.2023.139092(같은 논문의 DSC · MD · 문헌값) · Δ = COMID AN116(S64-22 DSR · BBR ↔ AAA-1 G(t) 387점).
- 원본 덱 인용값(새로 계산하지 않음): 운영 실적 3,800건 · GPU 6 · 동시 36 · 6차원 가중치(13주차 #14 · #15) · 세 처방 · 밀도 창 0.93~1.10(13주차 #20 · #21) · 정지 규칙 5 · 60 · SE × 1.0 · 2회(10주차 보충B #25) · 평가 배점 · 발표 10장(13주차 보충A #23 · #24).
- 덱에 싣지 못한 원본 장(플랫폼 운영 · 스키마 · 비용 인지 · 레올로지 상세 · 특징 재정련 등 45장) = `docs/original_preserved.md`(매핑 112행 대응표 + 원문 · 「새 덱」 열 = 54분판 장 번호 · 70분판 대응표 = 그 문서 머리).
- 덱에서 옮긴 식 · 설계 세부(EHVI 기대값 식 · 가중합 점수 · 운영 구조 가중치) = `docs/pipeline_notes.md`(2026-11-14 · 규칙 16).
- 예시 제출 폴더 `expected_output/example_project/` = 이번 주 실행 결과를 제출 형식으로 옮긴 견본(새 값 없음).
