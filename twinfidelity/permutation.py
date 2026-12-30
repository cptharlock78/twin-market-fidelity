"""Exact permutation baseline for weighted coverage of critical problems.

Within each segment, the problems a twin population found and the number it labelled critical are
kept fixed; which problems carry the critical label is permuted over all combinations. The statistic is
the mean across segments of weighted coverage (strict), averaged over raters. The null distribution of
the mean is obtained exactly by convolving the per-segment distributions.
"""
from itertools import combinations
from collections import Counter
from statistics import mean
from .scoring import score, is_critical_hc, DEFAULT_TAU


def _segment_distribution(st, segment, condition, raters, tau):
    rep = st.report_of(segment, condition)
    ref_c = [c.code for c in st.population(segment, "reference", "problem") if is_critical_hc(c, tau)]
    if not ref_c:
        return None
    probs = st.population(segment, rep, "problem")
    k = sum(1 for c in probs if is_critical_hc(c, tau))
    per = []
    for r in raters:
        C = mean(score(st.matches_ref[(segment, r, code, rep)][1]) for code in ref_c)
        g = []
        for c in probs:
            m, gr = st.matches_twin[(segment, r, rep, c.code)]
            g.append(int(m in ref_c and gr in ("identical", "coherent")))
        per.append((C, g))
    n = len(ref_c)

    def W(idx):
        return mean(C * n / (n + sum(1 - g[i] for i in idx)) for C, g in per)
    observed = W([i for i, c in enumerate(probs) if is_critical_hc(c, tau)])
    dist = Counter(round(W(c), 9) for c in combinations(range(len(probs)), k))
    tot = sum(dist.values())
    return {v: f / tot for v, f in dist.items()}, observed


def permutation_test(st, condition, raters=None, tau=DEFAULT_TAU):
    raters = raters or st.raters
    segs = [d for d in (_segment_distribution(st, s, condition, raters, tau) for s in st.segments) if d]
    if not segs:
        return None
    m = len(segs)
    obs = mean(o for _, o in segs)
    total = {0.0: 1.0}
    for dist, _ in segs:
        nxt = Counter()
        for a, pa in total.items():
            for b, pb in dist.items():
                nxt[round(a + b, 7)] += pa * pb
        total = nxt
    null_mean = sum(v / m * p for v, p in total.items())
    p_value = sum(p for v, p in total.items() if v / m >= obs - 1e-6)
    return dict(segments=m, observed=obs, null_mean=null_mean, p_value=p_value)
