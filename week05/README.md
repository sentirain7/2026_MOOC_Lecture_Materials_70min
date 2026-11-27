# week05 · 앙상블 · 평형화 · 오차 (모듈 M1 · MD 기초)

| 항목 | 내용 |
|---|---|
| 덱 | `slides/W05_앙상블평형화오차.html` (v3 · 58장 · 84.5분 · 5차시 5-1 ~ 5-5) · 식 · 표 보충 = `docs/ensemble_notes.md` |
| 학습목표 | ① NVE · NVT · NPT 의 고정량과 쓰임을 말하고 실무 순서(NPT → NVT)를 설명한다 ② 조절기 4종의 요동 · 왜곡 · 용도를 구분하고 T_damp · P_damp 를 고른다 ③ 평형 판정 절차와 정량 기준 4개를 적용한다 ④ 블록 평균과 자기상관으로 표준오차 · N_eff 를 구한다 ⑤ 실패 4유형을 로그에서 판별한다 |
| 선수 지식 | 온도 정의식 · 궤적의 시간 평균 (W03) · 주기경계 (W04) |
| 소요 시간 | 강의 84.5분(덱 · 차시 19.5 · 15.9 · 13.6 · 17.8 · 17.7) + 실습 20분 |
| 새 용어 (6 + 6) | 덱 36장: 앙상블 · 조절기 · 평형화 · 표준오차 · 상관 시간 · 유효 표본 수(블록 평균 포함) → `../GLOSSARY.md` · 덱 34장: 미시상태 · 에르고딕 가설 · 확장계 · 확률적 속도 재조정 · 날아가는 얼음 조각 · 압력 텐서 |
| Claude Code 지시 | `prompts.md`: P5-1 평형 판정 · 블록 평균 스크립트(덱 46장) · P5-2 로그 실패 유형 판별 표(덱 57장) → `out/P5-n_result.md` · 사용법 `../docs/prompt_setup.md` · `../docs/claude_code_quickstart.md` |

## 실습 순서
실습 기본 정보는 아래 0 ~ 6 순서로 진행한다. 장 번호 = 70분판 덱(58장) 기준.

0. **준비물**
   - 환경: Claude Code(로그인 완료) · conda 강좌 환경 `mdai`(W01 설치 지시 I-1 · I-2 · `../docs/install_prompts.md`) · 노트북 실행기 `../run_nb.py`(W02 실습에서 사용). 이번 주 계산은 numpy · matplotlib 만 쓴다(LAMMPS 불필요).
   - 이전 주차 산출물
     - W03 온도 시계열 → P5-1 입력. 내 파일 = `../week03/out/lj_energy.csv`(W03 제출 파일 · Δt 1 fs · 1,001행 · 251행이면 W03 노트북 02 마지막 셀이 덮어쓴 것이라 W03 README 2 의 「주의」대로 다시 만든다). 없으면 이 폴더의 `data/T_series_week03.csv`(= `week03/expected_output/lj_energy.csv` 사본 · 같은 열)를 그대로 쓴다.
     - W04 힘장 설정(P4-3 결과)은 이번 실습에서 쓰지 않는다. 덱 2장 「W04 힘장 설정 고정」 = W06 in 파일에서 그대로 쓴다는 뜻.
     - LAMMPS 로그(P5-2 판별 표용): W05 시점에는 내 로그가 없는 것이 정상이다. 아래 2 의 「로그가 없을 때」를 따른다.
