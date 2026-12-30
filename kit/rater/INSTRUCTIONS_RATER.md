# Instructions for the rater

You are taking part in a study on the fidelity of digital twins. Your task is to compare the job and problem clusters of market research reports, as they have already been extracted in the reports. Work carefully, theme by theme, and do not invent information.

## What you receive, for each segment

- `<SEG>_reference.txt`: jobs and problems that emerged from interviews with real people. This is the **reference**.
- `<SEG>_report_A.txt` and `<SEG>_report_B.txt`: jobs and problems that emerged from two groups of digital twins of the same segment. You do not know how they were built and should not try to guess.
- Two CSV grids to fill in.

In the reports every cluster has a code: **J1, J2…** for jobs and **P1, P2…** for problems. Under each cluster are the items that compose it.

## Similarity scale (the same for every task)

Judge the **functional content** of the cluster as a whole, reading its title and items: the need, the goal or the concrete difficulty. The words used, product or place names, and the cluster in which a theme appears do not matter.

| Grade | When to use it |
| --- | --- |
| **identical** | Same functional content, even in other words. |
| **coherent** | Same function, with a different scope, emphasis or wording; or spread over several items or clusters. |
| **weak** | Only a related theme: the cause is different, or the trace is indirect or partial. |
| **contrary** | The report expresses the opposite position. |
| **absent** | No trace of the theme. |

Neutral examples, not taken from the data:
- Reference "Deliveries arrive late". "Suppliers do not respect delivery times" → **identical**.
- Same reference. "Supplier logistics is unreliable, with delays and damaged goods" → **coherent**.
- Same reference. "Suppliers are hard to reach" → **weak**: it is about suppliers, but the difficulty is different.
- Reference "I want to try new recipes". "Unknown ingredients are just a burden" → **contrary**.

## Task 1 · `<SEG>_1_reference_clusters.csv`

Each row is a reference cluster (a job or a problem), taken as a whole. For each row:
- in `match_A` write the code of the most similar cluster of Report A, **of the same type** (job with job, problem with problem); if there is none, write `-`;
- in `grade_A` write the similarity grade between the two clusters as wholes;
- do the same for Report B.

Rules:
- If the theme is spread over several clusters of the report, choose the one holding most of it and use at most **coherent**.
- For a reference **job** that does not appear as a job in the report but appears among its problems, write `-` and grade **weak**.
- With `-` the grade can only be absent, weak or contrary.

## Task 2 · `<SEG>_2_report_clusters.csv`

Each row is a cluster of Report A or Report B. For each row:
- in `match_reference` write the code of the most similar reference cluster of the same type, or `-`;
- in `grade` write the similarity grade.

A report cluster with no counterpart in the reference is not an error: just mark it `-` and absent.

## Answer format

- Return both grids **complete**, in CSV, with the same columns and rows in the same order. Do not add or remove rows.
- Use exactly these words: identical, coherent, weak, contrary, absent.
- Do not comment on the reports, do not say which seems better, and do not guess how they were generated.
