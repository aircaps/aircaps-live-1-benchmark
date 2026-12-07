Chart-generation utilities are not part of this evidence package. See the [pinned upstream scripts](https://github.com/pipecat-ai/stt-benchmark/tree/78f180beb3d542f7d345e433b7960016f5dfc328/scripts) for those optional tools. The replay and judge reproduction commands are in the root README.

# Scripts

## Pareto Frontier Plot

`pareto-frontier-plot.py` generates the README's latency/accuracy charts: scatter plots of TTFS latency vs Semantic WER with a Pareto frontier overlay, and a per-service latency distribution (median/P95/P99) chart.

### Usage

```bash
# Plot all services using defaults
python scripts/pareto-frontier-plot.py

# Plot specific services
python scripts/pareto-frontier-plot.py -s deepgram assemblyai soniox

# Use a config file
python scripts/pareto-frontier-plot.py -c scripts/plot-config.json

# Config file with CLI overrides
python scripts/pareto-frontier-plot.py -c scripts/plot-config.json --latency p95
```

### CLI Options

| Flag | Description | Default |
|------|-------------|---------|
| `-o`, `--output` | Output file path or directory | `assets/` |
| `--charts` | Chart types to generate (space-separated): `pareto`, `range` | `pareto range` |
| `-l`, `--latency` | Latency metrics for the Pareto charts (space-separated): `median`, `p95`, `p99` | `median` |
| `-s`, `--services` | Services to include (space-separated) | all available |
| `-c`, `--config` | Path to a JSON config file | none |
| `--show` | Display the plot interactively | off |

CLI arguments always take precedence over config file values.

### Config File

A JSON file that stores plot settings for repeatable generation. See `plot-config.json` for a working example.

```json
{
  "services": ["deepgram", "assemblyai", "soniox"],
  "display_names": {
    "deepgram": "Deepgram",
    "assemblyai": "AssemblyAI",
    "soniox": "Soniox"
  },
  "latency": ["median", "p95"],
  "output": "assets/",
  "show": false
}
```

| Key | Type | Description |
|-----|------|-------------|
| `services` | list of strings | Which services to include in the plot |
| `display_names` | dict | Maps service keys to display labels on the plot |
| `charts` | list of strings | Chart types to generate: `["pareto", "range"]` |
| `latency` | string or list | Latency metrics for the Pareto charts: `"p95"` or `["median", "p95"]` |
| `output` | string | Output file path or directory |
| `show` | boolean | Display the plot interactively |
| `corner` | `[ms, %]` or `null` | The fast, accurate corner that the median chart outlines and leaves unlabelled, and that a second chart, `stt_pareto_frontier_corner.png`, enlarges: services at or under this median TTFS and pooled WER. Default `[450, 1.6]`; `null` draws one chart with every service labelled. Hand-placed labels for the enlarged chart go under `median_corner` in `label_offsets`. |
| `label_offsets` | dict | Per-metric hand-placed label positions for dense regions, e.g. `{"median": {"Deepgram": [8, 2, "left"]}}` — `[dx, dy, alignment]` with offsets in points from the dot. Overrides the script's built-in defaults for that metric; labels not listed are placed automatically. |

All keys are optional. Omitted keys fall back to defaults.

## Results Snapshot

`snapshot_results.py` records the README's current results as a dated snapshot under `results/`, so results can be compared over time. Run it after `stt-benchmark update-readme` and `pareto-frontier-plot.py`. It writes `results/<label>/summary.csv`, `run.json` and copies of the charts, and rebuilds `results/history.csv` from every snapshot. Running it again with the same label replaces that snapshot.

```bash
uv run python scripts/snapshot_results.py 2026-11 \
    --measured-from 2026-11-23 --measured-to 2026-11-26 \
    --region us-west-2 --instance-type c7i.4xlarge
```

| Flag | Description | Default |
|------|-------------|---------|
| `label` | Snapshot name, such as `2026-11` | required |
| `--measured-from`, `--measured-to` | First and last day of measurement (UTC) | required |
| `--region` | Where the benchmark ran from | required |
| `--instance-type` | Machine the benchmark ran on | none |
| `--pipecat-version` | Pipecat version measured with | the one installed |
| `--samples` | Samples per service | `1000` |
| `--notes` | A caveat to record in `run.json`; repeatable | none |
