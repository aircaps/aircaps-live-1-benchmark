"""Regression test for buffered startup silence and AirCaps' real-time limit."""

import pytest
from pipecat_aircaps import AirCapsLiveSTTService

from stt_benchmark.aircaps import AirCapsBenchmarkSTTService


@pytest.mark.asyncio
async def test_only_leading_digital_silence_is_skipped(monkeypatch):
    forwarded = []

    async def record(self, audio):
        forwarded.append(audio)
        yield None

    monkeypatch.setattr(AirCapsLiveSTTService, "run_stt", record)
    service = object.__new__(AirCapsBenchmarkSTTService)
    chunks = [b"\x00" * 1280, b"\x00" * 1280, b"\x00\x01", b"\x00" * 1280, b"\x02\x00"]
    for chunk in chunks:
        async for _ in service.run_stt(chunk):
            pass
    assert forwarded == chunks[2:]
