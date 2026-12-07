# AirCaps AI Live-1 — benchmark evidence

Runner code, adapters, exact input manifests, raw results and scoring behind the
AirCaps AI Live-1 website comparisons. Source and archived evidence are published at
[aircaps/aircaps-live-1-benchmark](https://github.com/aircaps/aircaps-live-1-benchmark).
The historical conventional-WER evaluation, configured endpoint diagnostics,
and official-harness Pipecat semantic-WER evaluation are separate protocols.
Their clocks and scores are not interchangeable.

**Model:** [AirCaps AI Live-1](https://aircaps.ai/models/live-1) · **Report:** [AirCaps AI Live-1 research note](https://aircaps.ai/research/aircaps-live-1-the-fastest-most-accurate-speech-to-text-for-voice-agents) · **API:** [Live-1 docs](https://aircaps.ai/docs/guides/live-1)

<!-- RESULTS:START -->

## Full ASR — conventional WER and forced-final response

AirCaps is the December Atlanta public-API rerun; other models retain their November 19 measurements. Inputs and scoring are unchanged. See provenance/aircaps-december-rerun.json for per-track settings. All 9,211 requested clip evaluations are retained; AirCaps has 9,205 WER-scored evaluations and 154,661 reference words. The pool includes overlapping Pipecat/Coval recordings and paired WildASR conditions. It is not a count of independent utterances. Latency starts after client-forced finalization, includes network, and excludes failed requests.

| Model | Pooled WER ↓ | Final response median ms ↓ | p95 ms ↓ | p99 ms ↓ | Failed / 9,211 ↓ |
|---|---:|---:|---:|---:|---:|
| AirCaps AI Live-1 | **3.41%** | **9** | **26** | **41** | **0** |
| ElevenLabs Scribe v3 Live | 4.10% | 79 | 121 | 191 | **0** |
| MAI Transcribe 2 Streaming | 4.12% | 63 | 208 | 758 | **0** |
| AssemblyAI Universal-3.6 Pro | 4.31% | 99 | 211 | 318 | 3 |
| AssemblyAI Universal-3.5 Pro | 4.42% | 89 | 155 | 210 | 2 |
| ElevenLabs Scribe v2 Realtime | 4.48% | 101 | 146 | 186 | **0** |
| Deepgram Nova 3 | 6.28% | 78 | 128 | 150 | **0** |
| Deepgram Flux | 7.48% | 98 | 168 | 193 | 130 |


## Pipecat STT — official-harness semantic WER and TTFS

The AirCaps result is the canonical one-stream Oregon replay through the public production API, using Pipecat 1.17.0 and the pinned official eval harness. The SQLite database, semantic edits, available judge conversations, eval manifests and sanitized logs are included. Exact-word matches use the upstream zero-error shortcut and need no LLM reasoning trace. External rows are selected rounded published aggregates from the [pinned public Pipecat table](https://github.com/pipecat-ai/stt-benchmark/blob/78f180beb3d542f7d345e433b7960016f5dfc328/README.md). Their published cohort was measured from AWS us-west-2; they were not rerun by this project or from our particular instance.

| Model | Mean semantic WER ↓ | Pooled semantic WER ↓ | Perfect transcripts ↑ | TTFS median ms ↓ | p95 ms ↓ | p99 ms ↓ | Returned ↑ |
|---|---:|---:|---:|---:|---:|---:|---:|
| AirCaps AI Live-1 | **0.40%** | **0.31%** | **94.20%** | **209** | **214** | **223** | **100.00%** |
| AssemblyAI — universal-3-5-pro | 0.79% | 0.66% | 89.50% | 362 | 547 | 661 | **100.00%** |
| AssemblyAI — universal-3-6-pro | 0.74% | 0.62% | 90.50% | 308 | 399 | 440 | **100.00%** |
| AWS — N/A | 1.26% | 1.32% | 79.90% | 736 | 1,062 | 1,392 | **100.00%** |
| Azure — N/A | 1.05% | 1.03% | 83.00% | 945 | 1,134 | 1,650 | **100.00%** |
| Cartesia — ink-2 | 0.74% | 0.72% | 88.10% | 264 | 285 | 298 | 99.90% |
| Deepgram — nova-3-general | 1.35% | 1.35% | 79.20% | 289 | 371 | 420 | **100.00%** |
| ElevenLabs — scribe_v2_realtime | 1.20% | 1.31% | 86.20% | 275 | 292 | 307 | 99.90% |
| Google — gemini-3.5-transcribe-live | 1.26% | 1.28% | 84.60% | 461 | 533 | 593 | 99.90% |
| Google — latest-long | 2.54% | 2.52% | 69.00% | 798 | 946 | 1,246 | **100.00%** |
| Gradium — default | 2.15% | 2.06% | 71.70% | 520 | 532 | 535 | 99.80% |
| Meta — muse-voice-transcribe-1.0 | 0.91% | 0.74% | 88.80% | 360 | 1,106 | 1,825 | **100.00%** |
| Mistral — voxtral-mini-transcribe-realtime-2602 | 2.65% | 2.97% | 76.10% | 616 | 783 | 938 | 99.90% |
| OpenAI — gpt-4o-transcribe | 2.11% | 2.05% | 82.40% | 782 | 1,058 | 1,298 | 99.90% |
| OpenAI — gpt-realtime-whisper | 1.42% | 1.51% | 81.50% | 759 | 934 | 1,097 | **100.00%** |
| Rime — N/A | 1.09% | 1.10% | 85.10% | 257 | 294 | 333 | 99.90% |
| Smallest AI — pulse | 1.43% | 1.32% | 79.00% | 252 | 732 | 1,090 | **100.00%** |
| Speechmatics — linden-1 | 0.99% | 0.84% | 85.40% | 345 | 386 | 404 | 99.90% |
| xAI — grok-voice-transcribe-2.0 | 0.83% | 0.58% | 90.70% | 1,126 | 1,608 | 1,948 | 99.80% |
| Zoom — zoom-scribe-en | 0.56% | 0.48% | 92.20% | 305 | 392 | 436 | **100.00%** |
| Zoom — zoom-scribe-en-pro | 0.57% | 0.43% | 93.40% | 391 | 586 | 675 | 99.90% |
| Zoom — zoom-scribe-multilingual | 0.78% | 0.71% | 88.90% | 375 | 553 | 637 | 99.90% |

AirCaps: 73 semantic edits / 23,708 reference words; 942 perfect / 1000 scored; 1,000 attempted; 1000 positive TTFS measurements. Dataset revision 847083fbabb4fbcfae7fe71f24961acdb03de4e3, all 1000 prepared-audio hashes and actual installed versions are archived. Timing uses the official README updater's indexed positive-value percentiles. The AirCaps integration skips buffered leading digital silence to comply with the real-time API; VAD and timing remain the upstream implementation. No semantic score is pooled with conventional WER.


## Original Pipecat audio — our conventional-WER protocol

| Model | Pooled conventional WER ↓ |
|---|---:|
| AirCaps AI Live-1 | **1.44%** |
| AssemblyAI Universal-3.6 Pro | 1.66% |
| ElevenLabs Scribe v3 Live | 1.70% |
| MAI Transcribe 2 Streaming | 1.82% |
| ElevenLabs Scribe v2 Realtime | 1.85% |
| AssemblyAI Universal-3.5 Pro | 1.87% |
| Deepgram Nova 3 | 3.24% |
| Deepgram Flux | 3.55% |


## Coval corrected Pipecat subset — 877 clips

| Model | Pooled conventional WER ↓ |
|---|---:|
| AirCaps AI Live-1 | **1.04%** |
| AssemblyAI Universal-3.6 Pro | 1.28% |
| ElevenLabs Scribe v3 Live | 1.32% |
| MAI Transcribe 2 Streaming | 1.39% |
| ElevenLabs Scribe v2 Realtime | 1.41% |
| AssemblyAI Universal-3.5 Pro | 1.44% |
| Deepgram Nova 3 | 2.65% |
| Deepgram Flux | 3.07% |


## LiveKit general — 400 clips

| Model | Pooled conventional WER ↓ |
|---|---:|
| AirCaps AI Live-1 | **7.06%** |
| MAI Transcribe 2 Streaming | 7.60% |
| Deepgram Nova 3 | 8.08% |
| Deepgram Flux | 8.20% |
| AssemblyAI Universal-3.6 Pro | 8.36% |
| AssemblyAI Universal-3.5 Pro | 8.57% |
| ElevenLabs Scribe v2 Realtime | 8.86% |
| ElevenLabs Scribe v3 Live | 9.02% |


## LiveKit accented — 800 requests, 798 references

| Model | Pooled conventional WER ↓ |
|---|---:|
| AirCaps AI Live-1 | **5.45%** |
| ElevenLabs Scribe v3 Live | 5.85% |
| ElevenLabs Scribe v2 Realtime | 6.11% |
| Deepgram Nova 3 | 6.94% |
| MAI Transcribe 2 Streaming | 7.90% |
| AssemblyAI Universal-3.6 Pro | 8.15% |
| AssemblyAI Universal-3.5 Pro | 8.49% |
| Deepgram Flux | 8.99% |


## Pipecat Smart Turn streaming endpoint diagnostic — 600 ms

5,367 natural-English clips: 2,649 complete and 2,718 incomplete. This is a VAD-aligned streaming STT endpoint diagnostic, not official classifier inference. The selected AirCaps configuration omits mode; see configs/turn_taking.json.

| Model | Accuracy ↑ | Complete-turn recall ↑ | Precision ↑ | F1 ↑ | False endpoints / incomplete ↓ | Matched median ms ↓ |
|---|---:|---:|---:|---:|---:|---:|
| AirCaps AI Live-1 | **82.99%** | **67.80%** | **96.77%** | **79.73%** | **2.21%** | **186** |
| AssemblyAI Universal-3.5 Pro | 70.54% | 65.91% | 72.03% | 68.84% | 24.94% | 319 |
| AssemblyAI Universal-3.6 Pro | 71.90% | 64.93% | 74.82% | 69.52% | 21.30% | 337 |
| Deepgram Flux | 61.95% | 52.47% | 63.97% | 57.65% | 28.81% | 214 |


## Pipecat Smart Turn streaming endpoint diagnostic — 1,000 ms

5,367 natural-English clips: 2,649 complete and 2,718 incomplete. This is a VAD-aligned streaming STT endpoint diagnostic, not official classifier inference. The selected AirCaps configuration omits mode; see configs/turn_taking.json.

| Model | Accuracy ↑ | Complete-turn recall ↑ | Precision ↑ | F1 ↑ | False endpoints / incomplete ↓ | Matched median ms ↓ |
|---|---:|---:|---:|---:|---:|---:|
| AirCaps AI Live-1 | **88.09%** | **79.50%** | **95.64%** | **86.83%** | **3.53%** | **221** |
| AssemblyAI Universal-3.5 Pro | 71.46% | 75.01% | 69.55% | 72.18% | 32.01% | 340 |
| AssemblyAI Universal-3.6 Pro | 73.23% | 75.73% | 71.64% | 73.63% | 29.21% | 376 |
| Deepgram Flux | 59.34% | 73.12% | 56.85% | 63.97% | 54.08% | 316 |


## LiveKit turn detection — selected configuration

2,288 English clips; 2,305 all hold spans, 2,158 eligible hold spans, and 1,744 true endings. AirCaps: minimum silence 200 ms, EOU threshold .65, maximum silence 3,000 ms, VAD .65; mode omitted. Native cutoff rate uses all hold spans. Policy columns use the official eligible-span mask and independently optimize a client policy at the fixed backend configuration. Delays include network; native median is conditional on detected true endings.

| Model | Native cutoffs ↓ | EOT recall ↑ | Native median ms ↓ | Mean delay at ≤5% cutoffs ms ↓ | At ≤10% ms ↓ | Cutoffs at ≤600 ms mean ↓ | At <1,000 ms mean ↓ |
|---|---:|---:|---:|---:|---:|---:|---:|
| AirCaps AI Live-1 | **12.75%** | **98.22%** | **276** | **1,249** | 759 | 14.04% | **6.26%** |
| AssemblyAI Universal-3.5 Pro | 30.89% | 97.71% | 342 | 2,000 | 1,022 | 25.35% | 10.38% |
| AssemblyAI Universal-3.6 Pro | 20.22% | 97.25% | 390 | 2,000 | 954 | 20.67% | 9.55% |
| Deepgram Flux | 13.32% | 94.44% | 383 | 1,379 | **743** | **11.96%** | 7.23% |


Bold indicates the best observed value in each displayed comparison, not statistical significance. See [claim mapping](https://github.com/aircaps/aircaps-live-1-benchmark/tree/main/claims) for source formulas and measurement scope.

<!-- RESULTS:END -->

## Reproduce the archived results offline

Python 3.12 and uv are required. No provider or judge calls run here:

```bash
uv sync --frozen
uv run aircaps-bench score --track all
uv run aircaps-bench report
uv run python tools/audit_release.py
```

WER is recomputed from references and transcripts, verifying every saved edit
count, original cohort summary and pooled latency percentile. Endpoint metrics
are recomputed from native events. Pipecat semantic edits are reaggregated from
SQLite using its upper-middle positive-latency convention. Its judge conversations
are included; API-based replication may yield different judgments.

See [claim mapping](claims/README.md), [machine-readable claims](claims/site-claims.json),
[methodology](docs/methodology.md), [configs](configs/turn_taking.json), and
[attribution](NOTICE.md). The mapping records formulas, input locations and the measurement scope of each
comparison. See the methodology for timing definitions and dataset overlap.

## Archive layout

| Location | Contents |
|---|---|
| `datasets/manifests/historical-asr.jsonl` | All 9,211 requested historical inputs, references, boundaries and PCM hashes |
| `datasets/coval-manifests/` | Exact corrected manifests, source WAV hashes and provenance |
| `results/historical/asr/records/` | Complete transcripts, edit counts, timing, failures and status |
| `results/historical/asr/events/` | Available original timestamped server messages and send clocks |
| `results/turns/` | The two page-relevant endpoint operating points and raw evidence |
| `results/pipecat_stt/results.db` | Samples, references, outputs, semantic edits, judge traces and run metadata |
| `results/pipecat_stt/*.jsonl.gz` | Readable SQLite table exports |
| `results/pipecat_stt/logs/` | Sanitized completed-run logs |
| `results/pipecat_stt/upstream-published.json` | Commit-pinned external aggregates with judge qualifications |

The historical pool contains both the original 1,000 Pipecat clips and 877
Coval-derived versions, plus paired WildASR conditions, LiveKit and PriMock57.
This preserves the original weighting; it is not a deduplicated independent-call
score. Failures are retained and excluded from WER under the original rule.
Flux's forced-final timeouts limit interpretation of surviving-request WER.

Every result record is present. Some original message traces were recovered from
exactly matching cached pilot requests, not new replays. One additional original
trace was recovered from valid output preceding a damaged gzip chunk and verified
against its transcript and timing record. Twenty-one historical competitor message
traces remain missing, listed in
`provenance/historical-export.json`. AirCaps message coverage is complete.

## Replay the historical protocol

Audio is not bundled in Git. Choose external or cloud storage explicitly:

```bash
cp .env.example .env
uv run aircaps-bench prepare --track historical/asr \
  --audio-dir /mnt/benchmark/audio --cache-dir /mnt/benchmark/cache
uv run aircaps-bench run --track historical/asr \
  --model aircaps_aircaps-live-1 --concurrency 4 \
  --audio-dir /mnt/benchmark/audio --output-dir ./replays/example
uv run aircaps-bench score --track historical/asr --results-dir ./replays/example
```

Tracks: `historical/asr`, `turns/livekit`, `turns/smart_turn`. Downloaders verify
prepared PCM hashes. Archived manifests pin the exact selection, references and
PriMock intervals. Do not regenerate corrected Coval manifests using an older
build recipe. Historical replay supports up to eight AirCaps streams, with a process lock; the separate official Pipecat replay uses one. New replay
outputs cannot overwrite this archive.

## Replay Pipecat's official protocol

```bash
cd benchmarks/pipecat_stt
cp env.example .env
uv sync --frozen
uv run python ../../tools/prepare_official_pipecat_inputs.py
uv run stt-benchmark run --services aircaps --concurrency 1
uv run stt-benchmark wer --services aircaps
uv run stt-benchmark update-readme --services aircaps
```

The pinned official eval harness is upstream commit
`78f180beb3d542f7d345e433b7960016f5dfc328`, using Pipecat 1.17.0 and
`pipecat-aircaps==0.1.1`. The eval runner, VAD, observers, judge and percentile
aggregation remain upstream code. The AirCaps integration skips only leading
all-zero input frames buffered while its connection opens; this prevents the
API's real-time rate limit from rejecting a burst of generated startup silence.
All audio after the first nonzero frame is forwarded normally. The integration
and its regression test are included in `benchmarks/pipecat_stt/`.

Input preparation uses the official downloader and PCM conversion, with Hugging
Face revision `847083fbabb4fbcfae7fe71f24961acdb03de4e3` pinned at acquisition.
Seed 42, offset 0, and 1,000 English, non-synthetic samples match the canonical
run. The preparation command checks every regenerated PCM hash before importing
the retained reviewed references. Actual client versions and all prepared-input
identities are in `results/pipecat_stt/`.

The published AirCaps row comes only from the canonical one-stream Oregon replay.
Previous Pipecat experiments are not pooled into it. External rows are pinned
published aggregates from their separate Oregon cohort; their per-clip databases
are not supplied in this repository. The official README updater uses sorted
positive TTFS values at index `int(N*q)`, which can differ from the linear
interpolation used by the harness's separate analysis helper. Missing timing
measurements remain missing and are counted explicitly; they are not imputed.

## AirCaps endpoint settings on the page

| Evaluation | Settings |
|---|---|
| Smart Turn, 600 / 1,000 ms | EOU true; minimum silence 80 ms; threshold .65; maximum silence 1,800 ms; VAD .30; mode omitted |
| LiveKit full | EOU true; minimum silence 200 ms; threshold .65; maximum silence 3,000 ms; VAD .65; mode omitted |

These are different fixed operating points. No parameter-search history is
included. Credentials, quotas and private deployment identifiers are removed;
scoring inputs and failures are preserved. Fresh API runs can differ as production
models, network conditions and LLM judgments change.
