# Instructions for the arbiter

Two raters compared clusters of market research reports independently and, in some cases, reached different judgments. Your task is to give a **third, independent judgment** on those cases. Work carefully and do not invent information.

## How to work (agentic tools such as Cursor)

This is a **reading and judgment** task, not a programming task.
- **Do not write code**, scripts or programs, and do not run commands. Do not use automatic keyword search in place of reading: the grade depends on meaning, not on words.
- Read the texts and write your judgments by hand, case by case.
- The input files are in `input/`, one subfolder per segment. **Do not modify them.**
- For each segment create **one file** in `answers/`, with the same name as its grid. Do not save files elsewhere.

## What you receive, for each segment

- `<SEG>_reference.txt`, `<SEG>_report_A.txt`, `<SEG>_report_B.txt`: as for the raters.
- `<SEG>_arbitration.csv`: the cases to judge.

## Similarity scale

Use the scale of [INSTRUCTIONS_RATER.md](../rater/INSTRUCTIONS_RATER.md): identical, coherent, weak, contrary, absent, with the same rules.

## How to read the grid

Each row is a case. `direction` = `ref` means: a reference cluster, to be found among the clusters of the same type of the indicated report. `direction` = `twin` means: a cluster of the indicated report, to be found among the reference clusters of the same type.

`proposal_1` and `proposal_2` give the earlier judgments: the matched cluster (`-` = none) and the grade. **Their order is random** and says nothing about who gave them or which is more reliable.

## What to write

- `arbiter_grade`: **your** grade, after reading the texts. It may coincide with one of the proposals or differ from both.
- `arbiter_cluster`: the code of the cluster you match, or `-`.
- `reason_in_words`: one short sentence saying where you found the trace or why it is missing.

Judge the texts, not the proposals: first read the element and where to look for it, form a judgment, and only then compare it with the two proposals.

## Answer format

Each answer file is the **complete** grid in CSV (comma separated, UTF-8, header in the first row), with the same rows and order. Fields containing commas go in double quotes. The file contains only the CSV.
