# week07 · Python 으로 MD 자동화 (모듈 M2 · 도구 주차)

| 항목 | 내용 |
|---|---|
| 덱 | `slides/W07_Python으로MD자동화.html` (v3 · 60장 · 84.9분 · 5차시: 7-1 표 → 입력 · 7-2 Python 에서 LAMMPS 실행 · 7-3 실패 감지 · 로그 파싱 · 결과 표 · 7-4 자기교정 · 7-5 재현성 · 확장 · 검토) · 54분판에서 뺀 장 = `docs/덱에서_옮긴_내용.md` |
| 학습목표 | ① 매개변수 표 + 템플릿에서 입력 파일 세트를 생성한다 ② 반복 실행의 실패를 로그 규칙 4개로 감지하고 재시도 1회를 자동화한다 ③ 로그의 thermo 블록을 표로 바꾸고 요약한다 ④ 생성기에 규칙을 더할 때의 상한 · 결정론적 실패를 구분한다 |
| 선수 지식 | W02 셸 명령 6개(W02 덱 25장) · 저장소 순서 · W06 in · data 파일 (toluene_box.data · in.toluene 이름만) |
| 소요 시간 | 강의 85분(84.9분 · 5차시 19.0 · 16.1 · 17.5 · 16.3 · 16.0) + 실습 15분 |
| 새 용어 (11) | 템플릿 · 자리표시 · 매개변수 표 · 배치 실행 · 입력 해시(덱 11장) · 하위 프로세스 · 종료 코드 · 작업 큐 · 멱등성 · 정규식 · 결정론적 실패(덱 50장) → `../GLOSSARY.md` |
| 도구 주차 | 새 물리 없음 · 다음 주차(W08 다층 구조 · W09~ 물성)에서 쓰는 생성 · 실행 · 파싱만 |

## 만들어 보기 · Claude Code 지시 (덱 12 · 36 · 48장 · `prompts.md`)
- **P7-1** (덱 12장 · 차시 7-1) 매개변수 표에 열 추가 → `out/P7-1_result.md`
- **P7-2** (덱 36장 · 차시 7-3) 7회 실행 · 실패 로그에서 원인 · 조치 → `out/P7-2_result.md`
- **P7-3** (덱 48장 · 차시 7-4) 생성기에 규칙 추가(시드 변경 재시도) → `out/P7-3_result.md`
- 차시 7-2 · 7-5 에는 만들어 보기가 없다(개념 · 검토 차시).

## 실습 순서 (Claude Code · `../docs/claude_code_quickstart.md` · W01 54장)
0. **준비물**: conda 환경 `mdai`(Python 3.12 · LAMMPS 22 Jul 2025 `lmp` 포함 · `../environment.yml`). 이전 주차 산출물은 필요 없다 — 입력은 이 폴더의 `data/params.csv` · `data/in.lj.template` 2개뿐이다(W06 은 선수 지식: in 파일 · `lmp` 한 줄 · 로그 읽기).
1. **폴더 열기**: 터미널 → `conda activate mdai` → `cd week07` → `claude`.
2. **지시 붙여 넣기**: `prompts.md` 의 지시를 차례로 붙여 넣는다 — P7-1(덱 12장) → P7-2(덱 36장) → P7-3(덱 48장). [ ] 안만 바꾼다. 그림까지 만들려면 「`@notebooks/01_automation.ipynb` 를 실행하고 결과를 요약해」(= `python ../run_nb.py notebooks/01_automation.ipynb` · 강좌 실행기 · 스크립트 3개를 차례로 부르고 그림 1장 추가).
3. **승인**: 승인 창의 명령을 읽고 승인한다 — P7-1 = `python3 scripts/render_inputs.py`(표 6줄 → in 6개) · P7-2 = `python3 scripts/run_batch.py --lmp lmp`(7회 실행 · 1건 재시도) → `python3 scripts/parse_log.py`(CSV 7 + summary.json) · P7-3 = 실행 없음(`@scripts/run_batch.py` 읽기만). 결과 파일 `out/P7-n_result.md` 저장도 승인한다. `scripts/` · `data/` 를 고치겠다는 창은 거절한다. 전체 실행 약 4초(스크립트) · 약 8초(노트북) · 2026-11-26 격리 mdai 실측.
4. **결과 위치** (`out/`):
   - `out/inputs/` = `in.T08_s11` … `in.T12_s22` 6개 + `manifest.json`(해시 6자리)
   - `out/runs/` = `<run_id>/log.lammps` 6개 + `T12_s22/retry/log.lammps` · `T12_s22/in.T12_s22.retry`(Δt 절반 입력) · `status.csv` · (성공한 실행 폴더의 `final_<run_id>.data` = 템플릿 마지막 줄 write_data 산출물 · 실패한 시도 1 폴더에는 없고 `T12_s22/retry/` 에 있음 · `expected_output/` 에는 넣지 않음)
   - `out/thermo/` = `<run_id>.csv` 7개 + `summary.json` · (노트북) `temperature_6runs.png`
   - `out/P7-1_result.md` · `P7-2_result.md` · `P7-3_result.md`
