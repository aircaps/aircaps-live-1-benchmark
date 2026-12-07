import pytest
from aircaps_benchmarks.pipecat_public import parse_upstream_readme


def test_snapshot_preserves_published_units_and_legacy_judge_flags():
    text = """<!-- RESULTS_TABLE:START -->
| Vendor | Model | Transcripts | Perfect | WER Mean | Pooled WER | TTFS Median | TTFS P95 | TTFS P99 |
|---|---|---|---|---|---|---|---|---|
| AssemblyAI | universal-3-6-pro | 99.9% | 88.7% | 0.89% | 0.80% | 307ms | 401ms | 498ms |
| NVIDIA | legacy model | 100.0% | 76.1% | 1.90%† | 1.95%† | 221ms | 238ms | 252ms |
<!-- RESULTS_TABLE:END -->"""
    current, legacy = parse_upstream_readme(text)
    assert current["wer"] == pytest.approx(0.008) and current["ttfs"] == 307
    assert current["transcript_rate"] == pytest.approx(0.999)
    assert current["raw_per_clip_available"] is False
    assert legacy["legacy_judge"] is True and legacy["comparable_accuracy"] is False
    assert legacy["wer"] == pytest.approx(0.0195)  # No guessed judge correction.


def test_parser_never_takes_the_aircaps_reference_row_in_place_of_our_raw_rerun():
    text = """<!-- RESULTS_TABLE:START -->
| AirCaps AI | aircaps-live-1 | 100.0% | 90.0% | 0.10% | 0.10% | 100ms | 120ms | 150ms |
| External fixture | model | 100.0% | 90.0% | 0.20% | 0.20% | 110ms | 130ms | 160ms |
<!-- RESULTS_TABLE:END -->"""
    [row] = parse_upstream_readme(text)
    assert row["vendor"] == "External fixture"


def test_assembly_reference_scope_keeps_only_the_two_published_comparators():
    text = """<!-- RESULTS_TABLE:START -->
| AssemblyAI | universal-3-5-pro | 100.0% | 89.5% | 0.79% | 0.66% | 362ms | 547ms | 661ms |
| AssemblyAI | universal-3-6-pro | 100.0% | 90.5% | 0.74% | 0.62% | 308ms | 399ms | 440ms |
| AssemblyAI | out-of-scope-variant | 100.0% | 95.0% | 0.50% | 0.40% | 200ms | 220ms | 250ms |
<!-- RESULTS_TABLE:END -->"""
    assert [r["model_name"] for r in parse_upstream_readme(text)] == [
        "universal-3-5-pro", "universal-3-6-pro"
    ]
