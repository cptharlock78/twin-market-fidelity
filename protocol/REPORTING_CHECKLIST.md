# Reporting checklist

Use this list when publishing results obtained with the protocol.

## Design
- [ ] Number of segments, type (B2B, B2C) and year of each study
- [ ] How segments were selected; any rule based on reference reports stated in full
- [ ] Number of people, interview-grounded twins and profile-based twins (or other conditions) per segment
- [ ] How twins were built and interviewed in each condition; whether the twin interview differs from the original
- [ ] Number of job and problem clusters per population
- [ ] Confidence threshold for "high confidence" (τ = 0.55, the same in every segment)

## Raters
- [ ] Who the raters and the arbiter were (model family or human), and who was blind to condition
- [ ] Blinding procedure and balance of the A/B assignment
- [ ] Arbitration rule as fixed in advance, number of judgments arbitrated, and outcome
- [ ] Agreement before arbitration in both directions: same grade, same score, 1-against-0, weighted κ, Krippendorff's α

## Results
- [ ] Coverage and reciprocal coverage, problems and jobs, at the strict, central and tolerant thresholds
- [ ] Ranges across segments and leave-one-out ranges
- [ ] Share of twin clusters with no trace among real people
- [ ] Critical problems: coverage, recovered as critical (high and any confidence), classification of twin critical problems with counts
- [ ] Weighted coverage (strict and tolerant) with the permutation baseline and p-value
- [ ] Precision, recall and F1 of critical labels
- [ ] Severity agreement: 2 × 2 tables and κ, direction of shifts
- [ ] Robustness: leave-one-segment-out, random subset, mismatched-segment control

## Limitations to state
- [ ] Few clusters per segment; few critical problems
- [ ] The reference is a sample and does not exhaust the market
- [ ] Severity labels are coded, not measured
- [ ] LLM raters, if no human calibration was made
- [ ] Weighted coverage does not reward correct critical labels
