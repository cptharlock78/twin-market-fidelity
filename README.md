# Cluster-level fidelity of human digital twins

An open protocol and reference implementation for testing whether **digital twins reproduce the structure of a real market**: the jobs people are trying to get done, the problems that block them, and which of those problems matter most.

Instead of comparing individual answers, the protocol compares the **clusters** of a market validation study run on real people with the clusters obtained from twin populations, in both directions:

- **Recovered by twins** — do twins miss anything the real people said?
- **Confirmed by real people** — do twins add anything that real people do not have?
- **Critical problems** — do twins find the problems that matter, and do they inflate minor ones into critical?

It includes a blind two-rater procedure with arbitration, agreement statistics, an exact permutation baseline and robustness checks.

## Contents

| Folder | What is in it |
| --- | --- |
| [`protocol/`](protocol/) | The protocol ([PROTOCOL.md](protocol/PROTOCOL.md)) and a [reporting checklist](protocol/REPORTING_CHECKLIST.md) |
| [`kit/`](kit/) | Instructions, prompts and grid templates for the raters and the arbiter, and the [blinding procedure](kit/BLINDING.md) |
| [`twinfidelity/`](twinfidelity/) | Python package (standard library only) implementing every measure |
| [`example/`](example/) | A fully fictional study with three invented segments, two raters and an arbitration file |
| [`docs/`](docs/) | [Data format](docs/DATA_FORMAT.md) |

## Quick start

Requires Python 3.10 or later; no third-party packages.

```bash
git clone <this repository>
cd twin-market-fidelity
python run_study.py example/data --arbitrate r1 r2     # results after arbitration
python run_study.py example/data --select r1 r2        # list the judgments to send to the arbiter
python tests/test_example.py                           # self-check
```

The expected output of the first command is in [`example/expected_output.txt`](example/expected_output.txt).

## Using it on your own study

1. Run a market validation study on real people and on two twin populations of the same segment, coded into job and problem clusters with severity, frequency and confidence ([PROTOCOL.md §1](protocol/PROTOCOL.md)).
2. Prepare blind material and have two raters fill in the grids ([kit/](kit/)).
3. Convert the grids into the tidy CSV files ([DATA_FORMAT.md](docs/DATA_FORMAT.md)).
4. `python run_study.py <folder> --select r1 r2`, send the selected cases to a blind arbiter, save its answers as `arbitration.csv`.
5. `python run_study.py <folder> --arbitrate r1 r2` and report following the [checklist](protocol/REPORTING_CHECKLIST.md).

## The example data

Everything in `example/` is invented to show the format and the pipeline. It is not taken from any real study, and its numbers have no empirical meaning.

## Licence

Code: MIT ([LICENSE](LICENSE)). Protocol, kit, documentation and example data: CC BY 4.0 ([LICENSE-DOCS.md](LICENSE-DOCS.md)).

## Citation

See [CITATION.cff](CITATION.cff). The protocol is described in the paper *Market-level fidelity of human digital twins: a cluster-based evaluation* (Aipermind Research, in preparation).
