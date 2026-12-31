"""Similarity scores, coverage in both directions, critical-problem metrics.

All functions work on one rater at a time; final estimates average raters after arbitration.
"""
from statistics import mean

STRICT, CENTRAL, TOLERANT = "strict", "central", "tolerant"
DEFAULT_TAU = 0.55   # confidence threshold for "high confidence"


def score(grade, threshold=CENTRAL):
    """identical/coherent = 1; weak = 0.5 (central), 1 (tolerant), 0 (strict); contrary/absent = 0."""
    if grade in ("identical", "coherent"):
        return 1.0
    if grade == "weak":
        return {STRICT: 0.0, CENTRAL: 0.5, TOLERANT: 1.0}[threshold]
    return 0.0


def is_problem(c):
    return c.type == "problem"


def quadrant(c):
    if c.severity == "high":
        return "critical" if c.frequency == "often" else "crisis"
    return "annoyance" if c.frequency == "often" else "non-issue"


def is_critical(c):
    """Critical quadrant: high severity and frequent."""
    return is_problem(c) and quadrant(c) == "critical"


def is_critical_hc(c, tau=DEFAULT_TAU):
    """Critical with high confidence: the problems a team would put at the top of its roadmap."""
    return is_critical(c) and c.confidence is not None and c.confidence >= tau - 1e-9


def _mean(v):
    v = list(v)
    return mean(v) if v else None


def coverage(st, segment, condition, rater, type_="problem", threshold=CENTRAL, only=None):
    """Recovered by twins: mean score of the reference clusters against the twin report."""
    rep = st.report_of(segment, condition)
    refs = [c for c in st.population(segment, "reference", type_) if only is None or only(c)]
    return _mean(score(st.matches_ref[(segment, rater, c.code, rep)][1], threshold) for c in refs)


def reciprocal_coverage(st, segment, condition, rater, type_="problem", threshold=CENTRAL):
    """Confirmed by real people: mean score of the twin clusters against the reference."""
    rep = st.report_of(segment, condition)
    return _mean(score(st.matches_twin[(segment, rater, rep, c.code)][1], threshold)
                 for c in st.population(segment, rep, type_))


def critical_metrics(st, segment, condition, rater, tau=DEFAULT_TAU):
    """Metrics on critical problems with high confidence (see PROTOCOL.md, section 4.3-4.4).

    Returns None for weighted measures when the reference has no critical problem.
    """
    rep = st.report_of(segment, condition)
    ref_c = [c for c in st.population(segment, "reference", "problem") if is_critical_hc(c, tau)]
    twins = st.population(segment, rep, "problem")
    tw_c = [c for c in twins if is_critical_hc(c, tau)]

    def mt(c):
        return st.matches_twin[(segment, rater, rep, c.code)]

    def good(c):
        m, g = mt(c)
        return m != "-" and g in ("identical", "coherent") and is_critical_hc(st.cluster(segment, "reference", m), tau)

    classes = []
    for c in tw_c:
        m, g = mt(c)
        if good(c):
            classes.append("critical_high_confidence")
        elif m == "-" or g in ("contrary", "absent"):
            classes.append("absent")
        elif is_critical(st.cluster(segment, "reference", m)):
            classes.append("critical_low_confidence")
        else:
            classes.append("present_not_critical")
    out = dict(n_ref_critical=len(ref_c), n_twin_critical=len(tw_c), twin_critical_classes=classes)
    if not ref_c:
        return out | dict(coverage=None, recovered_hc=None, recovered_any=None,
                          weighted_strict=None, weighted_tolerant=None)
    C = mean(score(st.matches_ref[(segment, rater, c.code, rep)][1]) for c in ref_c)
    n = len(ref_c)
    extra_s = sum(1 for k in classes if k != "critical_high_confidence")
    extra_t = sum(1 for k in classes if k in ("present_not_critical", "absent"))

    def recovered(c, test):
        return any(mt(t)[0] == c.code and mt(t)[1] in ("identical", "coherent") and test(t) for t in twins)

    return out | dict(
        coverage=C,
        recovered_hc=mean(recovered(c, lambda t: is_critical_hc(t, tau)) for c in ref_c),
        recovered_any=mean(recovered(c, is_critical) for c in ref_c),
        weighted_strict=C * n / (n + extra_s),
        weighted_tolerant=C * n / (n + extra_t),
    )


