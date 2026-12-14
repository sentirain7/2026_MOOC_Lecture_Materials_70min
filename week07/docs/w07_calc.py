#!/usr/bin/env python3
"""W07 덱 새 슬라이드의 계산값 재현 (expected_output 만 읽음 · 난수 없음).

  python3 docs/w07_calc.py        (week07 폴더에서)

슬라이드 10 해시 · 23 동시 실행 끝 시각 · 32 시작 비용 · 34 · 35 묶음 평균 · 42 물리 시간
"""
import csv, hashlib, heapq, json, re
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
EO = HERE / "expected_output"
h6 = lambda s: hashlib.sha1(s.encode()).hexdigest()[:6]

# 슬라이드 10 · 입력 해시(render_inputs.py 와 같은 방식 · sha1 앞 6자리)
src = (EO / "inputs/in.T10_s11").read_text(encoding="utf-8")
print("슬라이드 10 in.T10_s11              ", h6(src))
print("슬라이드 10 seed 11 → 22 (in.T10_s22)", h6((EO / "inputs/in.T10_s22").read_text(encoding="utf-8")))
print("슬라이드 10 timestep 0.005 → 0.0050 ", h6(src.replace("timestep 0.005\n", "timestep 0.0050\n")))
print("슬라이드 10 timestep 줄 끝 공백 1개  ", h6(src.replace("timestep 0.005\n", "timestep 0.005 \n")))

# 슬라이드 23 · 작업자 수별 끝 시각(목록 순서대로 빈 작업자에 배정 · 재시도는 실패 종료 시각에 대기열 뒤에 추가 · 경합 · 시작 비용 무시)
rows = list(csv.DictReader(open(EO / "runs/status.csv")))
first = [r for r in rows if r["attempt"] == "1"]
retry = {r["run_id"]: float(r["wall_s"]) for r in rows if r["attempt"] == "2"}
def makespan(n):
    free = [(0.0, k) for k in range(n)]; heapq.heapify(free)
    queue = [(r["run_id"], float(r["wall_s"]), r["status"]) for r in first]; ready = []; end = 0.0
    while queue or ready:
        t, k = heapq.heappop(free)
        cand = [q for q in ready if q[0] <= t + 1e-12]
        if queue: job = queue.pop(0)
        elif cand: job = cand[0]; ready.remove(job); job = job[1]
        else: job = ready.pop(0); t = job[0]; job = job[1]
        rid, w, st = job; fin = t + w; end = max(end, fin)
        if st != "ok" and rid in retry: ready.append((fin, (rid + "_retry", retry[rid], "ok")))
        heapq.heappush(free, (fin, k))
    return end
for n in (1, 2, 3, 4, 6): print(f"슬라이드 23 작업자 {n}  끝 시각 {makespan(n):.2f} s")
print("슬라이드 23 하한 = 실패 0.11 + 재시도 0.54 =", round(0.11 + 0.54, 2))

# 슬라이드 32 · 시작 비용 = 벽시계 − Loop time
log = (EO / "runs/T10_s11/log.lammps").read_text()
loop = float(re.search(r"Loop time of ([\d.]+)", log).group(1)); perf = re.search(r"([\d.]+) timesteps/s", log).group(1)
perf2 = re.search(r"([\d.]+) timesteps/s", (EO / "runs/T12_s22/retry/log.lammps").read_text()).group(1)
print(f"슬라이드 32 Loop {loop} · {perf} timesteps/s · 재시도 {perf2} timesteps/s · 시작 비용 {0.36 - loop:.2f} s")

# 슬라이드 34 · 35 · 묶음 평균
S = json.loads((EO / "thermo/summary.json").read_text())
print("슬라이드 34 T1.2 그대로(3건)", round((S["T12_s11"]["temp_mean"] + S["T12_s22"]["temp_mean"] + S["T12_s22_retry"]["temp_mean"]) / 3, 3))
print("슬라이드 34 T1.2 ok 만(2건) ", round((S["T12_s11"]["temp_mean"] + S["T12_s22_retry"]["temp_mean"]) / 2, 3))
for T, a, b in (("0.8", "T08_s11", "T08_s22"), ("1.0", "T10_s11", "T10_s22"), ("1.2", "T12_s11", "T12_s22_retry")):
    m = (S[a]["temp_mean"] + S[b]["temp_mean"]) / 2
    print(f"슬라이드 35 T {T}: 평균 {m:.3f} · 시드 간 차 {abs(S[a]['temp_mean'] - S[b]['temp_mean']):.3f} · 목표 대비 {100 * (m / float(T) - 1):+.1f} %")

# 슬라이드 42 · 물리 시간 = Δt × 스텝
print("슬라이드 42 물리 시간", 1000 * 0.03, "τ →", 1000 * 0.015, "τ")
