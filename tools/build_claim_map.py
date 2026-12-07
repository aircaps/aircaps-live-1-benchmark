"""Map comparison measurements to raw evidence and their scope."""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from aircaps_benchmarks.io import write_json


def build(root=ROOT):
    root = Path(root)
    claims = []

    def add(key, text, status, sources, formula, note=""):
        claims.append(
            dict(
                id=key,
                page_claim=text,
                evidence_status=status,
                source_files=sources,
                reproduction="uv run aircaps-bench score --track all && uv run aircaps-bench report",
                formula=formula,
                note=note,
            )
        )

    historical = [
        "datasets/manifests/historical-asr.jsonl",
        "results/historical/asr/records/",
        "results/historical/asr/summary.json",
        "src/aircaps_benchmarks/adapters.py",
        "src/aircaps_benchmarks/scoring.py",
    ]
    add(
        "pooled-wer",
        "Pooled WER and displayed competitor excess errors, derived from the current summaries",
        "reproduced_historical_measurement",
        historical,
        "sum(S+D+I)/sum(reference words); competitor/AirCaps - 1",
        "Original condition weighting retained, including overlapping Pipecat/Coval inputs. Failed requests excluded and retained in raw results.",
    )
    add(
        "forced-final-latency",
        "Client-finalization response percentiles and provider-relative ratios, derived from the current summaries",
        "reproduced_historical_measurement",
        historical,
        "NumPy linear percentiles of successful per-clip ttfs_ms; competitor p95/AirCaps p95",
        "Clock begins after client finalize/commit, not before native end-of-turn detection.",
    )
    add(
        "four-times",
        "Provider-relative p95 response ratios",
        "reproduced_historical_measurement",
        historical,
        "competitor p95 divided by AirCaps p95",
    )
    add(
        "tail-versus-median",
        "AirCaps p95 beats every other displayed model's median",
        "reproduced_historical_measurement",
        historical,
        "AirCaps p95 < min(displayed competitor medians)",
    )
    for cohort, text in [
        ("pipecat", "Original Pipecat conventional WER and competitor excess-error chart"),
        ("stt-v3", "Corrected Coval subset WER and competitor excess-error chart"),
        ("livekit-general", "LiveKit general WER and competitor excess-error chart"),
        (
            "livekit-accented",
            "LiveKit accented WER and competitor excess-error chart",
        ),
    ]:
        add(
            "wer-" + cohort,
            text,
            "reproduced_historical_measurement",
            historical,
            "Select cohort="
            + cohort
            + "; sum(S+D+I)/sum(reference words); competitor/AirCaps - 1",
            "The original Pipecat card uses conventional WER, not the separate official-harness semantic score.",
        )
    add(
        "scatter-and-comparison-matrix",
        "Original WER-versus-p95 plot and model comparison matrix",
        "reproduced_historical_measurement",
        historical,
        "Coordinates and ratios from the same historical summaries; do not insert official Pipecat aggregates into this pool",
    )
    add(
        "smart-turn",
        "Smart Turn false endpoints, precision and provider-relative rates",
        "reproduced_selected_operating_point",
        [
            "results/turns/smart_turn/records/",
            "results/turns/smart_turn/events/",
            "datasets/smart-turn-vad-bounds.json",
            "configs/turn_taking.json",
            "results/turns/smart_turn/summary.json",
        ],
        "FP/2718; TP/(TP+FP); comparator FP/AirCaps FP",
        "VAD-aligned 600 ms streaming endpoint diagnostic, not official Smart Turn classifier inference.",
    )
    add(
        "livekit-native-median",
        "Native endpoint median, cutoffs, recall and eligible-span policy columns",
        "reproduced_selected_operating_point",
        [
            "results/turns/livekit/records/",
            "results/turns/livekit/events/",
            "datasets/manifests/livekit-turns.jsonl",
            "configs/turn_taking.json",
            "results/turns/livekit/summary.json",
        ],
        "median(endpoint receipt - annotated true-ending start), conditional on detection",
        "Selected LiveKit settings: 200/.65/3000/.65, mode omitted. Policy columns are independent offline client operating points; the native median is conditional on detection.",
    )
    add(
        "official-pipecat",
        "Official-harness semantic WER, perfect and returned transcripts, and TTFS percentiles",
        "reproduced_database_aggregation_plus_attributed_external_comparison",
        [
            "results/pipecat_stt/results.db",
            "results/pipecat_stt/semantic_wer_traces.jsonl.gz",
            "results/pipecat_stt/upstream-published.json",
            "src/aircaps_benchmarks/pipecat_stats.py",
            "benchmarks/pipecat_stt/",
        ],
        "SQL semantic-edit aggregation and upstream positive-TTFS order statistics",
        "Canonical one-stream Oregon replay through the official eval harness. External rows are pinned published aggregates from their separate Oregon cohort. Input HF revision, all prepared PCM hashes and actual dependency versions are retained. Exact-word scoring shortcuts and missing timing measurements follow upstream rules; returned-transcript rate may tie other models.",
    )
    add(
        "forced-final-clock-wording",
        "Final transcript after explicit client finalization, measured separately from native endpoint delay",
        "reproduced_client_finalization_clock",
        historical,
        "Only the forced-final response clock is used for these latency headlines",
        "The model and research pages distinguish the client-finalization clock from native endpoint detection.",
    )
    add(
        "livekit-input-count",
        "LiveKit EOT Bench English, 2,288 clips",
        "reproduced_selected_operating_point",
        [
            "datasets/manifests/livekit-turns.jsonl",
            "datasets/manifests/smart-turn.jsonl",
        ],
        "2288 LiveKit clips; 2305 all hold spans, 2158 eligible holds, 1744 true endings",
        "Native cutoffs use all hold spans; policy columns use the eligible-span mask.",
    )
    add(
        "9205-five-benchmarks",
        "9,205 voice-agent clips / five public benchmarks",
        "requires_scope_qualification",
        historical,
        "9211 requests; AirCaps 9205 reference-bearing evaluations; 154661 words",
        "These are clip evaluations with source overlap and repeated acoustic conditions, not 9205 independent calls or five independent corpora.",
    )
    add(
        "universal-superlatives",
        "Fastest, most accurate, #1, alone on Pareto frontier, below every leading API",
        "supported_only_for_named_measurements_and_models",
        historical + ["claims/prices.json"],
        "Compare the eight displayed models at the stated protocol and quoted prices",
        "Does not establish universal superiority across datasets, configurations, current model releases or all APIs.",
    )
    add(
        "price",
        "$0.20/h; displayed competitors $0.22–$0.54/h; 10–170% higher",
        "product_price_and_dated_external_quotes",
        ["claims/prices.json"],
        "competitor quoted hourly price/.20 - 1",
        "Not an inference benchmark result. Legacy AssemblyAI quotes need a dated rate source to be certified as current; no benchmark can prove the cheapest price among every leading API.",
    )
    add(
        "competitor-turn-detection",
        "Native endpoint comparison includes AirCaps, AssemblyAI Universal-3.5/3.6 Pro and Deepgram Flux; ElevenLabs is not evaluated in these comparisons.",
        "comparison_scope",
        ["docs/methodology.md"],
        "No native replay was performed for other displayed model families",
        "Coverage labels refer to these benchmark comparisons, not an exhaustive product capability survey.",
    )
    add(
        "api-and-product-features",
        "WebSocket, framework integration, explicit finalize, English, three modes, free hours and account/data policies",
        "product_contract_not_statistical_measurement",
        [
            "src/aircaps_benchmarks/adapters.py",
            "benchmarks/pipecat_stt/src/stt_benchmark/services.py",
            "configs/turn_taking.json",
            "claims/prices.json",
        ],
        "Runnable integration examples plus dated public product documentation",
        "Benchmark evidence supports the exercised API operations, not account entitlements, privacy policy promises or every future session's behavior.",
    )
    import json
    m = json.loads((root / "claims/website-metrics.json").read_text())
    h = next(r for r in m["historical"] if r["model_key"] == "aircaps_aircaps-live-1")
    others = [r for r in m["historical"] if r["model_key"] != h["model_key"]]
    excess = [(r["wer"] / h["wer"] - 1) * 100 for r in others]
    ratios = [r["ttfs_p95"] / h["ttfs_p95"] for r in others]
    native = next(r for r in m["livekit_native"] if r["model"] == "AirCaps AI Live-1")
    smart = next(r for r in m["smart_turn_600"] if r["model"] == "AirCaps AI Live-1")
    pc = next(r for r in m["pipecat"] if r["origin"] == "Our raw rerun")
    updates = {
        "pooled-wer": f"{h['wer']*100:.2f}% pooled WER; displayed competitors make {min(excess):.0f}–{max(excess):.0f}% more errors",
        "forced-final-latency": f"{h['ttfs']:.0f} ms median; {h['ttfs_p95']:.0f} ms p95; {h['ttfs_p99']:.0f} ms p99; displayed competitors take {min(ratios):.1f}–{max(ratios):.1f} times as long at p95",
        "four-times": "Provider-relative p95 response ratios are computed from claims/website-metrics.json",
        "smart-turn": f"{smart['fpr']*100:.2f}% false endpoints on incomplete clips; {smart['precision']*100:.2f}% precision at 600 ms",
        "livekit-native-median": f"{native['median_ms']:.0f} ms native median; {native['all_fpr']*100:.2f}% cutoffs; {native['recall']*100:.2f}% recall; eligible-span policy columns retained",
        "official-pipecat": f"Mean semantic WER {pc['mean_wer']*100:.2f}%; pooled {pc['wer']*100:.2f}%; perfect {pc['perfect_rate']*100:.1f}%; returned {pc['transcript_rate']*100:.1f}%; TTFS {pc['ttfs']:.0f}/{pc['ttfs_p95']:.0f}/{pc['ttfs_p99']:.0f} ms",
        "forced-final-clock-wording": f"{h['ttfs']:.0f} ms after explicit client finalization; native turn detection measured separately",
    }
    for row in claims:
        if row['id'] in updates: row['page_claim'] = updates[row['id']]
        if row['id'].startswith('wer-'):
            cohort = row['id'][4:];v=next(r['wer'] for r in m['dataset_cards'][cohort] if r['model_key']==h['model_key']);row['page_claim']=f"{v*100:.2f}% conventional WER on {cohort}; provider-relative chart from the same cohort"
        if row['id']=='four-times':row['formula']='competitor p95 / AirCaps p95'
        if row['id']=='official-pipecat':row['formula']='SQL aggregation in src/aircaps_benchmarks/pipecat_stats.py; full counts retained in results/pipecat_stt/expected-metrics.json'
        if row['id']=='forced-final-clock-wording':
            row.update(id='forced-final-clock-wording',evidence_status='reproduced_client_finalization_clock',formula='Final receipt minus client finalize send',note='The model and research pages distinguish this clock from native endpoint detection.')

    write_json(
        root / "claims/site-claims.json",
        dict(
            page="https://aircaps.ai/models/live-1",
            claims=claims,
            metrics="claims/website-metrics.json",
            scope="Displayed comparisons and all underlying records; no omitted failures or invented trace evidence.",
        ),
    )
    print(
        f"DONE CLAIM MAP {len(claims)} comparison groups with source formulas and scope",
        flush=True,
    )


if __name__ == "__main__":
    build()
