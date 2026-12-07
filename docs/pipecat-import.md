# Pipecat import

The canonical one-stream Oregon replay is imported read-only with
`tools/import_pipecat_results.py`. It retains all 1,000 attempts and reviewed
references, transcripts, semantic edits, trace records and run metadata. Missing
TTFS values remain missing. Exact-word shortcuts have empty reasoning traces,
as in the pinned upstream implementation.

Prepared PCM hashes and actual WAV payloads match the pinned source inputs. The
source database remains unchanged; the repository contains a sanitized copy and
readable compressed exports. Earlier Pipecat experiments are archived privately
and are not pooled into this release. External model rows are selected pinned
upstream aggregates, not recordings made by this project.

The unchanged official eval/VAD/collector/judge files, current AirCaps integration,
startup-silence compatibility wrapper and reproduction dependency lock are in
`benchmarks/pipecat_stt/`. See `provenance/pipecat-production-client.json` for the
canonical client, timestamps and input revision.
