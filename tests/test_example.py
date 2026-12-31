"""Run with:  python -m pytest tests   (or simply: python tests/test_example.py)"""
import csv, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from twinfidelity import load_study, apply_arbitration, study_summary, rater_agreement, select_for_arbitration
from twinfidelity.scoring import score
from twinfidelity.arbitration import median_grade

EX = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "example", "data")


def test_scores():
    assert score("identical") == score("coherent") == 1
    assert score("weak") == 0.5 and score("weak", "strict") == 0 and score("weak", "tolerant") == 1
    assert score("absent") == score("contrary") == 0


def test_median():
    assert median_grade("coherent", "absent", "weak") == "weak"
    assert median_grade("coherent", "weak", "coherent") == "coherent"


def test_arbitration_keeps_cluster():
    """A rater who matched nothing takes the other's cluster when the median grade is a match."""
    st = load_study(EX)
    s, _, rep, code = next(k for k in sorted(st.matches_twin) if k[3] == "P1")
    st.matches_twin[(s, "r1", rep, code)] = ("P1", "coherent")
    st.matches_twin[(s, "r2", rep, code)] = ("-", "absent")
    row = dict(segment=s, direction="twin", report=rep, code=code, arbiter_grade="identical", arbiter_cluster="P1")
    for order in (("r1", "r2"), ("r2", "r1")):
        apply_arbitration(st, *order, [row])
        assert st.matches_twin[(s, "r1", rep, code)] == st.matches_twin[(s, "r2", rep, code)] == ("P1", "coherent")
        st.matches_twin[(s, "r2", rep, code)] = ("-", "absent")


def test_agreement_perfect():
    g = ["identical", "weak", "absent", "coherent"]
    m = rater_agreement(g, g)
    assert m["same_grade"] == 1 and abs(m["krippendorff_alpha"] - 1) < 1e-9


def test_example_pipeline():
    st = load_study(EX)
    assert len(select_for_arbitration(st, "r1", "r2", seed=1)) == 2
    with open(os.path.join(EX, "arbitration.csv")) as f:
        apply_arbitration(st, "r1", "r2", list(csv.DictReader(f)))
    real, _ = study_summary(st, "real")
    synth, _ = study_summary(st, "synthetic")
    assert real["problem_recovered_central"] > synth["problem_recovered_central"]
    assert abs(real["critical_coverage"] - 1.0) < 1e-9


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn(); print("ok", name)
