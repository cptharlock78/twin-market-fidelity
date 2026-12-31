# Evaluation protocol: cluster-level fidelity of human digital twins

Version 1.0 · December 2026

This protocol measures whether populations of human digital twins reproduce the structure of a real market: its jobs-to-be-done and its problems, together with how much each problem weighs. The unit of analysis is the **segment**, and the objects compared are the **clusters** that a market validation study produces, not individual answers.

The protocol is tool-agnostic. It needs, for each segment, three reports coded with the same pipeline and the same cluster format.

## 1. Study design

### 1.1 Three populations per segment

| Population | What it is | Role |
| --- | --- | --- |
| Reference | Real people interviewed in a market study | Baseline |
| Twin population A | Digital twins of the segment, built and interviewed in one condition | Compared with the baseline |
| Twin population B | Digital twins of the segment, built and interviewed in another condition | Compared with the baseline |

Typical conditions are *interview-grounded twins* (one twin per interviewee, built from that person's transcript and then interviewed again with a different protocol) and *profile-based twins* (built from a description of the segment only). The protocol compares any two conditions.

### 1.2 Segments

- Draw segments at random from the pool available, or state the selection rule. A rule may use the reference reports (for example "at least one critical problem") but never the twin results.
- Report the year of each study. Older studies are a harder test and show whether twins reconstruct past markets.
- Keep the reference interviews and the twin interviews independent: the twin interview should not reuse the original questions.

### 1.3 Clusters and severity

Each report groups its material into:

- **Job clusters**: what people are trying to get done.
- **Problem clusters**: what blocks them. Each carries a severity profile:
  - **Severity**: high when the problem blocks an important job, low otherwise.
  - **Frequency**: often or rarely, induced from the statements (evidence points) behind the cluster.
  - **Confidence**: share of interviewees (or twins) in whom the problem appears. High from a threshold τ = 0.55, the same for every segment.

Severity and frequency define four quadrants:

| | Often | Rarely |
| --- | --- | --- |
| **High severity** | Critical | Crisis |
| **Low severity** | Annoyance | Non-issue |

A **critical problem with high confidence** is critical and has confidence ≥ τ: the problems a team would put at the top of its roadmap.

## 2. The judgment

Every measure rests on one judgment: how similar a cluster is to its closest counterpart **of the same type** (job with job, problem with problem) in another report. Raters read the title and the items of each cluster; they compare clusters as already extracted and do not re-code themes from raw text.

| Grade | Meaning |
| --- | --- |
| Identical | Same functional content, possibly in other words |
| Coherent | Same function with a different scope or emphasis, or spread over several clusters |
| Weak | A related theme: different cause, or an indirect or partial trace |
| Contrary | The opposite position |
| Absent | No trace |

Rules:

- If a theme is spread over several clusters, the rater picks the one holding most of it and grades at most Coherent.
- A reference job that appears in the other report only among problems gets no cluster ("-") and grade Weak.
- With no cluster ("-") the grade can only be Absent, Weak or Contrary.

Each judgment is made in **two directions**:

- **Recovered by twins** (reference → twins): for each reference cluster, the closest twin cluster and its grade. *Is anything missing from the simulated market?*
- **Confirmed by real people** (twins → reference): for each twin cluster, the closest reference cluster and its grade. *Does the simulated market contain anything that does not exist?*

## 3. Scores and thresholds

| Threshold | Identical, Coherent | Weak | Contrary, Absent |
| --- | --- | --- | --- |
| Strict | 1 | 0 | 0 |
| Central (main estimate) | 1 | 0.5 | 0 |
| Tolerant | 1 | 1 | 0 |

Report the three side by side. Strict asks for the same scope; tolerant asks whether the theme is there at all.

## 4. Measures

All measures are computed per segment and rater, averaged over raters, then averaged across segments, so that each segment weighs the same.

### 4.1 Coverage (recovered by twins)

Mean score of the reference clusters against the twin report, separately for problems and jobs.

### 4.2 Reciprocal coverage (confirmed by real people)

Mean score of the twin clusters against the reference. Its complement at the tolerant threshold is the share of twin clusters with **no trace at all** among real people. A cluster without a counterpart is not necessarily an error, since a small sample does not exhaust a market: read this as an upper bound on the risk of chasing problems that do not exist.

### 4.3 Critical problems

- **Coverage of critical problems**: central coverage restricted to the reference's critical problems with high confidence.
- **Recovered as critical**: share of those problems matched (Identical or Coherent) by a twin problem that is itself critical with high confidence; in a tolerant version, critical at any confidence.
- **Classification of the critical problems in the twin report** (critical, high confidence). Each is, among real people:
  1. critical with high confidence (correct);
  2. critical with low confidence;
  3. present but not critical;
  4. absent.

### 4.4 Coverage weighted by extra critical problems

Each extra critical problem counts as a missed one:

```
weighted coverage = C × N_ref / (N_ref + N_extra)
```

C is the coverage of the reference's critical problems, N_ref their number, N_extra the twin critical problems (high confidence) that do not match a reference critical problem with high confidence. In the tolerant version, N_extra excludes problems that are critical with low confidence in the reference. Defined only for segments whose reference has at least one critical problem.

**Limitation.** This measure penalises extra critical labels but does not reward correct ones: a twin population that labels nothing as critical scores C. Use it together with the permutation baseline (4.5), which keeps the number of labels fixed, and with precision, recall and F1 of the critical labels (4.6). Do not use it alone to compare a correction that removes labels.

### 4.5 Permutation baseline

Within each segment, keep fixed the problems in the twin report and the number coded as critical; permute which ones carry the label, over all combinations. The statistic is the mean across segments of weighted coverage (strict), averaged over raters. The exact null distribution of the mean is obtained by convolving the per-segment distributions; the one-sided p-value is the probability of a mean at least as high as observed. At the baseline, a simulated market contains the right problems, but their severity is no better than a random assignment.

### 4.6 Critical labels: precision, recall, F1

Pooled over segments: a true positive is a reference critical problem (high confidence) matched (Identical or Coherent) by a twin critical problem (high confidence).

### 4.7 Severity agreement

For matched problems (at least Weak), the 2 × 2 table of severity (high/low) among real people and twins, with Cohen's κ. Report the direction of shifts (low → high and high → low). Repeat for frequency, confidence level and the combined label "critical with high confidence".

## 5. Raters, blinding and arbitration

### 5.1 Two independent raters

Two raters grade every judgment in both directions. Language models from different families are acceptable; a human calibration on a subsample strengthens the result.

### 5.2 Blinding

At least the second rater works blind to condition: the two twin reports are labelled A and B, with a random assignment balanced across segments. The key stays with the study owner. Remove from the material any word that reveals the condition.

### 5.3 Arbitration rule (fixed before seeing the results)

A judgment goes to a third, blind arbiter (from another model family, or a human) when:

1. one rater scores 1 and the other 0 at the central threshold; or
2. the reference cluster is a critical problem with high confidence and the two grades differ; or
3. the raters chose different clusters while both grading the match Identical or Coherent.

The arbiter sees both proposals in random order, without knowing which rater gave which, and gives its own grade and cluster.

**Resolution:** the final grade is the median of the three grades on Identical > Coherent > Weak > Absent (Contrary counts as Absent). The cluster is the arbiter's when its grade is the median, otherwise the rater's own, or the other rater's if this rater matched none. Judgments not arbitrated differ by half a point at most and enter the estimates as the mean of the two raters.

### 5.4 Agreement

Report agreement on the independent judgments, **before** arbitration, for each direction: same grade, same score (central), share of 1-against-0, same strict outcome, weighted κ (linear, on the three central levels) and Krippendorff's α (ordinal). α ≥ 0.667 supports tentative conclusions; α ≥ 0.8 indicates reliable data. Agreement after arbitration is higher by construction and is not an independent measure.

## 6. Robustness checks

- **Leave-one-segment-out** range of the main measures.
- **Random subset**: if segments were added on a rule, report results on the randomly drawn subset as well.
- **Mismatched-segment control**: pair each segment A at random with a segment B of a **different sector**, and grade, with the same method, the reference clusters of B against (a) the twin reports of A and (b) the reference report of A. Coverage from the wrong segment shows how much of the main result comes from generic content; the reference-to-reference coverage shows how much markets overlap anyway. In the code, a pair is handled as a pseudo-segment whose reference is B's and whose reports are A's.

## 7. Reporting

See [REPORTING_CHECKLIST.md](REPORTING_CHECKLIST.md).
