# GLOSSARY — 18주 용어집

각 주차 덱의 「용어 정의」 장에서 모았다(`python3 tools/build_glossary.py` 로 재생성). 형식: 용어 · 영문 · 한 줄 정의 · 처음 나온 주차 · 다시 나오는 곳.

| 용어 | 영문 | 정의 | 처음 | 다시 |
|---|---|---|---|---|
| **역설계** | inverse design | 표적 y* 를 먼저 정하고 가장 가까운 조성 x* 를 순방향 반복으로 찾는 일 | W01 | W14 · W16 |
| **표적 물성** | target property | 수치 · 단위 · 산출 방법 · 방향이 정해진 물성 · 역설계의 과녁 | W01 | W09 · W10 |
| **분자동역학** | molecular dynamics · MD | 원자마다 힘을 구해 F = ma 를 짧은 Δt 로 반복 적분 → 위치 · 속도의 기록(궤적) | W01 | W03 |
| **힘장** | force field | 원자 사이 에너지를 거리 · 각도의 함수로 적은 식 + 상수 · 미분하면 힘 | W01 | W04 |
| **대리모델** | surrogate model | MD 입력–출력 쌍을 학습해 밀리초에 예측하는 기계학습 모델 | W01 | W14 · W15 |
| **멀티스케일** | multiscale | 스케일별 계산을 결과 → 입력으로 연결 | W01 | W08 · W12 |
| **조대입자** | coarse-grained | 원자 묶음 = 구슬 1개 · 더 크게 · 더 길게 | W01 | W04 |
| **유한요소** | finite element · FEM | 연속체를 요소 격자로 나눠 응력 계산 | W01 | W12 |
| **디지털 섀도** | digital shadow | 실물 → 모델 방향만 자동 갱신 | W01 | W16 |
| **고처리량 스크리닝** | high-throughput screening | 후보 목록 전체 자동 평가 → 표 | W01 | W17 · W18 |
| **자율 실험실** | self-driving laboratory | 로봇 실험 + 다음 실험 자동 선택 | W01 | W16 |
| **저장소** | repository | 덱 · 노트북 · 데이터 · 기준 결과를 담은 폴더 · GitHub 사본 · 받기(clone) · 갱신(pull)만 | W02 | 29장 |
| **불리언 검색식** | Boolean query | 블록 사이 AND · 블록 안 동의어 OR · 배제 NOT · 식 · 날짜 · 건수를 함께 기록 | W02 | 37 · 38장 |
| **인용키** | citation key | 논문 한 편의 짧은 이름(저자 + 연도 + 첫 단어) · 서지 · 노트 · 원고 · 데이터를 이 이름으로 | W02 | 55장 |
| **위키링크** | wikilink | [[노트 이름]] 으로 거는 연결 · 상대 쪽에 백링크 자동 · 없는 이름 = 새 노트 | W02 | 56장 |
| **셸** | shell | 글자 명령으로 파일 · 폴더 · 프로그램을 다루는 창 · 명령 6개 · Claude Code 안 = !명령 | W02 | 25장 |
| **Claude Code** | AI coding agent | 폴더의 파일 읽기 · 명령 실행 AI 도구 · 수정 · 실행 전 승인(permission) · 규칙 = CLAUDE.md | W02 | 14 · 17 · 22장 |
| **체계적 문헌고찰** | systematic review | 검색식 · 기준 · 날짜를 공개하고 정해진 질문의 근거를 모으는 고찰 | W02 | 06 · 07장 |
| **눈덩이 추적** | snowballing | 참고문헌(뒤로) · 인용한 논문(앞으로)을 따라 문헌을 넓히는 방법 | W02 | 52장 |
| **서지 메타데이터** | bibliographic metadata | 논문을 가리키는 필드 묶음 · DOI · 제목 · 학술지 · 연도 | W02 | 41장 |
| **오픈 액세스** | open access | 구독 없이 누구나 읽는 논문 · 4종 | W02 | 45장 |
| **상대 경로** | relative path | 지금 폴더(pwd) 기준의 파일 위치 · .. = 한 단계 위 | W02 | 26장 |
| **커밋** | commit | 그 순간 파일 전체의 스냅샷 + 메시지 · 해시로 구분 | W02 | 30 · 31장 |
| **원자** | atom | 질량 m · 전하 q 를 가진 점 · 전자는 다루지 않고 힘장 식으로 대신 | W03 | W04 |
| **분자** | molecule | 결합으로 묶인 원자 묶음 · 바인더 분자 1개 = 원자 수십~백여 개 | W03 | W06 |
| **화학 결합** | chemical bond | 전자를 공유해 묶인 원자쌍 · 힘장에서는 평형 길이 r₀ 의 용수철 항 | W03 | W04 |
| **퍼텐셜 에너지** | potential energy | 원자 배치만으로 정해지는 에너지 U · 미분하면 힘 F = −∇U | W03 | 3-3 · W04 |
| **궤적** | trajectory | 스텝마다 저장한 좌표 · 속도(프레임)의 기록 · 물성 = 그 시간 평균 | W03 | W05 · W09 |
| **시간 간격** | timestep · Δt | 적분이 한 번 전진하는 시간 · 보통 1 fs · 기록 간격과 구분 | W03 | 3-4 · W06 |
| **열에너지** | thermal energy · kT | 볼츠만 상수 × 온도 · 열 흔들림의 크기 | W03 | 09 · 32장 |
| **퍼텐셜 에너지 곡면** | potential energy surface | 원자 배치 → 에너지 높이의 지형 | W03 | 26장 · W04 |
| **위상 공간** | phase space | 위치 · 속도를 축으로 둔 공간 | W03 | 36장 |
| **시간 가역성** | time reversibility | 속도 반전 → 시작 위치 복귀 | W03 | 38장 |
| **심플렉틱 적분** | symplectic integrator | 위상 공간 면적 보존 · 오차 누적 없음 | W03 | 37장 · W05 |
| **초기값 민감도** | sensitivity to initial conditions | 작은 시작 차이의 지수적 증폭 | W03 | 49장 · W05 |
| **원자 타입** | atom type | 원소 + 결합 환경으로 나눈 분류(ca · c3 · ha · hc) · 상수 = 원자 대신 타입 단위 | W04 | W06 · W08 |
| **조합 규칙** | combining rule | 같은 타입끼리의 상수로 이종쌍(unlike pair) 상수를 만드는 규칙 · GAFF2 = 산술 평균(LB) | W04 | W08 · W10 |
| **부분전하** | partial charge | 원자마다 배정한 소수 전하(e 단위) · 분자 합 = 형식전하(formal charge) · 정전기 항의 입력 | W04 | W06 · W10 |
| **1-4 축소** | 1-4 scaling | 결합 3개 떨어진 원자쌍의 비결합 항에 곱하는 계수 · GAFF2 LJ 0.5 · 쿨롱 0.8333 · 계 전체 하나 | W04 | W06 · W08 |
| **이웃 목록** | neighbor list | 컷오프 + skin 안의 원자 명단 · 몇 스텝 재사용 → 쌍 탐색 비용이 원자 수에 비례 | W04 | W06 · W07 |
| **연합원자** | united atom | 수소를 탄소에 합친 자리 · CH₃ · CH₂ · CH | W04 | 14장 |
| **부적절 이면각** | improper dihedral | 가운데 원자 · 이웃 3개의 평면 이탈 항 | W04 | 22장 |
| **정전 퍼텐셜 적합** | ESP fitting | 바깥 점 QM 퍼텐셜을 재현하는 전하 결정 | W04 | 28장 |
| **분극** | polarization | 이웃 전하에 따른 전자 분포 쏠림 | W04 | 32장 |
| **에너지 이동** | energy shift | 컷오프 에너지 0 맞춤 · 힘 그대로 | W04 | 38장 |
| **Ewald 분할** | Ewald splitting | 정전기 = 근거리 몫 + 원거리 몫 | W04 | 42장 |
| **미시상태** | microstate | 원자 하나하나의 위치 · 속도까지 정한 배치 | W05 | 4장 |
| **에르고딕 가설** | ergodic hypothesis | 시간 평균 = 앙상블 평균이라는 가정 · MD 물성의 전제 | W05 | 6장 |
| **확장계** | extended system | 열욕 · 피스톤 변수를 운동방정식에 더한 계 | W05 | 17장 |
| **확률적 속도 재조정** | stochastic velocity rescaling | 전체 속도에 같은 무작위 배율 · fix temp/csvr | W05 | 19장 |
| **날아가는 얼음 조각** | flying ice cube | 운동에너지가 전체 이동 · 회전으로 쏠리는 현상 | W05 | 22장 |
| **압력 텐서** | pressure tensor | 방향별 압력 9칸 · 대각 평균 = 등방 압력 | W05 | 31장 |
| **앙상블** | ensemble | 같은 거시 조건의 미시 상태 모음 · 고정량이 이름(NVE · NVT · NPT) | W05 | W09 |
| **조절기** | thermostat · barostat | 온도(압력)를 목표에 맞추려고 매 스텝 속도(상자)를 조정하는 수학적 장치 | W05 | W06 fix nvt · npt |
| **평형화** | equilibration | 초기 배치의 기억이 사라져 시계열에 추세가 없는 상태 · 평형 시점 이전은 폐기 | W05 | W06 · W09 |
| **표준오차** | standard error · SE | 평균값의 불확실성 · MD 는 유효 표본 수로 계산 | W05 | W09 · W14 |
| **상관 시간** | correlation time · τc | 비슷한 값이 이어지는 길이 | W05 | W09 점도 |
| **유효 표본 수** | effective sample size · Neff | 상관된 표본을 독립 표본으로 환산한 개수 · 블록 평균으로도 | W05 | W14 |
| **입력 스크립트** | input script · in.* | 위에서 아래로 한 줄씩 해석하는 절차 파일 · 같은 명령 재사용 = 덮어쓰기 | W06 | 15 · 25장 |
| **data 파일** | data file | 구조 + 토폴로지: 개수 → 상자 → Masses → Atoms → Bonds · Angles · Dihedrals | W06 | 27장 |
| **패키지** | package | 빌드 때 고르는 기능 묶음 · 필수 4 (MOLECULE · KSPACE · RIGID · EXTRA-DUMP) | W06 | 4장 |
| **초기 구조** | initial structure | MD 를 시작할 좌표 한 벌 · 무작위 배치 → 최소화 · 어닐링 필수 | W06 | 51 · 53장 |
| **허용 거리** | tolerance | Packmol 이 보장하는 분자간 원자 최소 거리 · 이 강좌 3.0 Å | W06 | 57 · 58장 |
| **고리 관통** | ring threading | 결합이 다른 분자 고리를 꿴 패킹 · 최소화 · MD 로 해소 불가 | W06 | 57 · 59장 |
| **명령행 옵션** | command-line option | lmp 뒤 표시 · 입력 · 로그 · 변수 · 스레드 지정 | W06 | 06장 |
| **즉시 치환** | immediate substitution | 줄을 읽는 순간 $ 자리를 값으로 · 이후 고정 | W06 | 21장 |
| **정지 기준** | stopping criterion | 최소화 종료 조건 4개 · 먼저 닿는 하나 | W06 | 32장 |
| **재시작 파일** | restart file | 이어 달리기용 이진 파일 · fix 줄 다시 적기 | W06 | 45장 |
| **유령 원자** | ghost atom | 영역 경계 밖 통신 거리 안 원자의 사본 | W06 | 47장 |
| **목적 함수** | objective function | Packmol 이 줄이는 벌점 합 · 거리 위반 0 이면 해 | W06 | 52장 |
| **템플릿** | template | 값이 들어갈 자리를 비워 둔 입력 파일 원본 · 1개로 N개 | W07 | 07장 |
| **자리표시** | placeholder | {T} 처럼 중괄호로 적은 빈칸 · 표의 열 이름과 글자 단위 일치 시에만 채움 | W07 | 07 · 08장 |
| **매개변수 표** | parameter table | 한 줄 = 실행 1건 · 열 = 자리표시 · 유일한 기준 · 버전 관리 대상 | W07 | 04 · 06장 |
| **배치 실행** | batch run | 입력 N개를 차례로 돌리고 상태(ok · 실패 · 재시도)를 표로 남김 | W07 | 18 · 33장 |
| **입력 해시** | input hash | 입력 파일 내용의 지문 6자리 · 같은 표면 같은 해시 · 다르면 다른 실행 | W07 | 10 · 21 · 51장 |
| **하위 프로세스** | subprocess | Python 이 다른 프로그램(lmp)을 실행하고 결과를 받는 방식 | W07 | 15장 |
| **종료 코드** | exit code | 프로그램이 끝날 때 돌려주는 숫자 · 0 = 정상 | W07 | 15 · 29장 |
| **작업 큐** | job queue | 작업을 상태별로 쌓아 두고 작업자가 하나씩 꺼내는 구조 | W07 | 19 · 20장 |
| **멱등성** | idempotency | 몇 번 다시 실행해도 결과 상태가 같은 성질 | W07 | 05 · 21장 |
| **정규식** | regular expression | 글자 패턴 규칙 · 로그에서 실패 신호를 찾는 데 씀 | W07 | 27 · 28장 |
| **결정론적 실패** | deterministic failure | 다시 돌려도 같은 곳에서 멈추는 실패 · 재시도 대상 아님 | W07 | 25 · 41장 |
| **밀러 지수** | Miller index | 면이 세 축을 자르는 절편의 역수를 정수비로 쓴 면 표기 · 육방 = 4지수 | W08 | 15장 |
| **초격자** | supercell | 단위격자를 p × q × nz 로 반복한 계산용 결정 조각 | W08 | 16장 |
| **표면 종단** | surface termination | 결정을 자르는 높이가 정하는 노출 원자 · 극성 | W08 | 20장 |
| **실라놀** | silanol | 표면 Si 에 붙은 Si–O–H 기 · 수산화 석영 표면의 단위 | W08 | 22장 |
| **강체 물 모델** | rigid water model | O–H 길이 · H–O–H 각을 고정한 물 모델 · SPC/E | W08 | 30장 |
| **구속** | constraint | 결합 길이 · 각을 정해진 값으로 묶는 처리 · fix shake · 자유도 감소 | W08 | 30 · 35장 |
| **FF-neutral 토폴로지** | force-field-neutral topology | 원소 · 좌표 · 결합 차수 · 분자 ID 만 담은 구조 기록(타입 · 전하 · ε · σ 없음) | W08 | 40 · 43장 |
| **힘장 라우팅** | force-field routing | 원자의 역할(organic · inorganic · water)에 따라 규칙으로 힘장을 고르는 일 · 경로 없으면 차단 | W08 | 45장 |
| **힘장 스택** | force-field stack | 한 계 전체가 쓰는 힘장 · 조합 규칙 · 전하 방법 · 물 모델 · 1-4 축소의 묶음에 붙인 이름(clayff_gaff2_v1) | W08 | 60장 · W16 |
| **slab 보정** | slab correction | z 비주기 층상 셀에서 PPPM 이 이미지 층 사이 쌍극자 에너지를 빼는 처리 · kspace_modify slab 3.0 | W08 | 57장 |
| **구조 해시** | structure hash | 원소 · 좌표 · 결합으로 만든 12자 지문 · 힘장 · 실행 설정은 담지 않음 | W08 | 47장 · W16 |
| **후처리** | post-processing | 궤적 · 로그를 물성 수치(평균 ± 오차)로 바꾸는 단계 · 같은 스크립트를 모든 조성에 | W09 | W16 |
| **응집에너지밀도** | cohesive energy density · CED | 분자를 모두 떼어 놓는 데 드는 에너지 ÷ 부피 · MJ/m³ · 직접(A) · 차감(B) 두 경로 | W09 | W11 · W16 |
| **용해도 파라미터** | solubility parameter · δ | CED 의 제곱근 · MPa0.5 · 두 물질의 차로 혼화성 예측 · 극성은 Hansen 3성분 | W09 | W11 |
| **응력 기억 적분** | Green–Kubo integral | 평형 요동의 시간 상관을 적분해 수송 계수를 얻는 식 · 점도는 응력 상관 | W09 | W13 라벨 |
| **유리전이 꺾임** | glass transition · Tg | V–T 곡선의 두 직선 교점 · 냉각률에 의존 · 조성 간 상대 비교용 | W09 | W11 |
| **체적탄성률** | bulk modulus | 압력 변화 ÷ 부피 변화율 · 흔들림 작을수록 큼 | W09 | 09 · 10 |
| **열팽창계수** | thermal expansion coefficient | 온도 1 K 당 부피 증가 비율 · Tg 위아래 두 값 | W09 | 18 |
| **비열** | heat capacity | 온도 1 K 당 엔탈피 증가 · 고전 MD 는 과대 | W09 | 19 · 20 |
| **기화열** | enthalpy of vaporization | 액체 → 기체 엔탈피 · 실험 CED 의 출처 | W09 | 26 |
| **동경분포함수** | radial distribution function · RDF | 거리별 이웃 밀도 ÷ 균일 기준 | W09 | 30 · 31 |
| **비평형 MD** | non-equilibrium MD · NEMD | 전단을 걸어 응력 ÷ 전단 속도로 점도 | W09 | 39 ~ 41 |
| **분리일** | work of separation · W_sep | 두 층을 떼는 데 드는 일 ÷ 단면적 · 곡선 아래 면적 또는 (E_A + E_B − E_AB)/A · mJ/m² | W10 | 14 · 15장 |
| **견인력–분리 관계** | traction–separation law | σ(d) 곡선 자체 · 피크 2~4 Å · 면적 = 기계적 분리일 · 연속체 응집 영역 모델(cohesive zone model · CZM)의 입력 | W10 | 22장 |
| **에너지비** | energy ratio · ER | 건조 부착일 ÷ 습윤 박리일 · ER > 1 = 수분 저항 · 정의가 둘이라 출처 확인 | W10 | 40장 |
| **파괴 모드** | failure mode | 파단면 위치 · 응집(바인더 내부) · 박층 응집(단분자층 이하 잔존) · 계면 박리(결정면 노출) | W10 | 47 · 48장 |
| **노출률** | exposure · e | 결정 윗면 중 바인더 · 물이 덮지 않은 비율 · e > 50 % → 계면 박리 · 잔류 두께 t_res 와 짝 | W10 | 48 · 49장 |
| **표면에너지** | surface free energy | 새 표면 만드는 에너지 ÷ 면적 · 끊긴 결합 몫 | W10 | 25장 |
| **응집일** | work of cohesion | 같은 재료를 둘로 가르는 가역 일 · 표면에너지 × 2 | W10 | 26 · 30장 |
| **부착일** | work of adhesion | 다른 두 재료를 떼는 가역 일 · 두 표면에너지 합 − 계면에너지 | W10 | 26 · 38장 |
| **계면에너지** | interfacial energy | 두 재료가 맞닿은 면의 에너지 ÷ 면적 · 작을수록 잘 어울림 | W10 | 26장 |
| **접촉각** | contact angle | 방울 가장자리와 고체 면 사이 각 · 작을수록 잘 퍼짐 | W10 | 28 · 29장 |
| **계면 밀도 분포** | density profile | 계면에서 거리별 질량 밀도 · z 칸마다 질량 ÷ 부피 | W10 | 32장 |
| **SARA 분획** | SARA fractionation | 용매 용해도로 나눈 4분류(포화분 · 방향족 · 수지 · 아스팔텐 · ASTM D4124) | W11 | 25장 |
| **콜로이드 모형** | colloidal model | 아스팔텐 코어(π–π 적층 3.6 Å) + 수지 껍질 + 방향족 · 포화분 매질 | W11 | 25 · 50장 |
| **PG 등급** | Performance Grade | 고온 · 저온 두 온도의 성능 보증 등급(PG 64-22) · DSR · BBR 지표 | W11 | 8장 |
| **분자 기술자** | molecular descriptor | 분자 하나 = 숫자 벡터(MW · logP · TPSA · 방향족 분율) · 대리모델 입력 | W11 | 37장 · W14 |
| **조성 치환 노화** | aging by substitution | 산소가 붙은 변이 분자(S · L)로 바꿔 넣어 노화 전후를 비교하는 저비용 모사 | W11 | 48장 · W16 |
| **위상각** | phase angle | 진동 시험에서 응력과 변형 파형의 어긋남 δ · 0° 탄성 · 90° 점성 | W11 | 13장 |
| **복소탄성률** | complex modulus | 응력 진폭 ÷ 변형 진폭 G* · 저장 몫 G′ 와 손실 몫 G″ 로 나뉨 | W11 | 14장 |
| **비회복 컴플라이언스** | non-recoverable creep compliance | MSCR 회복 뒤 남은 변형률 ÷ 응력 Jnr · 작을수록 영구 변형 작음 | W11 | 18장 |
| **이동 인자** | shift factor | 온도 T 곡선을 기준 온도 곡선에 맞추는 가로 이동량 a_T | W11 | 19 · 20장 |
| **마스터커브** | master curve | 이동한 등온 곡선을 이은 한 곡선 · 넓은 진동수 범위의 강성 | W11 | 19 · 21장 |
| **RTFO** | rolling thin film oven | 회전 병 속 얇은 막을 163 °C 공기로 가열하는 단기(시공 중) 노화 시험 | W11 | 47장 |
| **PAV** | pressure aging vessel | RTFO 잔류물을 가압 공기 속에 오래 두는 장기(공용 중) 노화 시험 | W11 | 47장 |
| **카보닐 지수** | carbonyl index | 1700 cm⁻¹ 띠 면적 ÷ 기준 띠 면적 합 · 산화 정도 | W11 | 51 · 52장 |
| **술폭사이드 지수** | sulfoxide index | 1030 cm⁻¹ 띠 면적 ÷ 기준 띠 면적 합 · 황의 산화 정도 | W11 | 51장 |
| **재생제** | rejuvenator | 노화 바인더의 말텐을 보충해 아스팔텐 비율을 낮추는 첨가물 | W11 | 54장 |
| **탈탄산** | decarbonation | 석회석 CaCO₃ → CaO + CO₂ · 소성 중 분해 | W12 | 05 · 18장 |
| **보그 계산** | Bogue calculation | 산화물 분석값 → 4상 % 추정 | W12 | 06장 |
| **물–시멘트비** | water–cement ratio · w/c | 넣은 물 질량 ÷ 시멘트 질량 | W12 | 15장 |
| **혼화재** | SCM | 클링커 일부를 대체하는 분말 | W12 | 16 · 18장 |
| **포졸란 반응** | pozzolanic reaction | SiO₂ + CH + 물 → C-S-H 추가 | W12 | 17장 |
| **탄산화** | carbonation | CO₂ + CH → CaCO₃ · 철근 보호 상실 | W12 | 20장 |
| **클링커** | clinker | 소성된 시멘트 원료 덩어리 · 4상 C₃S · C₂S · C₃A · C₄AF | W12 | 7 · 10장 |
| **수화** | hydration | 클링커 + 물 → C-S-H · CH · 에트린자이트 · 새 상이 생기는 화학 반응 | W12 | 10 · 13장 |
| **결합 차수** | bond order | 거리의 연속 함수로 정한 결합의 세기 · 0 → 비결합 · 1 → 단일 결합 | W12 | 25장 |
| **전하 평형** | QEq · EEM | 전기음성도 · 경도로 매 스텝 전하를 다시 푸는 방법 · 고정 전하의 반대 | W12 | 28장 |
| **C-S-H** | calcium silicate hydrate | 수화 생성물의 주 상 · 강도 담당 · 비정질 · Ca/Si ≈ 1.7 | W12 | 39 · 40장 |
| **토버모라이트** | tobermorite | C-S-H 원자 모델의 출발 결정 · 층상 · Ca/Si 0.83 · 사슬 결손으로 1.7 맞춤 | W12 | 39 · 44장 |
| **지도학습** | supervised learning | 정답 y 가 붙은 예제로 x → y 규칙을 배우는 방법 | W13 | W14 |
| **분할** | split · 학습 / 검증 / 시험 | 배우는 몫 · 채점하는 몫 분리 · 단위 = 평가 질문 | W13 | W15 · W16 |
| **누수** | leakage | 시험 점의 정보(같은 조건 반복)가 학습에 섞여 점수가 부푸는 것 | W13 | W16 |
| **과적합** | overfitting | 학습 오차만 줄고 검증 오차는 그대로이거나 오름 · 잡음까지 외움 | W13 | W14 · W15 |
| **결정계수** | R² · coefficient of determination | 시험값 분산 중 모델이 설명한 몫 · 시험 범위가 좁으면 같은 오차에도 하락 | W13 | W16 |
| **교차검증** | cross-validation | 겹을 바꿔 가며 시험 몫을 돌리는 평가 | W13 | 21장 |
| **표준화** | standardization | 열마다 평균 0 · 표준편차 1 로 변환 | W13 | 10장 |
| **원핫 부호화** | one-hot encoding | 범주마다 0 / 1 열 하나 | W13 | 09장 |
| **규제** | regularization | 계수 크기에 벌점을 더해 흔들림 축소 | W13 | 10 · 40장 |
| **편향–분산 상충** | bias–variance trade-off | 단순 모델 = 편향 · 복잡 모델 = 분산(흩어짐) | W13 | 49장 |
| **하이퍼파라미터** | hyperparameter | 학습 전에 사람이 정하는 값 · 깊이 · 규제 세기 | W13 | 40장 |
| **표현자** | descriptor | 분자를 고정 길이 숫자 벡터로 바꾼 것 · 열 이름 · 순서가 고정된 표 한 행 | W14 | W15 노드 특징 |
| **조성 가중 평균** | count-weighted mean | 혼합물 특징 = Σ 분자 개수 × 기술자 ÷ 전체 개수 · 바인더 1행 | W14 | W16 역설계 |
| **그룹 분할** | group k-fold | 같은 조성(바인더 · 첨가제 · 노화)은 학습이나 검증 한쪽에만 · 미지 조성 성능 | W14 | W13 복습 · W15 |
| **그래디언트 부스팅** | gradient boosting | 얕은 나무를 하나씩 더하며 남은 잔차(residual)를 줄이는 모델 · XGBoost | W14 | W15 기준선 |
| **SHAP** | SHapley Additive exPlanations | 한 예측 = 기준값 + 특징별 기여 φ 의 합 · 상관이지 인과가 아님 | W14 | W16 설명 |
| **원형 지문** | circular fingerprint · ECFP | 원자 주변 부분구조 유무를 고정 길이 비트로 | W14 | 07장 |
| **타니모토 유사도** | Tanimoto similarity | 공통 칸 ÷ 합친 칸 · 0 ~ 1 | W14 | 09장 |
| **배깅** | bagging | 부트스트랩 표본마다 나무 → 예측 평균 | W14 | 25 · 26 · 28장 |
| **순열 중요도** | permutation importance | 한 열을 섞을 때 검증 점수 하락 | W14 | 39 · 40장 |
| **Shapley 값** | Shapley value | 넣는 순서 전체의 기여 평균 · SHAP 의 기초 | W14 | 42장 |
| **활성 함수** | activation function | 가중합 뒤에 거는 꺾인 함수 · ReLU · tanh · 없으면 층을 쌓아도 직선 | W15 | 05 · 35 |
| **경사하강** | gradient descent | 손실의 기울기 반대 방향으로 가중치를 조금씩 고치는 반복 | W15 | 06 · 35 |
| **학습률** | learning rate | 경사하강 한 걸음의 크기 · 크면 진동 · 발산 · 작으면 느림 | W15 | 07 · 35 |
| **역전파** | backpropagation | 출력의 손실 기울기를 층마다 거꾸로 전달해 가중치별 기울기 계산 | W15 | 08 · 09 · 35 |
| **에폭** | epoch | 학습 행 전체를 묶음으로 한 바퀴 다 쓴 횟수 · 미니배치마다 갱신 1번 | W15 | 10 · 35 |
| **메시지 패싱** | message passing | 이웃 원자 상태를 모아(합) 내 상태를 갱신하는 층 · L층 = L결합 거리까지 | W15 | 15-2 · W16 |
| **등변성** | equivariance | 입력을 회전하면 벡터 출력(힘)도 같이 회전 · 스칼라(밀도)는 불변 | W15 | 15-3 |
| **가우스 과정** | Gaussian process · GP | 예측 평균 μ 와 표준편차 σ 를 함께 내는 회귀 · 학습점에서 멀수록 σ ↑ | W15 | 15-4 · W16 |
| **보정** | calibration | 68 % 구간에 실제로 68 % 가 들어가는가 · 덜 들어가면 과신 | W15 | 15-4 |
| **획득함수** | acquisition function | μ · σ 로 다음 계산 대상을 고르는 점수 · EI · UCB · 최대 분산 | W15 | 15-5 · W16 |
| **파레토 전선** | Pareto front | 어느 목표에서도 다른 점에 지지 않는 점의 집합 · 다목적 문제의 해 | W16 | 13 · 20장 |
| **초부피** | hypervolume · HV | 전선과 참조점 사이 면적(부피) · 전선 품질을 한 숫자로 · 참조점이 같을 때만 비교 | W16 | 13 · 14 · 17장 |
| **EHVI** | expected hypervolume improvement | 후보 하나가 늘릴 초부피의 기대값 · 예측 평균 · 분산 동시 사용 | W16 | 16 · 17 · 18장 |
| **사용성 게이트** | desirability gate | 물성별 사용 범위 만족도를 곱해 극값 처방을 거르는 조건 | W16 | 25 · 26장 |
| **삼각 대조** | triangulation | 본연구 MD · 문헌 MD · 실측을 한 축에 놓고 오차 크기 · 부호를 함께 보는 검증 | W16 | 48장 |
| **워크플로우** | workflow | 입력 · 출력 파일이 정해진 계산 단계의 사슬 | W17 | 17-1 · W18 |
| **부분전하 할당** | charge assignment | 원자마다 전하 값을 정하는 계산 · 이 강좌 = AM1-BCC | W17 | 17-2 · W04 |
| **대체 매개변수** | substituted parameter · ATTN | 표에 없는 결합 · 각 · 이면각 값을 비슷한 타입에서 가져옴 | W17 | 17-2 |
| **생산 구간** | production run | 평형 뒤 물성 계산에만 쓰는 마지막 구간 · P 40 ps | W17 | 17-3 · 17-4 |
| **재계산** | rerun | 저장한 좌표로 에너지만 다시 구하는 LAMMPS 실행 | W17 | 17-4 |
| **반복 흔들림** | run-to-run scatter | 같은 입력 재실행 결과의 차 · 판정 폭의 근거 | W17 | 17-4 · W18 |
| **평균 분자** | average molecule | 혼합물 바인더를 한 종류 분자로 나타낸 단순화 모델 | W18 | 18-1 · 18-5 |
| **체비셰프 스칼라화** | Chebyshev scalarization | 목표별 표적 거리(폭 단위) 중 가장 큰 값 하나로 줄인 점수 | W18 | 18-3 |
| **단일 제외 교차검증** | leave-one-out · LOO | 관측 하나씩 빼고 학습 → 뺀 점 예측 · 관측 수만큼 반복 | W18 | 18-3 · L-4 |
| **재생 모드** | replay mode | MD 대신 기준 결과를 넣어 같은 경로를 수 초에 재현하는 방식 | W18 | 18-3 · 18-4 · L-6 · L-8 |
| **실행 노트** | run note | 계산 1건 = Obsidian 노트 1개 · 후보 · 물성 · 표적 차 · 근거 문헌 링크 | W18 | 18-5 · L-7 |
| **정지 규칙** | stopping rule | 루프를 멈추는 조건 · 두 표적 안 · MD 12회 · 3라운드 중 먼저 오는 것 | W18 | 18-4 |
