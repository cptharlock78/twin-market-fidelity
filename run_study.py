"""Command-line entry point.

  python run_study.py STUDY_FOLDER                     # report per rater and averaged
  python run_study.py STUDY_FOLDER --select r1 r2      # write arbitration_requests.csv (+ private key)
  python run_study.py STUDY_FOLDER --arbitrate r1 r2   # apply STUDY_FOLDER/arbitration.csv, then report
"""
import argparse, csv
from twinfidelity import (load_study, study_summary, rater_agreement, select_for_arbitration,
                          apply_arbitration, permutation_test)
from twinfidelity.scoring import severity_agreement, critical_f1, DEFAULT_TAU


def pct(v):
    return "  n/a" if v is None else f"{v*100:5.0f}%"


def agreement(st, r1, r2):
    out = {}
    for name, table, keyf in (("recovered by twins", st.matches_ref, lambda k, r: (k[0], r, k[2], k[3])),
                              ("confirmed by real people", st.matches_twin, lambda k, r: (k[0], r, k[2], k[3]))):
        ks = sorted(k for k in table if k[1] == r1)
        out[name] = rater_agreement([table[k][1] for k in ks], [table[keyf(k, r2)][1] for k in ks])
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("folder")
    ap.add_argument("--select", nargs=2, metavar=("R1", "R2"))
    ap.add_argument("--arbitrate", nargs=2, metavar=("R1", "R2"))
    ap.add_argument("--tau", type=float, default=DEFAULT_TAU)
    a = ap.parse_args()
    st = load_study(a.folder)

    if a.select:
        rows = select_for_arbitration(st, *a.select)
        pub = ["segment", "direction", "report", "code", "proposal_1_cluster", "proposal_1_grade",
               "proposal_2_cluster", "proposal_2_grade"]
        with open(f"{a.folder}/arbitration_requests.csv", "w", newline="") as f:
            w = csv.writer(f); w.writerow(pub + ["arbiter_grade", "arbiter_cluster", "reason_in_words"])
            for r in rows:
                w.writerow([r[k] for k in pub] + ["", "", ""])
        with open(f"{a.folder}/arbitration_key_PRIVATE.csv", "w", newline="") as f:
            w = csv.writer(f); w.writerow(["segment", "direction", "report", "code", "rater_of_proposal_1", "reasons"])
            for r in rows:
                w.writerow([r["segment"], r["direction"], r["report"], r["code"], r["_rater_of_proposal_1"], r["_reasons"]])
        print(f"{len(rows)} judgments selected for arbitration")
        return

    if a.arbitrate:
        print("Agreement before arbitration")
        for name, m in agreement(st, *a.arbitrate).items():
            print(f"  {name:26s} n={m['n']:3d}  same grade {pct(m['same_grade'])}  same score {pct(m['same_score'])}"
                  f"  weighted kappa {m['weighted_kappa']:.2f}  alpha {m['krippendorff_alpha']:.2f}")
        with open(f"{a.folder}/arbitration.csv", newline="", encoding="utf-8-sig") as f:
            rows = list(csv.DictReader(f))
        apply_arbitration(st, *a.arbitrate, rows)
        print(f"  {len(rows)} judgments arbitrated (median of three grades)\n")

    for cond in st.conditions():
        s, _ = study_summary(st, cond, tau=a.tau)
        print(f"== {cond}  (mean across {len(st.segments)} segments, mean of raters)")
        print("  problems  recovered  strict/central/tolerant:", *(pct(s[f'problem_recovered_{t}']) for t in ('strict', 'central', 'tolerant')))
        print("            confirmed  strict/central/tolerant:", *(pct(s[f'problem_confirmed_{t}']) for t in ('strict', 'central', 'tolerant')))
        print("  jobs      recovered  strict/central/tolerant:", *(pct(s[f'job_recovered_{t}']) for t in ('strict', 'central', 'tolerant')))
        print("            confirmed  strict/central/tolerant:", *(pct(s[f'job_confirmed_{t}']) for t in ('strict', 'central', 'tolerant')))
        print("  critical  coverage", pct(s['critical_coverage']), " recovered as critical (high conf / any)",
              pct(s['critical_recovered_hc']), pct(s['critical_recovered_any']))
        print("            weighted coverage strict / tolerant", pct(s['critical_weighted_strict']), pct(s['critical_weighted_tolerant']))
        p = permutation_test(st, cond, tau=a.tau)
        if p:
            print(f"            permutation baseline {pct(p['null_mean'])}  p = {p['p_value']:.4f}  ({p['segments']} segments)")
        for r in st.raters:
            f1 = critical_f1(st, st.segments, cond, r, a.tau)
            sv = severity_agreement(st, st.segments, cond, r)
            k = "n/a" if sv['kappa'] is None else f"{sv['kappa']:.2f}"
            print(f"  rater {r}: critical labels P/R/F1 {f1['precision']:.2f}/{f1['recall']:.2f}/{f1['f1']:.2f}"
                  f"   severity kappa on {sv['n']} matched problems {k}")
        print()


if __name__ == "__main__":
    main()
