"""Regenerate the 45 standardized factor loadings of Supplementary File 1 (Appendix A) with
NumPy's legacy generator, seed 42, and compare every one with the published value.

Writes compare.csv (published, generated, diff = published - generated) and exits non-zero
unless every loading, rounded to 3 decimals, equals the printed value.
"""

import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent

# (item prefix, number of items, mean, sd) in the order the draws are made
BLOCKS = [
    ("AID_F1", 9, 0.775, 0.040),   # AI Dependency, factor 1
    ("AID_F2", 6, 0.755, 0.040),   # AI Dependency, factor 2
    ("LH", 14, 0.755, 0.045),      # Learned Helplessness
    ("AIL", 12, 0.745, 0.045),     # AI Literacy
    ("IM", 4, 0.775, 0.030),       # Academic Intrinsic Motivation
]

np.random.seed(42)
generated = {}          # item -> (stream position, exact generated value)
pos = 0
for prefix, n, mean, sd in BLOCKS:
    values = np.random.normal(mean, sd, n)
    for k, v in enumerate(values):
        generated[f"{prefix}_{k + 1}"] = (pos + k, float(v))
    pos += n

# Cross-check: np.random.normal(mean, sd) = mean + sd * standard_normal() on the same stream
z = np.random.RandomState(42).standard_normal(pos)
pos = 0
for prefix, n, mean, sd in BLOCKS:
    for k in range(n):
        assert generated[f"{prefix}_{k + 1}"][1] == mean + sd * z[pos + k]
    pos += n

rows = list(csv.DictReader(open(HERE / "appendix_a_loadings.csv", encoding="utf-8")))
out, ok, per_block = [], 0, {}
for r in rows:
    item, printed = r["Item"], r["Loading"]
    position, gen = generated[item]
    published = float(printed)
    match = f"{gen:.3f}" == printed
    ok += match
    prefix = item.rsplit("_", 1)[0]
    per_block.setdefault(prefix, [0, 0])
    per_block[prefix][0] += match
    per_block[prefix][1] += 1
    d = published - gen
    out.append({
        "table": r["table"], "Item": item, "stream_position": position,
        "published": printed, "generated": repr(gen),
        "diff": "0" if d == 0 else f"{d:.2e}",
    })

with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)

pos = 0
for prefix, n, mean, sd in BLOCKS:
    k_ok, k_n = per_block[prefix]
    print(f"{prefix:7s} draws {pos}-{pos + n - 1}  normal({mean}, {sd}):  {k_ok} of {k_n} loadings reproduced")
    pos += n
worst = max(abs(float(o["published"]) - float(o["generated"])) for o in out)
print(f"largest |published - generated| before rounding: {worst:.6f} (half a printed unit is 0.0005)")
print(f"\n{ok} of {len(rows)} Appendix A loadings reproduced to the printed 3 decimals.")
sys.exit(0 if ok == len(rows) == 45 else 1)