1. **폴더 열기** · 터미널 → `conda activate mdai` → `cd 2026_MOOC_Lecture_Materials_70min/week05` → `claude`. 저장소 맨 위 `CLAUDE.md`(강좌 규칙)를 Claude Code 가 자동으로 읽는다.
2. **지시 붙여 넣기** · 덱 지시 상자 「복사」 또는 `prompts.md` · [ ] 안만 바꾼다 · 지시 1개 = 대화 1개(주제가 바뀌면 `/clear`)

   | 차례 | 관련 덱 장 | 지시 | Claude Code 가 하는 일 | 결과 (`out/`) |
   |---|---|---|---|---|
   | ① | 37 · 41 · 44 · 45 · 46장 | P5-1 (`prompts.md` P5-1) | `python ../run_nb.py notebooks/02_equilibration_stats.ipynb`(10초) → `block_stats.json` 을 `expected_output/` 과 비교 → [@data/T_series_week03.csv] 에 같은 판정을 하는 numpy 스크립트를 `out/` 에 새로 만들어 실행 → 두 결과 차이 표 · 보고 한 줄 | `block_stats.json` · `autocorr.csv` · `equilibration_stats.png` · 새 스크립트와 그 JSON · `P5-1_result.md` |
   | ② | 11 · 16 · 20 · 53 · 54 · 57장 | P5-2 (`prompts.md` P5-2) | `python ../run_nb.py notebooks/01_thermostats.ipynb`(약 2분) → 조절기별 σ_T 를 `expected_output/` 과 비교 → 로그의 세 질문(깨진 시점 · T · E 상승 · NVE 재현) · 실패 4유형 · 조치 명령 표(제안만) | `thermostat_sigma.csv` · `T_none.csv` · `T_rescale.csv` · `T_berendsen.csv` · `T_langevin.csv` · `thermostats.png` · `P5-2_result.md` |

   - 내 W03 파일을 쓰려면 P5-1 의 [@data/T_series_week03.csv] 를 [@../week03/out/lj_energy.csv] 로 바꾼다(열 [step, T_K] 같음).
   - 로그가 없을 때: P5-2 의 [@path/to/log.lammps] 부분을 지우고 요동 표만 받는다(W06 이후 내 로그로 다시). 판별 표를 연습하려면 W06 기준 결과 로그 `@../week06/expected_output/log.toluene`(톨루엔 50분자 · 끝까지 돈 로그 · 덱 27장 압력 그림의 원본)을 지정하고 설정 대괄호를 그 로그 값으로 바꾼다(자세히 = `prompts.md` P5-2). 덱 57장 판별 표의 「step 3,200 · 온도 급상승」 줄은 형식 예시다.
   - 노트북만 먼저 보려면 「`@notebooks/01_thermostats.ipynb` 를 실행하고 결과를 요약해」 처럼 지시한다. 노트북 01: LJ 유체 64입자 · rescale · Berendsen · Langevin 각 2,000스텝 → σ_T 표(약 2분 · 격리 mdai 실측 약 5 s). 노트북 02: W03 온도 시계열 → t_eq · 블록 SE(b) · C(τ) · τ_c · N_eff(10초 · 실측 약 3 s).
   - 노트북은 Claude Code 가 week05 폴더 기준 경로로 `python ../run_nb.py notebooks/<이름>.ipynb` 로 실행한다. 출력이 노트북에 저장되어 JupyterLab 으로 그림을 확인할 수 있다.
3. **승인** · 명령 실행 · 파일 생성 전에 승인 창이 뜬다. 무엇을 실행하고 어느 경로에 쓰는지 읽고 승인한다.
   - 승인: `python ../run_nb.py notebooks/…` · `python3 scripts/md_stats.py` · `out/` 아래 새 스크립트 생성 · 실행.
   - 거절: `scripts/md_stats.py` 를 고치는 제안(P5-1 「scripts/ 는 고치지 마라」) · P5-2 의 조치 명령 실행(LAMMPS 재실행 등 · 「조치는 실행하지 말고 제안만」).
4. **결과 위치** · 모든 결과는 `week05/out/` (git 제외). 지시 결과 보고 = `out/P5-1_result.md` · `out/P5-2_result.md`.
5. **기준 결과와 비교** · Claude Code 에 「`out/` 의 csv · json 을 `expected_output/` 과 비교해」 라고 지시하거나 아래로 확인한다.
   - 같은 계산이라 `thermostat_sigma.csv` · `block_stats.json` · `autocorr.csv` 3개는 값이 같아야 한다(시드 고정 · 격리 mdai 에서 바이트 단위로 같음).
   - 판정 폭: Langevin σ_T 가 기대 30.6 K 의 ±20 % 안(29.5) · Berendsen ≈ 9 K(8.8) ≪ 기대 · rescale 0 · 블록 SE 평탄값 ≈ 2.3 K · N_eff ≈ 17(n 의 약 1/55) · τ_c 27.3 · t_eq 60.
   - P5-1 의 새 스크립트 결과는 판정 방식에 따라 조금 다를 수 있다. 차이 표에서 t_eq 이전을 버렸는지 · 블록 SE 가 평탄한 b 를 골랐는지 본다.
6. **제출** · `out/thermostat_sigma.csv` · `out/block_stats.json` · 그림 1장(`out/equilibration_stats.png` 또는 `out/thermostats.png`). P5-1 · P5-2 결과(`out/P5-n_result.md`)는 함께 보관한다(덱 58장 오늘의 산출물).

**선택** `live/ensemble_2d.ipynb`(덱 10장) · `live/berendsen_tau.ipynb`(20장) · `live/block_average.ipynb`(45장) · 덱 조작형과 같은 계산 · 실행 = 「`@live/ensemble_2d.ipynb` 를 실행하고 결과를 요약해」 → `python ../run_nb.py live/ensemble_2d.ipynb`(각 약 3 s). 노트북은 numpy 난수를 써서 덱 조작형(브라우저 난수)과 소수 자리가 다를 수 있다(예: 조절 간격 100배의 흔들림 폭 비율 = 노트북 0.136 · 덱 20장 0.116 · 둘 다 기대 0.378 미만).

