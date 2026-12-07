# Measurement methodology

## Historical conventional WER and forced-final response

AirCaps was replayed in December 2026 from an AWS c7i.4xlarge in Atlanta, us-east-1-atl-2a. Competitor recordings are the unchanged November 19 us-east-2 runs. Inputs, normalization, timestamps and server endpoint settings are identical; client region and AirCaps model deployment changed. Historical ASR and LiveKit used seven AirCaps streams while the first diagnostic Pipecat run used one; Smart Turn used eight. The separately measured official Pipecat result comes from the canonical one-stream Oregon replay described below.

Source audio is decoded to float32, averaged across channels, resampled with
`scipy.signal.resample_poly` when needed, clipped to [-1,.999969], multiplied by
32768 and converted to PCM16. PriMock's PCM16 channels are cut directly at rounded
annotated sample offsets. Manifests retain exact prepared PCM hashes.

| Group | Requests | AirCaps reference words |
|---|---:|---:|
| Original Pipecat | 1,000 | 23,734 |
| Coval corrected Pipecat | 877 | 20,377 |
| WildASR English conditions | 2,506 | 42,287 |
| LiveKit speech-bearing clips | 1,744 | 19,130 |
| PriMock57 utterances | 3,084 | 49,133 |

Coval's 877 clips derive from the original Pipecat pool. WildASR clean and five
degraded conditions share 277 underlying utterances; 844 accent clips are
separate. The original pooled score retains this weighting and is not a count
of independent calls. Six LiveKit requests have no usable aligned-word reference.
Failed or pacing-invalid requests are excluded from WER and reported separately.
Flux has 130 forced-finalization failures; its surviving-request WER is provisional.

Conventional WER uses the exact vendored Coval v4 normalizer,
`whisper-normalizer==0.1.12` and `jiwer==4.0.0`. The scorer recomputes each saved
S/D/I count and pools sum(S+D+I)/sum(reference words), not mean clip WER.

ASR playback stops at the recorded speech boundary. The latency clock starts
immediately after the client sends finalize/commit and ends at the last final
transcript. It includes network but excludes connection setup and a separate
VAD/endpoint decision. Some groups use file end as the supplied boundary, not an
independently measured final speech sample. Already-final outputs are clamped
to zero and marked. NumPy linear percentiles produce the values in results/historical/asr/summary.json.

| Model | Historical ASR | Native endpoint evaluation |
|---|---|---|
| AirCaps AI Live-1 | EOU disabled, client finalize, public endpoint lookup | Selected LiveKit and Smart Turn configurations below |
| AssemblyAI Universal-3.5/3.6 Pro | min_latency, EOU confidence 1.0 | balanced, no explicit overrides |
| Deepgram Flux | threshold 1.0, timeout 60,000 ms, ForceEndTurn | threshold .7, timeout 5,000 ms |
| Deepgram Nova-3 | English, interim results, endpointing disabled, Finalize | Not evaluated |
| ElevenLabs Scribe v2/v3 | English PCM16, manual commit, timestamps disabled | Not evaluated |
| MAI Streaming | PCM16/16kHz, turn_detection null, client commit | Not evaluated |

Archived competitor concurrency limits and provider settings are unchanged. The released replay supports up to eight AirCaps streams; per-track actual settings are in provenance/aircaps-december-rerun.json.

## Page endpoint operating points

Native playback preserves pauses and adds two seconds of silence. The selected
LiveKit configuration uses 2,288 English clips, 1,744 true endings and 2,305 hold
spans. Minimum silence is 200 ms, EOU threshold .65, maximum silence 3,000 ms,
VAD .65, and mode is omitted. Delay is endpoint receipt minus annotated true-ending
start; its measured median is conditional on detection, with misses in recall.
Native cutoffs divide false hold decisions by all 2,305 holds. Client-policy
columns use the official 2,158 eligible hold mask and the pinned EOT Bench grid:
confidence 0–1 in .01 increments, action delay .2–1.0 s in .1 increments, fallback
1–3.5 s in .5 increments. Each column independently optimizes a client policy
at the fixed backend configuration; mean delay includes timeout fallback.
Predictions can be rebuilt from original timestamped confidence messages using
`uv run aircaps-bench score --track turns/livekit --rebuild-predictions`.

