"""AirCaps integration for transports that buffer silence during startup."""

from collections.abc import AsyncGenerator

from loguru import logger
from pipecat.frames.frames import Frame
from pipecat_aircaps import AirCapsLiveSTTService


class AirCapsBenchmarkSTTService(AirCapsLiveSTTService):
    """Avoid sending a backlog of generated startup silence as a burst.

    The eval client sends silence while the provider connection opens. Once
    ready, that queued silence can reach AirCaps faster than real time and
    trigger its rate limit before the recording begins. Discard only leading
    all-zero frames; after the first nonzero frame, forward every byte normally.
    VAD and the benchmark's speech-end clock remain upstream of this service.
    """

    async def run_stt(self, audio: bytes) -> AsyncGenerator[Frame | None, None]:
        if not getattr(self, "_received_nonzero_audio", False):
            if not any(audio):
                self._leading_zero_bytes = getattr(self, "_leading_zero_bytes", 0) + len(audio)
                yield None
                return
            self._received_nonzero_audio = True
            logger.debug(
                "AirCaps startup silence skipped: {} bytes before first nonzero input",
                getattr(self, "_leading_zero_bytes", 0),
            )
        async for frame in super().run_stt(audio):
            yield frame
