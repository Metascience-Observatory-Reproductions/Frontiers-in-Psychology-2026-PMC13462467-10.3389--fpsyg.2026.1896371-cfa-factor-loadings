"""Consistency checks on the Appendix A loadings that need no random-number generator.

Compares the 45 published loadings (appendix_a_loadings.csv) with the summaries the article
reports in section 5.4 (Measurement model), Table 4 (model fit) and Table 5 (reliability and
convergent validity).
"""

import csv
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(HERE / "appendix_a_loadings.csv", encoding="utf-8")))


def loadings(*prefixes):
    return np.array([float(r["Loading"]) for r in rows if r["Item"].rsplit("_", 1)[0] in prefixes])


CONSTRUCTS = {   # construct: item prefixes in Appendix A
    "AI Dependency": ("AID_F1", "AID_F2"),
    "Learned Helplessness": ("LH",),
    "AI Literacy": ("AIL",),
    "Intrinsic Motivation": ("IM",),
}
# Section 5.4: "Factor loadings varied between 0.678 and 0.838 for AI Dependency (M = 0.769), ..."
TEXT_RANGE = {
    "AI Dependency": (0.678, 0.838, 0.769),
    "Learned Helplessness": (0.691, 0.821, 0.737),
    "AI Literacy": (0.657, 0.828, 0.735),
    "Intrinsic Motivation": (0.731, 0.780, 0.762),
}
# Table 5: CR and AVE
TABLE5 = {
    "AI Dependency": (0.912, 0.574, 0.758),
    "Learned Helplessness": (0.908, 0.568, 0.754),
    "AI Literacy": (0.896, 0.551, 0.742),
    "Intrinsic Motivation": (0.864, 0.614, 0.784),
}

print(f"Appendix A: {len(rows)} items, "
      + ", ".join(f"{c} {len(loadings(*p))}" for c, p in CONSTRUCTS.items()))

print("\n1. Range and mean of each construct's loadings: Appendix A vs section 5.4 text")
for c, p in CONSTRUCTS.items():
    lam = loadings(*p)
    lo, hi, m = TEXT_RANGE[c]
    same = (lam.min() == lo and lam.max() == hi and round(lam.mean(), 3) == m)
    print(f"   {c:21s} appendix {lam.min():.3f}-{lam.max():.3f}, M = {lam.mean():.4f};"
          f"  text {lo:.3f}-{hi:.3f}, M = {m:.3f}  -> {'agree' if same else 'DIFFER'}")

print("\n2. Composite reliability and AVE recomputed from the Appendix A loadings vs Table 5")
print("   CR = (sum l)^2 / ((sum l)^2 + sum(1 - l^2)),  AVE = mean(l^2)")
for c, p in CONSTRUCTS.items():
    lam = loadings(*p)
    s = lam.sum()
    cr = s ** 2 / (s ** 2 + (1 - lam ** 2).sum())
    ave = (lam ** 2).mean()
    t_cr, t_ave, t_sq = TABLE5[c]
    print(f"   {c:21s} from loadings CR {cr:.3f}, AVE {ave:.3f};  Table 5 CR {t_cr:.3f}, AVE {t_ave:.3f}"
          f"  (CR diff {cr - t_cr:+.3f}, AVE diff {ave - t_ave:+.3f})")
for name, pre in (("AID factor 1", ("AID_F1",)), ("AID factor 2", ("AID_F2",))):
    lam = loadings(*pre)
    s = lam.sum()
    print(f"   {name:21s} from loadings CR {s**2 / (s**2 + (1 - lam**2).sum()):.3f}, AVE {(lam**2).mean():.3f}")

print("\n3. Table 5's own sqrt(AVE) column against its AVE column")
for c, (t_cr, t_ave, t_sq) in TABLE5.items():
    print(f"   {c:21s} sqrt({t_ave:.3f}) = {np.sqrt(t_ave):.3f}; printed {t_sq:.3f}")

lam = loadings(*sum(CONSTRUCTS.values(), ()))
outside = int(((lam < 0.71) | (lam > 0.83)).sum())
print("\n4. Section 5.4 also says \"CR values ranged from 0.864 to 0.912 and factor loadings from 0.71 to 0.83\"")
print(f"   Appendix A: loadings {lam.min():.3f}-{lam.max():.3f}; {outside} of {len(lam)} lie outside 0.71-0.83")

print("\n5. Degrees of freedom of the measurement model (Table 4: chi2(318) = 624.31, chi2/df = 1.963)")
print(f"   624.31 / 318 = {624.31 / 318:.3f}")
p = len(rows)
moments = p * (p + 1) // 2
for k, label in ((4, "4 correlated factors (AID as one factor)"), (5, "5 correlated factors (AID as two)")):
    free = p + p + k * (k - 1) // 2   # free loadings (one per item, factor variances fixed), error variances, covariances
    print(f"   {p} items, {label}: {moments} moments - {free} parameters = df {moments - free}")
for q in range(10, 60):
    if q * (q + 1) // 2 - (2 * q + 6) == 318:
        print(f"   df 318 is the count for a {q}-item model on 4 correlated factors")
