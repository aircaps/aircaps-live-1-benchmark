# AirCaps AI Live-1 — official Pipecat STT replay

This directory retains Pipecat's official eval harness at commit
`78f180beb3d542f7d345e433b7960016f5dfc328`, with the published AirCaps
integration and a startup-silence compatibility wrapper. The runner, VAD,
collectors, semantic judge and timing aggregation are upstream implementations.
Unused model registration outside this project's published comparator scope is
omitted. The official upstream project is https://github.com/pipecat-ai/stt-benchmark.

## Reproduce

```bash
cp env.example .env
uv sync --frozen
uv run python ../../tools/prepare_official_pipecat_inputs.py
uv run stt-benchmark run --services aircaps --concurrency 1
uv run stt-benchmark wer --services aircaps
uv run stt-benchmark update-readme --services aircaps
```

Fill `AIRCAPS_API_KEY` and `ANTHROPIC_API_KEY` in the ignored `.env` file.
The preparation helper pins the original dataset revision and verifies all
1,000 PCM hashes before importing the retained reviewed references.

## Canonical result

<!-- RESULTS_TABLE:START -->
| Vendor | Model | Transcripts | Perfect | WER Mean | Pooled WER | TTFS Median | TTFS P95 | TTFS P99 |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| AirCaps AI | aircaps-live-1 | 100.0% | 94.2% | 0.40% | 0.31% | 209ms | 214ms | 223ms |
<!-- RESULTS_TABLE:END -->

The generated canonical row and raw evidence are also in ../../results/pipecat_stt/.
The root README contains the selected, pinned external comparison rows.