Smart Turn uses all 5,367 natural English test clips: 2,649 complete and 2,718
incomplete. WebRTC VAD mode 2 on 20 ms frames estimates final speech. An endpoint
from 250 ms before that boundary through the stated 600 or 1,000 ms budget counts as positive.
FP/incomplete and TP/(TP+FP) produce the page's false-endpoint and precision
metrics. Pipecat's helper names FP/all a false-positive rate; that distinct
formula is preserved in the summary. This is a streaming STT diagnostic, not
the official Smart Turn classifier inference protocol. Existing trailing file
silence is included; endpoints during it are not discarded.

Smart Turn AirCaps settings: EOU true; minimum silence 80 ms; threshold .65;
maximum silence 1,800 ms; VAD .30; no mode field. LiveKit and Smart Turn use
different selected server configurations; both are disclosed in the tables.

## Official-harness Pipecat — canonical one-stream Oregon replay

The canonical AirCaps result uses its production public API from AWS Oregon
(us-west-2a, c7i.4xlarge), with one benchmark stream at a time. The source is the
pinned official Pipecat eval harness at commit
`78f180beb3d542f7d345e433b7960016f5dfc328`, running Pipecat 1.17.0. The eval runner,
VAD, collectors, semantic judge and timing aggregation are retained. The AirCaps
integration skips buffered leading digital-zero frames before the first nonzero
input; otherwise the API's real-time limiter can reject startup silence arriving
as a burst. Every subsequent audio frame is forwarded normally. The wrapper and
its regression test are included with the published source.

There are 1,000 English, non-synthetic inputs, selected with streaming shuffle
seed 42 and offset 0 from `pipecat-ai/smart-turn-data-v3.1-train` at revision
`847083fbabb4fbcfae7fe71f24961acdb03de4e3`. Acquisition is explicitly revision-pinned.
All prepared PCM hashes and played WAV payloads match the retained manifest.
Reviewed references match the pinned reference and correction files. Actual
installed package versions are retained alongside the input manifest.

The judge is Claude Sonnet 5.5, adaptive thinking at medium effort, one repeat,
prompt revision `d739a9b1`. The upstream exact-word shortcut assigns zero errors
without an LLM call; its trace object consequently has no reasoning conversation.
All successful transcripts, reference rows, semantic edits and available judge
conversations are retained. Exact counts and unrounded metrics are in
`results/pipecat_stt/expected-metrics.json`; the README table is regenerated from
the sanitized database. Earlier Pipecat replays are not pooled into this result.

TTFS is last-final receipt minus VAD-estimated speech end, accounting for the
200 ms VAD stop delay. AirCaps native semantic turn detection is disabled here;
the pipeline's VAD decides when to finalize. This clock differs from the
historical client-finalization clock above. The official README updater selects
sorted positive timings at index `int(N*q)`, including its upper-middle median.
The harness's separate statistics helper uses linear interpolation; the official
README convention is used for published tables. Missing timings remain missing,
are counted explicitly, and are never imputed.

Mean semantic WER averages per-clip scores; pooled semantic WER divides total
semantic edits by reference words. Perfect rate is zero-error scored transcripts
over scored transcripts; returned rate is nonempty outputs over attempts. No
semantic score is pooled with conventional WER.

External rows are selected, commit-pinned upstream aggregates from the separate
November 23–26 Oregon cohort, measured with Pipecat 1.17.0 and the same judge.
Their raw competitor databases are not distributed here. Their published
metadata does not specify actual concurrency. Their rows are not our reruns or
measurements from our particular instance. Best-value highlights are observed
point estimates, not statistical significance tests.
