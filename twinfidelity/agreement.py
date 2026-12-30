"""Agreement between two raters on the same judgments."""
from collections import Counter
from .scoring import score

ORDER = {"identical": 3, "coherent": 2, "weak": 1, "absent": 0, "contrary": 0}
LEVEL = {0.0: 0, 0.5: 1, 1.0: 2}


def _kappa(a, b, weights=None, cats=None):
    cats = cats or sorted(set(a) | set(b))
    n = len(a)
    idx = {c: i for i, c in enumerate(cats)}
    k = len(cats)
    obs = [[0] * k for _ in range(k)]
    for x, y in zip(a, b):
        obs[idx[x]][idx[y]] += 1
    ra = [sum(r) for r in obs]
    cb = [sum(obs[i][j] for i in range(k)) for j in range(k)]

    def w(i, j):
        if weights == "linear":
            return abs(i - j) / (k - 1) if k > 1 else 0
        return 0 if i == j else 1
    do = sum(w(i, j) * obs[i][j] for i in range(k) for j in range(k)) / n
    de = sum(w(i, j) * ra[i] * cb[j] for i in range(k) for j in range(k)) / n / n
    return 1 - do / de if de else None


def _alpha_ordinal(a, b):
    """Krippendorff's alpha, ordinal metric, two coders, no missing values."""
    vals = a + b
    freq = Counter(vals)
    cats = sorted(freq)
    n = len(vals)

    def delta(c, k):
        if c == k:
            return 0.0
        lo, hi = min(c, k), max(c, k)
        s = sum(freq[g] for g in cats if lo <= g <= hi) - (freq[lo] + freq[hi]) / 2
        return s * s
    do = sum(delta(x, y) for x, y in zip(a, b)) * 2 / n
    de = sum(freq[c] * freq[k] * delta(c, k) for c in cats for k in cats) / (n * (n - 1))
    return 1 - do / de if de else None


def rater_agreement(grades_1, grades_2):
    """grades_x: lists of grades for the same judgments, in the same order."""
    assert len(grades_1) == len(grades_2) and grades_1
    s1 = [score(g) for g in grades_1]
    s2 = [score(g) for g in grades_2]
    l1 = [LEVEL[x] for x in s1]
    l2 = [LEVEL[x] for x in s2]
    n = len(s1)
    return dict(
        n=n,
        same_grade=sum(x == y for x, y in zip(grades_1, grades_2)) / n,
        same_score=sum(x == y for x, y in zip(s1, s2)) / n,
        one_against_zero=sum(abs(x - y) == 1 for x, y in zip(s1, s2)) / n,
        same_strict=sum((x == 1) == (y == 1) for x, y in zip(s1, s2)) / n,
        weighted_kappa=_kappa(l1, l2, "linear", cats=[0, 1, 2]),
        krippendorff_alpha=_alpha_ordinal(l1, l2),
        rater2_lower=sum(ORDER[y] < ORDER[x] for x, y in zip(grades_1, grades_2)) / n,
        rater2_higher=sum(ORDER[y] > ORDER[x] for x, y in zip(grades_1, grades_2)) / n,
    )
