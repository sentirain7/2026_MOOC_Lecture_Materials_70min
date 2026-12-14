# week11 기준 결과 (`expected_output/`)

내 `out/` 결과와 비교하는 기준 파일이다. 모두 week11 폴더에서 mdai(RDKit 2026.09 · Packmol)로 만든 값이다. 2026-11-26 격리 mdai 에서 다시 실행해 아래 「같은 결과 판정」대로 확인했다.

| 기준 파일 | 만드는 명령 | 내 결과 파일 | 같은 결과 판정 |
|---|---|---|---|
| `sara_library.csv` · `sara_library.json` · `svg/*.svg`(13) | `python3 scripts/sara_library.py` (노트북 01) | `out/` 같은 이름 | 내용이 같음 · 33행(비노화 13 + 노화 변이 20) · HighS13 의 S = 3 |
| `aging_table.csv` | `python3 scripts/aging_substitute.py` (노트북 01) | `out/aging_table.csv` | 내용이 같음 · 10 골격 · 포화분 2종 없음 · ΔMW(L) +13.98 ~ +97.88 |
| `additive_library.csv` | `python3 scripts/additive_library.py` (노트북 02) | `out/additive_library.csv` | 내용이 같음 · 23종 · NanoClay 는 분자량만(CTAB 형식) · 내 첨가제 1행을 더한 뒤에는 24행 |
| `composition_report_mix.json` · `mix.inp` · `mix_packmol.log` | `python3 scripts/composition_to_counts.py --atoms 3000` | `out/composition_report_mix.json` · `out/mix.inp` | 내용이 같음 · 40분자 · 3,220원자 · L 53.39 Å · 분자간 최소 거리 3.297 Å · 로그는 시간 줄만 다름 |
| (같은 내용) | 노트북 02(`--sara 15,45,25,15 --atoms 3000 --tag mine`) | `out/composition_report_mine.json` | `composition_report_mix.json` 과 내용이 같음 |
| `composition_report_asp25.json` | `python3 scripts/composition_to_counts.py --sara 15,45,15,25 --atoms 3000 --tag asp25 --no-pack` | `out/composition_report_asp25.json` | 내용이 같음 · 36분자 · 3,106원자 · H/C 1.441 (덱 슬라이드 44) |
| `composition_report_aaa1like.json` | `python3 scripts/composition_to_counts.py --sara 11,32,40,17 --atoms 3000 --tag aaa1like --no-pack` | `out/composition_report_aaa1like.json` | 내용이 같음 · 47분자 · 3,627원자 · H/C 1.374 |
| `mol2d.json` | 실습 스크립트가 만들지 않음 | — | 비교 대상 아님 · 덱 분자 그림용 2D 좌표 · W14 `scripts/export_deck_data.py` 가 읽음 |

- `--atoms` 를 빼면 기본값 1,500원자로 계산되어 개수 · 오차가 기준과 다르다. 15/45/25/15 의 경우 19분자 · 1,522원자 · 수지 오차 −1.0 이다. 기준 결과는 모두 `--atoms 3000` 이다.
- P11-2 기본 지시값(`--sara 11,38,31,20 --atoms 3000 --tag mine`)은 기준 파일이 없다. 실행값은 42분자 · 3,371원자 · 오차 +0.4/−0.2/+0.4/−0.6 · H/C 1.391 · S/C 0.0143 · L 54.53 Å · Packmol 최소 거리 3.293 Å 이다. 덱 슬라이드 30 조작형에 11 · 38 · 31 · 20 을 넣으면 같은 개수가 나온다.
- 노트북 02 와 P11-2 는 같은 `--tag mine` 을 쓴다. P11-2 를 실행하면 노트북 02 의 `composition_report_mine.json` 을 내 값으로 덮어쓴다.
