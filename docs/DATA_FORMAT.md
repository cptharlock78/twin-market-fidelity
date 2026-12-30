# Data format

A study is a folder of CSV files (UTF-8, comma separated, header in the first row). See `example/data/` for a complete example.

## clusters.csv
| Column | Values |
| --- | --- |
| segment | segment code, e.g. `EX01` |
| population | `reference`, `A` or `B` |
| code | `J1, J2…` for jobs, `P1, P2…` for problems |
| type | `job` or `problem` |
| title | cluster title (optional for the computations) |
| severity | `high` or `low` (problems only) |
| frequency | `often` or `rarely` (problems only) |
| confidence | share of interviewees or twins, 0–1 (problems only) |

## key.csv (private until the analysis)
`segment, report, condition` — which condition each label A/B stands for in each segment.

## matches_ref.csv (recovered by twins)
`segment, rater, ref_code, report, match_code, grade` — one row per reference cluster, report and rater. `match_code` is a cluster of the same type in that report, or `-`.

## matches_twin.csv (confirmed by real people)
`segment, rater, report, twin_code, match_code, grade` — one row per twin cluster and rater. `match_code` is a reference cluster of the same type, or `-`.

Grades: `identical`, `coherent`, `weak`, `contrary`, `absent` (the Italian equivalents are also accepted).

## arbitration.csv
`segment, direction, report, code, arbiter_grade, arbiter_cluster` — `direction` is `ref` or `twin`; `code` is the reference code (`ref`) or the twin code (`twin`).

## Converting rater grids
The rater kit uses one wide grid per segment (`match_A, grade_A, match_B, grade_B` for reference clusters; `match_reference, grade` for report clusters). Each row of the first grid gives two rows of `matches_ref.csv` (reports A and B); each row of the second gives one row of `matches_twin.csv`.