def critical_f1(st, segments, condition, rater, tau=DEFAULT_TAU):
    """Precision, recall and F1 of the critical-with-high-confidence labels in the twin reports, pooled over segments.

    Complements weighted coverage, which does not reward correct critical labels (PROTOCOL.md, 4.4).
    """
    tp = fp = fn = 0
    for s in segments:
        rep = st.report_of(s, condition)
        ref_c = {c.code for c in st.population(s, "reference", "problem") if is_critical_hc(c, tau)}
        hits = set()
        for c in st.population(s, rep, "problem"):
            if not is_critical_hc(c, tau):
                continue
            m, g = st.matches_twin[(s, rater, rep, c.code)]
            if m in ref_c and g in ("identical", "coherent"):
                hits.add(m)
            else:
                fp += 1
        tp += len(hits)
        fn += len(ref_c - hits)
    p = tp / (tp + fp) if tp + fp else 0.0
    r = tp / (tp + fn) if tp + fn else 0.0
    return dict(precision=p, recall=r, f1=2 * p * r / (p + r) if p + r else 0.0)


def severity_agreement(st, segments, condition, rater, min_grade="weak"):
    """2x2 table of severity (high/low) for matched problem pairs and Cohen's kappa."""
    ok = {"weak": ("identical", "coherent", "weak"), "coherent": ("identical", "coherent")}[min_grade]
    t = {("high", "high"): 0, ("high", "low"): 0, ("low", "high"): 0, ("low", "low"): 0}
    for s in segments:
        rep = st.report_of(s, condition)
        for c in st.population(s, "reference", "problem"):
            m, g = st.matches_ref[(s, rater, c.code, rep)]
            if m != "-" and g in ok:
                t[(c.severity, st.cluster(s, rep, m).severity)] += 1
    n = sum(t.values())
    if not n:
        return dict(table=t, n=0, agreement=None, kappa=None)
    po = (t[("high", "high")] + t[("low", "low")]) / n
    pa = (t[("high", "high")] + t[("high", "low")]) / n
    pb = (t[("high", "high")] + t[("low", "high")]) / n
    pe = pa * pb + (1 - pa) * (1 - pb)
    return dict(table=t, n=n, agreement=po, kappa=(po - pe) / (1 - pe) if pe < 1 else None)


def segment_summary(st, segment, condition, rater, tau=DEFAULT_TAU):
    row = {}
    for type_ in ("problem", "job"):
        for th in (STRICT, CENTRAL, TOLERANT):
            row[f"{type_}_recovered_{th}"] = coverage(st, segment, condition, rater, type_, th)
            row[f"{type_}_confirmed_{th}"] = reciprocal_coverage(st, segment, condition, rater, type_, th)
    cm = critical_metrics(st, segment, condition, rater, tau)
    row.update({f"critical_{k}": v for k, v in cm.items()})
    return row


def study_summary(st, condition, raters=None, tau=DEFAULT_TAU):
    """Mean across segments of the mean across raters (each segment weighs the same)."""
    raters = raters or st.raters
    per_seg = {s: [segment_summary(st, s, condition, r, tau) for r in raters] for s in st.segments}
    keys = [k for k in per_seg[st.segments[0]][0] if not k.endswith("classes")]
    out = {}
    for k in keys:
        vals = []
        for s in st.segments:
            v = [row[k] for row in per_seg[s] if row[k] is not None]
            if v:
                vals.append(mean(v))
        out[k] = mean(vals) if vals else None
    return out, per_seg