노트북 없이 직접: `python3 scripts/md_stats.py` (week05 폴더에서 · numpy 만 필요) → `out/` 에 결과 파일. 노트북이 멈추면 이 명령으로 대신한다.

(선택) Colab 을 쓸 때: 노트북 첫 셀이 저장소를 clone 하고 `week05` 로 이동한다(`../docs/colab_quickstart.md`).

## 숫자의 출처
- 2D 라이브 설정(Δt 0.005 τ · r_c 2.5σ · Berendsen τ_T 0.5 τ · λ 식): 원본 03주차 덱 #25 라이브의 계산 코드 그대로
- fix nvt/npt 인수 · T_damp ≈ 100 Δt · P_damp ≈ 10 T_damp: 원본 03주차 #22 · 조절기 4종: #23 · 압력 식 · iso/aniso/tri: #24
- 평형 기준 4 · 물성별 평형화 길이 · 오판 3: 03#27 · 샘플링 3: 03#28 · C(τ) · N_eff: 03#29 · 실패 4유형: 03#30 · 실무 순서 · 비용: 01주차 #17
- 온도 시계열: `week03/expected_output/lj_energy.csv` (이 폴더 `data/T_series_week03.csv`)
- 70분판 새 장 숫자: `docs/w05_70min_values.py` → `docs/w05_70min_values.json` (week05 폴더에서 `python3 docs/w05_70min_values.py` · `../week06/expected_output/log.toluene` 필요)

## 기대 결과 (`expected_output/`)
| 파일 | 내용 |
|---|---|
| `thermostat_sigma.csv` | NVE 평균 216.9 K · σ 5.6 K / rescale σ 0 / Berendsen σ 8.8 K · 174스텝 도달 / Langevin σ 29.5 K · 27스텝 도달 (기대 30.6) |
| `block_stats.json` | t_eq 60 · 순진한 SE 0.30 K · 블록 SE 100 → 2.30 K · τ_c 27.3 스텝 · N_eff 17.2 |
| `autocorr.csv` | C(τ) 200 지연 · 첫 0 교차 49 스텝 |

## 체크리스트
- [ ] 노트북 01 의 Langevin σ_T 가 기대값의 ±20 % 안
- [ ] 노트북 02 의 블록 SE 가 b 50 이상에서 평탄 · N_eff < 30
- [ ] 라이브 2D 에서 NVE 의 E 가 수평이고 NVT 전환 후 E 가 변한다
- [ ] P5-1: 새 스크립트가 `out/` 에 있고 `scripts/md_stats.py` 는 그대로(`git status`) · t_eq 이전을 폐기 · 보고 한 줄 「t_eq 이후 n 점 = 독립 표본 N_eff 개 · 보고값 = 평균 ± SE」
- [ ] P5-2: 판별 표에 세 질문(시점 · T · E · NVE 재현)이 모두 있고, 조치는 LAMMPS 명령(또는 설정값)으로 제안만 했다
- [ ] 퀴즈 5문항 (`quiz.md` · 장 번호 = 70분판 덱) · 평가문항 10문항은 따로

## 못 끝냈다면
W06 실습은 이번 주 결과 파일을 입력으로 쓰지 않는다(W06 덱 2장 「W05 결과 미사용」). 못 끝낸 지시는 `expected_output/` 의 결과 파일과 대조해 읽고 W06 으로 간다. W06 은 mdai 환경의 LAMMPS(`lmp`) · Packmol 을 쓴다(`../environment.yml` 에 포함) · 터미널에서 `lmp -h` 로 미리 확인.

## 폴더
```
week05/
  README.md
  slides/W05_앙상블평형화오차.html
  notebooks/01_thermostats.ipynb   02_equilibration_stats.ipynb
  live/ensemble_2d.ipynb  berendsen_tau.ipynb  block_average.ipynb     덱 10 · 20 · 45장과 같은 계산
  scripts/md_stats.py              노트북 01 · 02 와 같은 계산
  data/T_series_week03.csv  README.md
  expected_output/thermostat_sigma.csv  block_stats.json  autocorr.csv
  out/                             실행 결과 (git 제외)
  prompts.md                       P5-1 · P5-2 지시 원문(Claude Code · 덱 46 · 57장 지시 상자와 같음)
  docs/ensemble_notes.md           v1 덱의 식 · 표 · 절차(보존 · 장 번호 = 70분판)
  docs/w05_70min_values.py · .json 70분판 새 장 숫자 재현
  docs/덱에서_옮긴_내용.md          54분판 → 70분판 바뀐 화면 문장 기록
  quiz.md
```