5. **기준 결과와 비교** (`expected_output/` 같은 경로): `manifest.json` 해시 6개 = 글자까지 같음 · `status.csv` 의 run_id · attempt · dt · status 4열 = 같음(`ok` 6 · `lost_atoms` 1 · 재시도 Δt 0.015 → `ok`) · `wall_s` 열은 컴퓨터마다 달라 비교하지 않는다 · `summary.json` 의 `temp_mean` 이 목표 T ±2 % 안(같은 LAMMPS 판 · 1코어면 thermo CSV · summary.json 이 글자까지 같음).
6. **제출**: `out/inputs/manifest.json` · `out/runs/status.csv` · `out/thermo/summary.json` · `out/P7-1_result.md` ~ `P7-3_result.md`(덱 60장 산출물) · 노트북으로 돌렸으면 `out/thermo/temperature_6runs.png` 도.
7. **바꿔 보기**: `data/params.csv` 에 한 줄(예: `T13_s11,1.3,11,0.005,1000`) 추가 → 스크립트 3개 다시 실행(노트북이면 2) 부터) → 입력 7 · 실행 8행.

직접 실행할 때(터미널 · Claude Code 안에서는 앞에 `!`) week07 폴더에서:
```
python3 scripts/render_inputs.py && python3 scripts/run_batch.py --lmp lmp && python3 scripts/parse_log.py
```
대화 없이 지시 1개만 실행하고 끝내기: `claude -p "out/runs/status.csv 를 요약해"` (배치 스크립트 안에서 부를 수 있는 형태 · W16 자동화와 연결).

MD 워크플로우 연결(`../mdworkflow` · ④ run · 지시문 M-4 · 덱 27장 아래 줄): 같은 실패 규칙의 축소판. R1 = 원자 잃음 계열(Lost atoms · Bond atoms missing · Out of range atoms) → Δt 절반 · 스텝 2배(같은 물리 시간)로 1회 재실행 · R2 = 그 밖의 오류 → 멈추고 마지막 ERROR 줄 보고. 실행 기록 = `ws/runs/<id>/status.json`(attempts · rule). 이 주차 `run_batch.py` 는 실패 종류와 무관하게 1회 재시도(③ ④ 분기는 P7-3).

(선택) Colab: 노트북 0) · 1) 셀의 주석대로 저장소 clone · LAMMPS 설치 후 위에서부터 실행.

## 숫자의 출처
- 실행 결과(status · T̄ · 벽시계 초) = 이 폴더의 스크립트를 2026-11-08 에 LAMMPS 22 Jul 2025 (conda env mdai · CPU) 로 실제 실행한 값 → `expected_output/`
- 실패 감지 규칙 · Δt 절반 · 재시도 상한 · 결정론적 실패: 원본 05주차 #17 · #18 · COMID `src/orchestrator/lammps_runner.py`(ERROR 줄 추출) · `src/parsers/log_parser.py`(thermo 블록 규칙)
- 사례 2건(진공 40 → 60 Å · 실패 38 % · fix momentum 필름 높이 표): 원본 05주차 #19 · #20
- 명세 = 유일한 기준 · 입력 해시 6자리 · 멱등성: 원본 05주차 #8 · #9 · #15

## 기대 결과 (`expected_output/`)
| 파일 | 내용 |
|---|---|
| `inputs/in.*` + `manifest.json` | 입력 6개 · 해시 6자리 |
| `runs/status.csv` | 7행: ok ×5 · T12_s22 시도 1 `lost_atoms`(Δt 0.03) · 시도 2 `ok`(Δt 0.015) · 벽시계 0.11 ~ 0.54 s(컴퓨터마다 다름 · 비교 제외) |
| `runs/*/log.lammps` | 로그 7개 (실패 로그 포함) |
| `thermo/*.csv` · `summary.json` | thermo 21행 × 6 · T̄ 0.799 / 0.810 / 1.005 / 1.012 / 1.207 / 1.203 |

## 못 끝냈다면
W08 실습은 이번 주 결과 파일을 입력으로 쓰지 않는다(W08 README 준비물). 못 끝낸 지시는 `expected_output/` 과 대조해 읽고 W08 로 간다. 환경 · LAMMPS 설치는 `../environment.yml` · `../docs/claude_code_quickstart.md`.
