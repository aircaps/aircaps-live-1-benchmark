# Upstream-published reference entries

Source: https://github.com/pipecat-ai/stt-benchmark/blob/78f180beb3d542f7d345e433b7960016f5dfc328/README.md

| Vendor | Model | Transcripts | Perfect | WER Mean | Pooled WER | TTFS Median | TTFS P95 | TTFS P99 |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| AssemblyAI | universal-3-5-pro | 100.0% | 89.5% | 0.79% | 0.66% | 362ms | 547ms | 661ms |
| AssemblyAI | universal-3-6-pro | 100.0% | 90.5% | 0.74% | 0.62% | 308ms | 399ms | 440ms |
| AWS | N/A | 100.0% | 79.9% | 1.26% | 1.32% | 736ms | 1062ms | 1392ms |
| Azure | N/A | 100.0% | 83.0% | 1.05% | 1.03% | 945ms | 1134ms | 1650ms |
| Cartesia | ink-2 | 99.9% | 88.1% | 0.74% | 0.72% | 264ms | 285ms | 298ms |
| Deepgram | nova-3-general | 100.0% | 79.2% | 1.35% | 1.35% | 289ms | 371ms | 420ms |
| ElevenLabs | scribe_v2_realtime | 99.9% | 86.2% | 1.20% | 1.31% | 275ms | 292ms | 307ms |
| Google | gemini-3.5-transcribe-live | 99.9% | 84.6% | 1.26% | 1.28% | 461ms | 533ms | 593ms |
| Google | latest-long | 100.0% | 69.0% | 2.54% | 2.52% | 798ms | 946ms | 1246ms |
| Gradium | default | 99.8% | 71.7% | 2.15% | 2.06% | 520ms | 532ms | 535ms |
| Meta | muse-voice-transcribe-1.0 | 100.0% | 88.8% | 0.91% | 0.74% | 360ms | 1106ms | 1825ms |
| Mistral | voxtral-mini-transcribe-realtime-2602 | 99.9% | 76.1% | 2.65% | 2.97% | 616ms | 783ms | 938ms |
| OpenAI | gpt-4o-transcribe | 99.9% | 82.4% | 2.11% | 2.05% | 782ms | 1058ms | 1298ms |
| OpenAI | gpt-realtime-whisper | 100.0% | 81.5% | 1.42% | 1.51% | 759ms | 934ms | 1097ms |
| Rime | N/A | 99.9% | 85.1% | 1.09% | 1.10% | 257ms | 294ms | 333ms |
| Smallest AI | pulse | 100.0% | 79.0% | 1.43% | 1.32% | 252ms | 732ms | 1090ms |
| Speechmatics | linden-1 | 99.9% | 85.4% | 0.99% | 0.84% | 345ms | 386ms | 404ms |
| xAI | grok-voice-transcribe-2.0 | 99.8% | 90.7% | 0.83% | 0.58% | 1126ms | 1608ms | 1948ms |
| Zoom | zoom-scribe-en | 100.0% | 92.2% | 0.56% | 0.48% | 305ms | 392ms | 436ms |
| Zoom | zoom-scribe-en-pro | 99.9% | 93.4% | 0.57% | 0.43% | 391ms | 586ms | 675ms |
| Zoom | zoom-scribe-multilingual | 99.9% | 88.9% | 0.78% | 0.71% | 375ms | 553ms | 637ms |

Selected reference rows from the pinned upstream table; these are aggregates, not our reruns. All current-cohort rows use Claude Sonnet 5.5. Upstream cautions that small WER differences are not reliably rankable. Published cohort metadata is retained in upstream-run.json.
