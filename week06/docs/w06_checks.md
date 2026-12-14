# W06 덱 · 실행 확인 · 계산값 (2026-11-26)

덱 `slides/W06_LAMMPS입력과구조생성.html` 에 새로 넣은 슬라이드에 쓴 동작 · 숫자 가운데 저장소 파일에 없던 것을 확인한 기록이다.
실행 환경 = 강좌 환경 mdai 의 `lmp`(LAMMPS 22 Jul 2025 Update 6 · CPU · MPI STUBS). 계산값 재현 = `python3 w06_numbers.py`.

## 1. 로그 반향 · 명령행 -var · 입력 안 반복 (슬라이드 6 · 22 · 23)

입력 `in.u`

```
variable T index 298
units real
region box block 0 ${T} 0 10 0 10
print "x"
```

`lmp -var T 350 -in in.u -log log.u` 의 로그(발췌)

```
variable T index 298
units real
region box block 0 ${T} 0 10 0 10
region box block 0 350 0 10 0 10
```

- 명령행 값(350)이 입력 안 index 변수(298)보다 우선한다.
- `$` 가 들어간 줄은 원래 줄과 치환된 줄이 차례로 두 번 찍힌다(슬라이드 22 「반향 두 줄」).
- `lmp -sr -in in.u` 의 로그 첫머리 = `timer timeout 0 every 1` · 입력 줄 반향 · `Total wall time` 으로 끝남(슬라이드 6).

입력 `in.t`(반복)

```
variable K index 280 298 320
label loop
print "loop ${K}"
next K
jump SELF loop
print "done"
```

로그 = `loop 280` → `loop 298` → `loop 320` → 마지막 `jump SELF loop` 반향 뒤 건너뜀 → `done`(슬라이드 23).

## 2. atom_style 별 Atoms 열 순서 (슬라이드 29)

원자 1개 상자를 `write_data` 로 쓴 결과(끝 세 열 = 상 번호)

| atom_style | Atoms 줄 | 열 |
|---|---|---|
| atomic | `1 1 1 2 3 0 0 0` | id type x y z |
| charge | `1 1 0 1 2 3 0 0 0` | id type q x y z |
| bond | `1 0 1 1 2 3 0 0 0` | id mol type x y z |
| full | `1 0 1 0 1 2 3 0 0 0` | id mol type q x y z |

## 3. 계산값 (w06_numbers.py 출력)

| 슬라이드 | 값 | 근거 |
|---|---|---|
| 07 | 낱말 11 = 명령 1 + 인수 10 | in.toluene velocity 줄 |
| 32 | 마지막 에너지 변화 비율 9.1 × 10⁻⁵ · maxiter 19.5 % · maxeval 3.9 % · ftol 레인 위치 0.21(로그 눈금) | log.toluene Minimization stats |
| 46 | 1,000 스텝 ≈ 2.5 s · 600 스텝 ≈ 1.5 s | log.toluene NPT 6,000 스텝 15.2015 s |
| 47 | 톨루엔 한 변 29.16 Å(밀도 0.30849) · 유령 ÷ 소유 6.5 · 10.2 · 15.7 · 23.9 · 바인더 셀 1.0 · 1.4 · 2.0 · 2.6 | 균일 밀도 · 통신 거리 14 Å · 직육면체 영역 가정 · 분할 1 · 2 · 4 · 8 = 1×1×1 · 2×1×1 · 2×2×1 · 2×2×2 |
| 47 | 1코어 유령 원자 계산 4,899 ↔ 실측 4,692(비 6.26 → 화면 「실측 6.3」) | log.toluene NVT Nghost |
| 54 | 경계 너머 원자 사이 ≥ 4 Å | inside box 2.0 ~ 31.69 · 상자 33.69 |

- 47 바인더 셀 2분할 = 1.446 → 화면 1.4. 초안 값 1.5 와 다르다(반올림 차이 · 화면은 계산값 그대로).
- 슬라이드 33 최소화 경로 · 반복 수 = 덱 안 2차원 시험 곡면(이차식 · 곡률 비 12 · 1.6 · 시작점 (−4, −1.2) · 기울기 크기 1e−3 에서 정지) 계산값이다. 실제 계의 반복 수가 아니다.

## 4. 1 ns 소요 시간 (슬라이드 49 · 기록만)

- README · checklist §3 · install_gpu.md = 「1 ns ≈ 39 분/코어」.
- log.toluene NPT = `0.704 hours/ns`(≈ 42 분) · 15.2 s ÷ 6,000 스텝 × 10⁶ 스텝 ≈ 42 분.
- 슬라이드 49 화면은 로그 값(0.70 시간)만 쓴다. 기존 문서 정정 여부는 강의자 판단.
