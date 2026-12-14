#!/usr/bin/env python3
"""W17 덱의 「계산값」 재현 (2026-11-26) · 저장소 파일만 읽음 · 결과 = w17_values.txt

  python w17_values.py            (RDKit 이 있으면 mol json 칸도 재현 · 없으면 건너뜀)
라벨 = 덱 슬라이드 번호.
"""
import csv, json, math, re
from collections import Counter
from pathlib import Path

H = Path(__file__).resolve().parents[1]           # repo/week17
EO, MW = H / "expected_output", H.parent / "mdworkflow"
out = []
def say(*a): out.append(" ".join(str(x) for x in a)); print(*a)

# 슬라이드 15 · mol json (RDKit · seed 7 · molecule.py 와 같은 절차)
try:
    from rdkit import Chem, rdBase
    from rdkit.Chem import AllChem, Descriptors, rdMolDescriptors
    for name, smi in [("Toluene", "Cc1ccccc1"), ("Decane", "CCCCCCCCCC")]:
        m = Chem.MolFromSmiles(smi); mh = Chem.AddHs(m); p = AllChem.ETKDGv3(); p.randomSeed = 7
        AllChem.EmbedMolecule(mh, p); conv = AllChem.MMFFOptimizeMolecule(mh, maxIters=5000)
        say(f"슬라이드 15 {name}: n_atoms {mh.GetNumAtoms()} · n_heavy {m.GetNumAtoms()} · {rdMolDescriptors.CalcMolFormula(mh)} · MW {round(Descriptors.MolWt(mh), 3)} · 형식전하 {Chem.GetFormalCharge(mh)} · mmff_converged {conv == 0} (RDKit {rdBase.rdkitVersion})")
except ImportError:
    say("슬라이드 15 mol json: RDKit 없음 → 건너뜀")
rows = list(csv.DictReader(open(MW / "data" / "molecules.csv", encoding="utf-8")))
say(f"슬라이드 15 · 22 molecules.csv: {len(rows)}행 · SMILES 에 @ 포함 {sum('@' in r['smiles'] for r in rows)}행")

# 슬라이드 18 · 결합 형식
t = json.load(open(EO / "Toluene_gaff2.json")); d = json.load(open(EO / "Decane_gaff2.json"))
keys = {b["id"]: b["key"] for b in t["bond_types"]}
say("슬라이드 18 톨루엔 결합 종류별 개수:", dict(Counter(keys[b[0]] for b in t["bonds"])), "· 100분자 결합", 100 * len(t["bonds"]))
tb = {(b["key"], b["k"], b["r0"]) for b in t["bond_types"]}
say("슬라이드 18 n-데칸 합칠 때 새 결합 형식:", [b["key"] for b in d["bond_types"] if (b["key"], b["k"], b["r0"]) not in tb], "→ 번호", len(t["bond_types"]) + 1)

# 슬라이드 30 · 32 · 스텝 수
src = (MW / "mdwf" / "runner.py").read_text()
for name in ("standard", "quick"):
    P = dict(re.findall(r"(steps[A-P])=(\d+)", re.search(name + r'":\s*dict\((.*?)\)', src).group(1)))
    say(f"슬라이드 30 {name} 구간 스텝 합", sum(map(int, P.values())))
say("슬라이드 32 R1 스텝 합", 2 * 130000, "· 생산 thermo 줄(처음 · R1)", 40000 // 200 + 1, 80000 // 200 + 1, "· 좌표 프레임(처음 · R1)", 40000 // 2000 + 1, 80000 // 4000 + 1)

# 슬라이드 34 · 분자당 원자 수 · 벽시계
allr = list(csv.DictReader(open(EO / "validation_results.csv"))) + list(csv.DictReader(open(EO / "candidates" / "results.csv")))
seen = [r for r in allr if r["id"] not in ("tol100_t2", "tol100_t4b")]
say("슬라이드 34 분자당 원자 수:", sorted(int(r["n_atoms"]) // int(r["n_mol"]) for r in seen), "· 원자", min(int(r["n_atoms"]) for r in seen), "~", max(int(r["n_atoms"]) for r in seen))
w = [float(r["wall_s"]) for r in seen]; say(f"슬라이드 34 벽시계 {min(w)} ~ {max(w)} s · 비 {max(w) / min(w):.2f}")

# 슬라이드 38 · 재계산 조건
say("슬라이드 38 통과 한계 분자 크기 <", 55 - 2, "Å (S − 크기 > 55 → 크기 < 65)", "· 격자 상자 한 변 톨루엔 100 →", math.ceil(100 ** (1 / 3)) * 120, "Å · n-데칸 47 →", math.ceil(47 ** (1 / 3)) * 120, "Å")
ext = {p.parent.name: json.load(open(p))["max_molecule_extent_A"] for p in EO.glob("**/props.json")}
say("슬라이드 38 분자 크기:", dict(sorted(ext.items(), key=lambda x: x[1])))

# 슬라이드 39 · 자료 수
n = 40000 // 200 + 1; say("슬라이드 39 밀도 줄", n, "→", n - n // 5, "· 전반 · 후반", (n - n // 5) // 2, (n - n // 5) - (n - n // 5) // 2, "· 프레임 21 →", 21 - 21 // 5)

# 슬라이드 42 · 판정 폭 · 블록 표준오차 막대 겹침
rep = {r["id"]: r for r in csv.DictReader(open(EO / "validation_results.csv"))}
ids = ["tol100", "tol100_t4b", "tol100_t2"]
for k, se in (("density_gcm3", "density_se"), ("ced_MJm3", "ced_se")):
    v = [float(rep[i][k]) for i in ids]; e = [float(rep[i][se]) for i in ids]
    bad = [(ids[a], ids[b]) for a in range(3) for b in range(a + 1, 3) if abs(v[a] - v[b]) > e[a] + e[b]]
    say(f"슬라이드 42 {k}: 폭 {max(v) - min(v):.4f} · ×1.5 = {1.5 * (max(v) - min(v)):.4f} · 표준오차 막대 안 닿는 쌍 {bad}")

# 슬라이드 53 · 시간 몫
say("슬라이드 53 실행 404.6 ÷ 힘장 최대 57 =", round(404.6 / 57, 2), "· quick ÷ standard =", round(32000 / 130000, 3))
Path(__file__).with_suffix(".txt").write_text("\n".join(out) + "\n", encoding="utf-8")
