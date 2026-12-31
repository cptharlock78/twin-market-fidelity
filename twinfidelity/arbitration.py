"""Selecting judgments for blind arbitration and resolving them by the median of three grades."""
import random
from .scoring import score, is_critical_hc, DEFAULT_TAU

ORDER = {"identical": 3, "coherent": 2, "weak": 1, "absent": 0, "contrary": 0}


def select_for_arbitration(st, rater_1, rater_2, tau=DEFAULT_TAU, seed=0):
    """Rule fixed in advance (PROTOCOL.md, 5.3). Returns rows for the arbiter, proposals in random order."""
    rnd = random.Random(seed)
    rows = []

    def check(direction, s, rep, code, p1, p2, critical):
        a, b = score(p1[1]), score(p2[1])
        reasons = []
        if abs(a - b) == 1:
            reasons.append("one against zero")
        if critical and a != b:
            reasons.append("critical problem")
        if p1[0] != "-" and p2[0] != "-" and p1[0] != p2[0] and min(a, b) == 1:
            reasons.append("different clusters, both identical or coherent")
        if reasons:
            first = rnd.random() < 0.5
            q1, q2 = (p1, p2) if first else (p2, p1)
            rows.append(dict(segment=s, direction=direction, report=rep, code=code,
                             proposal_1_cluster=q1[0], proposal_1_grade=q1[1],
                             proposal_2_cluster=q2[0], proposal_2_grade=q2[1],
                             _rater_of_proposal_1=rater_1 if first else rater_2, _reasons="; ".join(reasons)))

    for (s, r, code, rep), p1 in sorted(st.matches_ref.items()):
        if r != rater_1:
            continue
        p2 = st.matches_ref[(s, rater_2, code, rep)]
        check("ref", s, rep, code, p1, p2, is_critical_hc(st.cluster(s, "reference", code), tau))
    for (s, r, rep, code), p1 in sorted(st.matches_twin.items()):
        if r != rater_1:
            continue
        p2 = st.matches_twin[(s, rater_2, rep, code)]
        check("twin", s, rep, code, p1, p2, False)
    return rows


def median_grade(g1, g2, ga):
    """Median on identical > coherent > weak > absent/contrary."""
    return sorted([g1, g2, ga], key=lambda g: ORDER[g])[1]


def apply_arbitration(st, rater_1, rater_2, arbitration_rows):
    """arbitration_rows: dicts with segment, direction, report, code, arbiter_grade, arbiter_cluster.

    Both raters receive the median grade; the cluster is the arbiter's when its grade is the median,
    otherwise the rater's own, or the other rater's if this rater matched none. Returns the study with resolved matches (in place).
    """
    for r in arbitration_rows:
        s, d, rep, code = r["segment"], r["direction"], r["report"], r["code"]
        ga, ca = r["arbiter_grade"].strip().lower(), (r.get("arbiter_cluster") or "-").strip()
        key = (lambda rater: (s, rater, code, rep)) if d == "ref" else (lambda rater: (s, rater, rep, code))
        table = st.matches_ref if d == "ref" else st.matches_twin
        g1, g2 = table[key(rater_1)][1], table[key(rater_2)][1]
        med = median_grade(g1, g2, ga)
        c1, c2 = table[key(rater_1)][0], table[key(rater_2)][0]
        for rater, own, other in ((rater_1, c1, c2), (rater_2, c2, c1)):
            cl = ca if ORDER[ga] == ORDER[med] else (own if own != "-" else other)
            table[key(rater)] = ("-" if med == "absent" else cl, med)
    return st
