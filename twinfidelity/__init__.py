"""Cluster-level fidelity of human digital twins against real market research.

Implements the evaluation protocol described in protocol/PROTOCOL.md.
"""
from .io import load_study
from .scoring import (score, coverage, reciprocal_coverage, critical_metrics,
                      severity_agreement, segment_summary, study_summary)
from .agreement import rater_agreement
from .arbitration import select_for_arbitration, apply_arbitration
from .permutation import permutation_test

__all__ = ["load_study", "score", "coverage", "reciprocal_coverage", "critical_metrics",
           "severity_agreement", "segment_summary", "study_summary", "rater_agreement",
           "select_for_arbitration", "apply_arbitration", "permutation_test"]
__version__ = "1.0.1"
