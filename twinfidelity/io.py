"""Loading the tidy CSV files that describe a study.

Files (all UTF-8, comma separated, header in the first row):

clusters.csv      segment, population, code, type, title, severity, frequency, confidence
                  population: reference | A | B
                  type: job | problem ; severity: high | low ; frequency: often | rarely
                  confidence: share of interviewees (or twins) in whom the problem appears, 0-1
                  severity, frequency and confidence are required for problems only.
key.csv           segment, report, condition      (report: A | B ; condition: e.g. real | synthetic)
matches_ref.csv   segment, rater, ref_code, report, match_code, grade
matches_twin.csv  segment, rater, report, twin_code, match_code, grade
                  match_code: code of the most similar cluster of the same type, or "-"
                  grade: identical | coherent | weak | contrary | absent
"""
import csv
from dataclasses import dataclass, field

GRADES = ("identical", "coherent", "weak", "contrary", "absent")


@dataclass(frozen=True)
class Cluster:
    segment: str
    population: str
    code: str
    type: str
    title: str = ""
    severity: str | None = None
    frequency: str | None = None
    confidence: float | None = None


@dataclass
class Study:
    clusters: dict = field(default_factory=dict)     # (segment, population, code) -> Cluster
    key: dict = field(default_factory=dict)          # (segment, report) -> condition
    matches_ref: dict = field(default_factory=dict)  # (segment, rater, ref_code, report) -> (match_code, grade)
    matches_twin: dict = field(default_factory=dict) # (segment, rater, report, twin_code) -> (match_code, grade)

    @property
    def segments(self):
        return sorted({k[0] for k in self.clusters})

    @property
    def raters(self):
        return sorted({k[1] for k in self.matches_ref} | {k[1] for k in self.matches_twin})

    def report_of(self, segment, condition):
        for (s, r), c in self.key.items():
            if s == segment and c == condition:
                return r
        raise KeyError(f"no report for {segment}/{condition}")

    def conditions(self):
        return sorted(set(self.key.values()))

    def population(self, segment, population, type_=None):
        return [c for (s, p, _), c in sorted(self.clusters.items())
                if s == segment and p == population and (type_ is None or c.type == type_)]

    def cluster(self, segment, population, code):
        return self.clusters[(segment, population, code)]


def _norm_grade(g):
    g = (g or "").strip().lower()
    aliases = {"identica": "identical", "coerente": "coherent", "debole": "weak",
               "contraria": "contrary", "assente": "absent"}
    g = aliases.get(g, g)
    if g not in GRADES:
        raise ValueError(f"unknown grade: {g!r}")
    return g


def _rows(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        return [{k.strip(): (v or "").strip() for k, v in r.items()} for r in csv.DictReader(f)]


def load_study(folder):
    st = Study()
    for r in _rows(f"{folder}/clusters.csv"):
        conf = r.get("confidence")
        c = Cluster(r["segment"], r["population"], r["code"], r["type"].lower(), r.get("title", ""),
                    (r.get("severity") or None) and r["severity"].lower(),
                    (r.get("frequency") or None) and r["frequency"].lower(),
                    float(conf) if conf else None)
        st.clusters[(c.segment, c.population, c.code)] = c
    for r in _rows(f"{folder}/key.csv"):
        st.key[(r["segment"], r["report"])] = r["condition"].lower()
    for r in _rows(f"{folder}/matches_ref.csv"):
        st.matches_ref[(r["segment"], r["rater"], r["ref_code"], r["report"])] = (r["match_code"] or "-", _norm_grade(r["grade"]))
    for r in _rows(f"{folder}/matches_twin.csv"):
        st.matches_twin[(r["segment"], r["rater"], r["report"], r["twin_code"])] = (r["match_code"] or "-", _norm_grade(r["grade"]))
    _validate(st)
    return st


def _validate(st):
    errors = []
    for (s, rater, code, rep), (m, g) in st.matches_ref.items():
        ref = st.clusters.get((s, "reference", code))
        if ref is None:
            errors.append(f"{s} {rater}: unknown reference cluster {code}")
            continue
        if m != "-":
            tw = st.clusters.get((s, rep, m))
            if tw is None:
                errors.append(f"{s} {rater}: {code} matched to unknown cluster {rep}/{m}")
            elif tw.type != ref.type:
                errors.append(f"{s} {rater}: {code} matched to a cluster of another type")
        elif g in ("identical", "coherent"):
            errors.append(f"{s} {rater}: {code} has no match but grade {g}")
    for (s, rater, rep, code), (m, g) in st.matches_twin.items():
        if (s, rep, code) not in st.clusters:
            errors.append(f"{s} {rater}: unknown twin cluster {rep}/{code}")
        if m != "-" and (s, "reference", m) not in st.clusters:
            errors.append(f"{s} {rater}: {rep}/{code} matched to unknown reference cluster {m}")
        elif m == "-" and g in ("identical", "coherent"):
            errors.append(f"{s} {rater}: {rep}/{code} has no match but grade {g}")
    if errors:
        raise ValueError("invalid study:\n" + "\n".join(errors))
