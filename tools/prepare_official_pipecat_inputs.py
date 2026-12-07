"""Prepare the pinned official selection and import its retained reviewed references.

Run inside benchmarks/pipecat_stt with that harness's Python environment.
The official downloader and PCM conversion are used unchanged; the dataset
revision is pinned at acquisition time, before any API replay.
"""
import asyncio
import functools
import gzip
import hashlib
import json
from pathlib import Path
import sys
import time

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'benchmarks/pipecat_stt/src'))
from stt_benchmark.dataset import downloader
from stt_benchmark.models import GroundTruth

REVISION='847083fbabb4fbcfae7fe71f24961acdb03de4e3'
downloader.load_dataset=functools.partial(downloader.load_dataset,revision=REVISION)
last=0.0
def progress(current,total,message):
    global last
    if time.monotonic()-last>=30:
        print(message,flush=True);last=time.monotonic()

async def main():
    d=downloader.DatasetDownloader(num_samples=1000,seed=42,offset=0)
    try:
        samples=await d.download_and_prepare(progress_callback=progress)
        manifest=json.loads((ROOT/'results/pipecat_stt/input_manifest.json').read_text())
        expected={r['sample_id']:r for r in manifest['files']}
        assert len(samples)==len(expected)==1000
        for sample in samples:
            pcm=Path(sample.audio_path).read_bytes();e=expected[sample.sample_id]
            assert hashlib.sha256(pcm).hexdigest()==e['pcm_sha256'],sample.sample_id
            assert len(pcm)==e['bytes'] and sample.dataset_index==e['dataset_index']
        with gzip.open(ROOT/'results/pipecat_stt/ground_truth.jsonl.gz','rt') as f:
            for line in f:await d.db.insert_ground_truth(GroundTruth.model_validate(json.loads(line)))
        assert await d.db.get_ground_truth_count()==1000
        print('DONE: 1000 prepared PCM hashes matched; 1000 reviewed references imported.',flush=True)
    finally:
        await d.db.close()

if __name__=='__main__':asyncio.run(main())
