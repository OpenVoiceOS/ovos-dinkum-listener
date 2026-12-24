# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#    http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.
#

import time
from collections import deque
from dataclasses import dataclass, field
from enum import Enum
from typing import Callable, Deque, List, Optional, Tuple

import audioop
from ovos_config import Configuration
from ovos_plugin_manager.stt import StreamingSTT
from ovos_plugin_manager.templates.microphone import Microphone
from ovos_plugin_manager.vad import VADEngine
from ovos_utils.log import LOG

from ovos_dinkum_listener.plugins import FakeStreamingSTT, stream_recording
from ovos_dinkum_listener.transformers import AudioTransformersService
from ovos_dinkum_listener.voice_loop.hotwords import (
    HotwordContainer,
    HotwordState,
    HotWordException,
)


class ListeningState(str, Enum):
    DETECT_WAKEWORD = "wakeword"
    WAITING_CMD = "continuous"

    RECORDING = "recording"

    SLEEPING = "sleeping"
    CHECK_WAKE_UP = "wake_up"

    CONFIRMATION = "confirmation"

    BEFORE_COMMAND = "before_cmd"
    IN_COMMAND = "in_cmd"
    AFTER_COMMAND = "after_cmd"
    PRE_WAKE_VAD = "pre_wake_vad"


class ListeningMode(str, Enum):
    """global listening mode"""

    WAKEWORD = "wakeword"
    CONTINUOUS = "continuous"
    HYBRID = "hybrid"
    SLEEPING = "sleeping"


@dataclass
class VoiceLoop:
    mic: Microphone
    hotwords: HotwordContainer
    stt: StreamingSTT
    fallback_stt: StreamingSTT
    vad: VADEngine
    transformers: AudioTransformersService

    @property
    def sample_rate(self) -> int:
        """
        Expose the microphone's sampling rate in hertz.

        Returns:
            The microphone's sampling rate (samples per second).
        """
        return self.mic.sample_rate

    @property
    def sample_width(self) -> int:
        """
        Microphone sample width in bytes per audio sample.

        Returns:
            The sample width in bytes.
        """
        return self.mic.sample_width

    def start(self):
        """
        Start the voice loop and begin processing audio input.

        Subclasses must implement this to initialize any required resources and
        transition the loop into an active/running state so audio capture,
        hotword detection, VAD and STT processing can commence.
        """
        raise NotImplementedError()

    def run(self):
        raise NotImplementedError()

    def stop(self):
        raise NotImplementedError()

    @staticmethod
    def debiased_energy(audio_data: bytes, sample_width: int) -> float:
        """Compute RMS of debiased audio."""
        # Thanks to the speech_recognition library!
        # https://github.com/Uberi/speech_recognition/blob/master/speech_recognition/__init__.py
        energy = -audioop.rms(audio_data, sample_width)
        energy_bytes = bytes([energy & 0xFF, (energy >> 8) & 0xFF])
        debiased_energy = audioop.rms(
            audioop.add(
                audio_data,
                energy_bytes * (len(audio_data) // sample_width),
                sample_width,
            ),
            sample_width,
        )

        return debiased_energy


@dataclass
class ChunkInfo:
    is_speech: bool = False
    is_listen_sound: bool = False
    energy: float = 0.0


RecordCallback = Callable[[], None]
TextCallback = Callable[[List[Tuple[str, float]], dict], None]
AudioCallback = Callable[[bytes, dict], None]
ChunkCallback = Callable[[ChunkInfo], None]


@dataclass
class DinkumVoiceLoop(VoiceLoop):
    speech_seconds: float = 0.3
    silence_seconds: float = 0.7
    timeout_seconds: float = 10.0
    timeout_seconds_with_silence: float = 5.0
    confirmation_seconds: float = 0.5
    num_stt_rewind_chunks: int = 2
    num_hotword_keep_chunks: int = 15
    remove_silence: bool = False
    instant_listen: bool = False
    skip_next_wake: bool = False
    hotword_chunks: Deque = field(default_factory=deque)
    stt_chunks: Deque = field(default_factory=deque)
    stt_audio_bytes: bytes = bytes()
    min_stt_confidence: float = 0.6
    max_transcripts: int = 1
    last_ww: float = -1.0
    speech_seconds_left: float = 0.0
    silence_seconds_left: float = 0.0
    confirmation_seconds_left: float = 0.0
    timeout_seconds_left: float = 0.0
    timeout_seconds_with_silence_left: float = 0.0
    recording_seconds_with_silence_left: float = 0.0
    recording_mode_max_silence_seconds: float = 30.0
    state: ListeningState = ListeningState.DETECT_WAKEWORD
    listen_mode: ListeningMode = ListeningMode.WAKEWORD
    wake_callback: Optional[RecordCallback] = None
    text_callback: Optional[TextCallback] = None
    wakeup_callback: Optional[RecordCallback] = None
    listenword_audio_callback: Optional[AudioCallback] = None
    hotword_audio_callback: Optional[AudioCallback] = None
    stopword_audio_callback: Optional[AudioCallback] = None
    wakeupword_audio_callback: Optional[AudioCallback] = None
    stt_audio_callback: Optional[AudioCallback] = None
    recording_audio_callback: Optional[AudioCallback] = None
    record_end_callback: Optional[RecordCallback] = None
    chunk_callback: Optional[ChunkCallback] = None
    recording_filename: str = "rec"
    is_muted: bool = False
    _is_running: bool = False
    _chunk_info: ChunkInfo = field(default_factory=ChunkInfo)
    _vad_window_start: float = 0.0

    # config flag for VAD-before-wakeword feature
    vad_pre_wake_enabled: bool = field(
        default_factory=lambda: (
            Configuration().get("listener", {}).get("vad_pre_wake_enabled", False)
        )
    )

    @property
    def running(self) -> bool:
        """
        Indicates whether the voice loop is currently running.

        Returns:
            `true` if the loop is running, `false` otherwise.
        """
        return self._is_running is True

    @property
    def speech_heard(self) -> bool:
        """
        Indicates that the capture had enough speech to start a command. The
        capture has up to three chunks from before the wake word was detected,
        so the end of the wake word can count as speech.
        `reset_speech_timer` starts the count again.
        """
        return self.speech_seconds_left <= 0

    def reset_speech_timer(self):
        self.speech_seconds_left = self.speech_seconds
        self.timeout_seconds_left = self.timeout_seconds
        self.timeout_seconds_with_silence_left = self.timeout_seconds_with_silence

    def start(self):
        """
        Initialize and start the voice loop using configured listening mode.

        Sets the internal running flag, selects ListeningMode from configuration
        (continuous, hybrid, or wakeword), sets the initial ListeningState
        to PRE_WAKE_VAD when vad_pre_wake_enabled is true otherwise
        DETECT_WAKEWORD, and resets the last wake-word timestamp.
        """

        self._is_running = True
        listener_config = Configuration().get("listener", {})
        if listener_config.get("continuous_listen", False):
            self.listen_mode = ListeningMode.CONTINUOUS
        elif listener_config.get("hybrid_listen", False):
            self.listen_mode = ListeningMode.HYBRID
        else:
            self.listen_mode = ListeningMode.WAKEWORD

        # choose initial state based on config
        if self.vad_pre_wake_enabled:
            self.state = ListeningState.PRE_WAKE_VAD
        else:
            self.state = ListeningState.DETECT_WAKEWORD

        self.last_ww = -1
        LOG.info(f"Listening mode: {self.listen_mode}")
        LOG.info(f"VAD pre-wake enabled: {self.vad_pre_wake_enabled}")
        LOG.debug(f"STATE: {self.state}")

    def _pre_wake_vad(self, chunk: bytes):
        """
        Monitor an audio chunk with VAD and transition to wake-word
        detection when speech is detected.

        Sets self._chunk_info.is_speech according to the VAD result.
        If speech is detected, sets the loop state to DETECT_WAKEWORD and
        records the current time in self._vad_window_start. If no speech is
        detected, forwards the chunk to the audio transformers.
        On VAD errors, logs the error and treats the chunk as non-speech.

        Args:
            chunk (bytes): Raw audio bytes for VAD analysis.
        """

        self.hotword_chunks.append(
            chunk
        )  # we still keep chunks for wake word detection
        try:
            self._chunk_info.is_speech = not self.vad.is_silence(chunk)
        except Exception as e:
            LOG.error(f"VAD error in pre-wake: {e}")
            self._chunk_info.is_speech = False
        if self._chunk_info.is_speech:
            LOG.debug("Speech detected - switching to wake word detection")
            self.state = ListeningState.DETECT_WAKEWORD
            self._vad_window_start = time.time()

            rewind_chunks = []
            while self.hotword_chunks:
                rewind_chunks.append(self.hotword_chunks.popleft())

            n_to_rewind = 5  # TODO from config
            for chunk in rewind_chunks[-n_to_rewind:]:
                # feed some pre-VAD detection audio to hotwords
                # VAD is usually a bit too late
                # the wake word engines only take audio in the LISTEN state
                for state in (HotwordState.LISTEN, HotwordState.HOTWORD):
                    self.hotwords.state = state
                    self.hotwords.update(chunk)
        else:
            self.transformers.feed_audio(chunk)

    def run(self):
        """
        Run the voice loop state machine, processing incoming audio chunks
        until the loop is stopped.

        This method reads audio chunks from the microphone and advances the
        listening finite-state machine (pre-wake VAD, wakeword detection,
        command handling, confirmation and teardown). It feeds audio to
        transformers and STT, updates timers and invoking callbacks.
        """
        # Voice command state
        self.speech_seconds_left = self.speech_seconds
        self.silence_seconds_left = self.silence_seconds
        self.timeout_seconds_left = self.timeout_seconds
        self.timeout_seconds_with_silence_left = self.timeout_seconds_with_silence

        if self.vad_pre_wake_enabled:
            self.state = ListeningState.PRE_WAKE_VAD
        else:
            self.state = ListeningState.DETECT_WAKEWORD

        # Keep hotword/STT audio so they can (optionally) be saved to disk
        self.hotword_chunks = deque(maxlen=self.num_hotword_keep_chunks)
        self.stt_audio_bytes = bytes()

        # Audio from just before the wake word is detected is kept for STT.
        # This allows you to speak a command immediately after the wake word.
        n = self.num_stt_rewind_chunks + 1
        if self.listen_mode == ListeningMode.CONTINUOUS:
            self.stt_chunks: Deque[bytes] = deque(maxlen=3 * n)
        else:
            self.stt_chunks: Deque[bytes] = deque(maxlen=n)

        LOG.info(f"Starting loop in mode: {self.listen_mode}")

        while self._is_running:
            # If no audio is provided, raise an exception and stop the loop
            chunk = self.mic.read_chunk()
            if not self._is_running:  # handle shutdown in middle of read_chunk
                break
            if chunk is None:
                # LOG.warning("No audio from microphone")
                continue

            if self.is_muted:
                # Soft mute
                chunk = bytes(self.mic.chunk_size)

            self._chunk_info.is_speech = False
            self._chunk_info.energy = 0.0

            # State machine:
            #
            # DETECT_HOTWORD -> BEFORE_COMMAND
            # BEFORE_COMMAND -> {IN_COMMAND, AFTER_COMMAND}
            # IN_COMMAND -> AFTER_COMMAND
            # AFTER_COMMAND -> DETECT_HOTWORD
            #

            if self.state == ListeningState.PRE_WAKE_VAD:
                self._pre_wake_vad(
                    chunk
                )  # might change state to ListeningState.DETECT_WAKEWORD

            elif self.state == ListeningState.DETECT_WAKEWORD:
                if self.vad_pre_wake_enabled and not self._vad_window_start:
                    self._vad_window_start = time.time()
                try:
                    if self.listen_mode == ListeningMode.CONTINUOUS:
                        LOG.info("Continuous listening mode, updating state")
                        self.state = ListeningState.WAITING_CMD
                        LOG.debug(f"STATE: {self.state}")
                    elif self._detect_ww(chunk):
                        LOG.info("Wakeword detected")
                    elif self._detect_hot(chunk):
                        LOG.info("Hotword detected")
                    else:
                        self.transformers.feed_audio(chunk)
                        # handle timeout to return to VAD stage
                        if (
                            self.vad_pre_wake_enabled
                            and time.time() - self._vad_window_start > 5
                        ):
                            LOG.debug(
                                "Wakeword not found within 5s, "
                                "returning to PRE_WAKE_VAD"
                            )
                            self.state = ListeningState.PRE_WAKE_VAD
                            self._vad_window_start = 0
                            self.hotword_chunks.clear()
                            if hasattr(self.vad, "reset"):
                                self.vad.reset()
                except HotWordException as e:
                    if self.hotwords.reload_on_failure:
                        LOG.warning(e)
                        self.hotwords.load_hotword_engines()
                    else:
                        raise e

            if self.state == ListeningState.WAITING_CMD:
                self._wait_cmd(chunk)

            elif self.state == ListeningState.RECORDING:
                self._in_recording(chunk)

            elif self.state == ListeningState.SLEEPING:
                self._before_wakeup(chunk)
            elif self.state == ListeningState.CHECK_WAKE_UP:
                self._detect_wakeup(chunk)

            elif self.state == ListeningState.CONFIRMATION:
                LOG.debug("playing listen sound")
                self._confirmation_sound(chunk)

            elif self.state == ListeningState.BEFORE_COMMAND:
                LOG.debug("waiting for speech")
                self._before_cmd(chunk)
            elif self.state == ListeningState.IN_COMMAND:
                LOG.debug("recording speech")
                self._in_cmd(chunk)
            elif self.state == ListeningState.AFTER_COMMAND:
                LOG.info("speech finished")
                self._after_cmd(chunk)

            if self.chunk_callback is not None:
                self._chunk_info.energy = self.debiased_energy(
                    chunk, self.mic.sample_width
                )
                self.chunk_callback(self._chunk_info)
        LOG.info("Loop stopped running")

    def reset_state(self):
        """
        Reset the internal state to the default
        Continuous Listening -> Waiting for Command
        Wakeword Listening -> Waiting for WW
        Hybrid Listening -> Waiting for WW
        """
        self.recording_seconds_with_silence_left = 0
        if self.listen_mode == ListeningMode.CONTINUOUS:
            self.state = ListeningState.WAITING_CMD
            self.hotwords.state = HotwordState.HOTWORD
        else:
            self.state = ListeningState.DETECT_WAKEWORD
            self.hotwords.state = HotwordState.LISTEN
        LOG.debug(f"STATE: {self.state}")
        LOG.debug(f"HOTWORDS STATE: {self.hotwords.state}")

    def go_to_sleep(self):
        """
        Set the Listening State to "Sleeping" until woken
        """
        self.state = ListeningState.SLEEPING
        LOG.info("entering SLEEP mode, STT will not be executed")
        LOG.debug(f"STATE: {self.state}")

    def wakeup(self):
        """
        Reset the Listening State from "Sleeping" to the default for the current
        Listening Mode.
        """
        self.reset_state()
        LOG.info("wakeup")
        if self.wakeup_callback:
            self.wakeup_callback()

    def start_recording(self, filename: Optional[str] = None):
        """
        Set the listening state to RECORDING and specify a file to record to
        @param filename: filename to record mic input to
        """
        self.recording_seconds_with_silence_left = (
            self.recording_mode_max_silence_seconds
        )
        self.recording_filename = filename or str(time.time())
        LOG.debug(f"Recording to {self.recording_filename}")
        self.state = ListeningState.RECORDING
        LOG.debug(f"STATE: {self.state}")
        if self.wake_callback is not None:
            # emit record_begin
            self.wake_callback()

    def stop_recording(self):
        """
        Stop recording, pass audio and metadata (recording filename) to the
        `recording_audio_callback` method and reset the Listening State
        """
        #  finished recording
        if self.recording_audio_callback is not None:
            metadata = {"recording_name": self.recording_filename}
            self.recording_audio_callback(self.stt_audio_bytes, metadata)
        if self.record_end_callback is not None:
            # emit record_end
            self.record_end_callback()
        LOG.debug("Finished recording")
        self.reset_state()

    def _in_recording(self, chunk: bytes):
        """
        Handle a chunk of audio while in the `RECORDING` state.
        Check for stop words in all cases and pass audio to any loaded audio
        transformers.

        If a "stop" hotword is detected, the appropriate method is called.

        If no "stop" hotword is detected, audio is evaluated by VAD and all
        audio frames are passed to audio transformers.

        @param chunk: bytes of audio captured
        """
        self.hotwords.state = HotwordState.RECORDING
        LOG.debug(f"HOTWORDS STATE: {self.hotwords.state}")
        self.hotwords.update(chunk)
        ww = self.hotwords.found()
        if ww:
            # stop recording
            self.stop_recording()

            self.transformers.feed_hotword(chunk)

            # Callback to handle recorded hotword audio
            if self.stopword_audio_callback is not None:
                hotword_audio_bytes = bytes()
                while self.hotword_chunks:
                    hotword_audio_bytes += self.hotword_chunks.popleft()
                self.stopword_audio_callback(
                    hotword_audio_bytes, self.hotwords.get_ww(ww)
                )
        else:
            # Recording audio until user requests stop
            self._chunk_info.is_speech = not self.vad.is_silence(chunk)
            self.stt_audio_bytes += chunk
            self.stt_chunks.append(chunk)

            self.transformers.feed_speech(chunk)

            if self._chunk_info.is_speech:
                self.recording_seconds_with_silence_left = (
                    self.recording_mode_max_silence_seconds
                )
            # check if maximum silence has been detected
            elif self.recording_seconds_with_silence_left <= 0:
                LOG.info("Recording mode timed out, reached max silence time")
                self.stop_recording()
            else:
                n_chunks = len(chunk) / self.mic.chunk_size
                self.recording_seconds_with_silence_left -= (
                    n_chunks * self.mic.seconds_per_chunk
                )

    def _before_wakeup(self, chunk: bytes):
        """
        Handle a chunk of audio as unknown input while sleeping,
        passing to wakeup word detection.
        @param chunk: bytes of audio captured
        """
        self.hotwords.state = HotwordState.LISTEN
        if self._detect_ww(chunk):
            if self.state != ListeningState.CHECK_WAKE_UP:
                LOG.debug(f"STATE: {self.state}")
                self.state = ListeningState.CHECK_WAKE_UP

    def _detect_wakeup(self, chunk: bytes) -> bool:
        """
        Handle a chunk of audio where a hotword has been detected.
        Determines if the detected hotword should exit sleeping mode.
        If a wake word has been spoken multiple times,
        @param chunk: bytes of audio captured
        @return: True if wake up word was detected
        """
        if self.hotwords.state != HotwordState.WAKEUP:
            self.hotwords.state = HotwordState.WAKEUP
            LOG.debug(f"HOTWORDS STATE: {self.hotwords.state}")

        self.hotwords.update(chunk)
        ww = self.hotwords.found()
        if ww:
            LOG.info("waking listener from SLEEP mode")
            # get out of sleep mode
            self.state = self.state.DETECT_WAKEWORD
            self.hotwords.state = HotwordState.LISTEN
            LOG.debug(f"STATE: {self.state}")
            LOG.debug(f"HOTWORDS STATE: {self.hotwords.state}")

            if self.wakeup_callback:
                self.wakeup_callback()

            # Callback to handle recorded hotword audio
            if self.wakeupword_audio_callback is not None:
                hotword_audio_bytes = bytes()
                while self.hotword_chunks:
                    hotword_audio_bytes += self.hotword_chunks.popleft()
                self.wakeupword_audio_callback(
                    hotword_audio_bytes, self.hotwords.get_ww(ww)
                )

            self.transformers.feed_hotword(chunk)

            if self.record_end_callback is not None:
                # emit record_end
                self.record_end_callback()
            return True
        elif time.time() - self.last_ww > 10:
            # require wake word again
            self.hotwords.state = HotwordState.LISTEN
            self.state = ListeningState.SLEEPING
            LOG.debug(f"STATE: {self.state}")
            LOG.debug(f"HOTWORDS STATE: {self.hotwords.state}")
        return False

    def _detect_hot(self, chunk: bytes) -> bool:
        """
        Check for a hotword in a chunk of unknown audio. If a hotword is
        detected, call `hotword_audio_callback` and pass audio to transformers.
        @param chunk: bytes of audio captured
        @return: True if a hotword was detected
        """
        self.hotwords.state = HotwordState.HOTWORD

        self.hotwords.update(chunk)
        ww = self.hotwords.found()
        if ww:
            # Callback to handle recorded hotword audio
            if self.hotword_audio_callback is not None:
                hotword_audio_bytes = bytes()
                while self.hotword_chunks:
                    hotword_audio_bytes += self.hotword_chunks.popleft()
                self.hotword_audio_callback(
                    hotword_audio_bytes, self.hotwords.get_ww(ww)
                )
                self.transformers.feed_hotword(chunk)
                return True
        return False

    def _detect_ww(self, chunk: bytes) -> bool:
        """Check for a wake word in a chunk of audio.

        Every chunk is fed to the hotword engines.  When a wake word is
        detected the accumulated hotword audio is collected and passed through
        the verifier chain (``HotwordContainer.verify``).  If any registered
        verifier rejects the audio the detection is silently discarded and this
        method returns ``False`` — the listener continues waiting.

        When the detection survives verification:
        - ``listenword_audio_callback`` receives the raw hotword audio.
        - ``wake_callback`` is called to emit the record-begin event.
        - If sleeping, transitions to :attr:`ListeningState.CHECK_WAKE_UP`;
          otherwise starts the STT recording stage.

        Args:
            chunk: Raw PCM audio bytes for this audio frame.

        Returns:
            ``True`` if a wake word was detected and passed verification,
            ``False`` otherwise.
        """
        self.hotwords.state = HotwordState.LISTEN
        self.hotword_chunks.append(chunk)
        self.stt_chunks.append(chunk)
        self.hotwords.update(chunk)

        ww = self.hotwords.found()
        if ww:
            LOG.debug(f"Wake word detected={ww}")
            ww_data = self.hotwords.get_ww(ww)

            hotword_audio_bytes = bytes()
            while self.hotword_chunks:
                hotword_audio_bytes += self.hotword_chunks.popleft()
            self.hotword_chunks.clear()

            if not self.hotwords.verify(hotword_audio_bytes):
                LOG.debug("wake word verifier plugins discarded detection")
                return False

            # Callback to handle recorded hotword audio
            if self.listenword_audio_callback is not None:
                self.listenword_audio_callback(hotword_audio_bytes, ww_data)

            # Callback to handle wake up
            if self.wake_callback is not None:
                # emit record_begin
                self.wake_callback()

            if self.listen_mode == ListeningMode.SLEEPING:
                # Wake word detected, begin detecting "wake up" word
                self.state = ListeningState.CHECK_WAKE_UP
            else:
                if ww_data.get("sound"):
                    self.state = ListeningState.CONFIRMATION
                    # derive timeout from sound file length if possible
                    dur = ww_data.get("sound_duration", self.confirmation_seconds)
                    self.confirmation_seconds_left = dur
                else:
                    self.state = ListeningState.BEFORE_COMMAND
                # Wake word detected, begin recording voice command
                self.reset_speech_timer()
                self.stt_audio_bytes = bytes()
                self.stt.stream_start()
                if self.fallback_stt is not None:
                    self.fallback_stt.stream_start()

            LOG.debug(f"STATE: {self.state}")
            self.last_ww = time.time()
            self.transformers.feed_hotword(chunk)
            return True

        return False

    def _wait_cmd(self, chunk: bytes):
        """
        Handle audio chunks while in continuous listening mode, before VAD has
        detected any speech.
        @param chunk: bytes of audio captured
        """
        # Recording voice command, but user has not spoken yet
        self._chunk_info.is_speech = not self.vad.is_silence(chunk)
        hot = False
        if self._chunk_info.is_speech:
            self.speech_seconds_left -= self.mic.seconds_per_chunk
            if self.speech_seconds_left <= 0:
                # Voice command has started, so start looking for the end.
                if self.listen_mode == ListeningMode.CONTINUOUS:
                    prev_audio = len(self.stt_chunks) * self.mic.seconds_per_chunk
                    LOG.debug(f"waiting for speech: {prev_audio}")
                    self.stt.stream_start()
                    if self.fallback_stt is not None:
                        self.fallback_stt.stream_start()
                    self.state = ListeningState.IN_COMMAND
                else:
                    self.state = ListeningState.BEFORE_COMMAND
                LOG.debug(f"STATE: {self.state}")
        else:
            # Reset
            self.speech_seconds_left = self.speech_seconds
            # check hotwords
            hot = self._detect_hot(chunk)

        if not hot:
            self.transformers.feed_audio(chunk)
            if self.listen_mode == ListeningMode.CONTINUOUS:
                self.stt_audio_bytes += chunk
                self.stt_chunks.append(chunk)

    def _confirmation_sound(self, chunk: bytes):
        self._chunk_info.is_listen_sound = True
        if self.instant_listen:
            LOG.debug("instant_listen is on")
            self.confirmation_seconds_left = 0
            self.state = ListeningState.BEFORE_COMMAND
            LOG.debug(f"STATE: {self.state}")
            self._before_cmd(chunk)
            return

        # skip STT buffer if instant_listen is NOT set
        # Recording voice command, but user has not spoken yet
        self.transformers.feed_audio(chunk)
        self.confirmation_seconds_left -= self.mic.seconds_per_chunk
        if self.confirmation_seconds_left <= 0:
            self.state = ListeningState.BEFORE_COMMAND
            LOG.debug(f"STATE: {self.state}")

    def _before_cmd(self, chunk: bytes):
        """
        Handle audio chunks after WW detection or listen triggered, before VAD
        has detected any speech.
        @param chunk: bytes of audio captured
        """
        # Recording voice command, but user has not spoken yet
        self.transformers.feed_audio(chunk)

        self.stt_audio_bytes += chunk
        self.stt_chunks.append(chunk)
        while self.stt_chunks:
            stt_chunk = self.stt_chunks.popleft()
            self.stt.stream_data(stt_chunk)
            if self.fallback_stt is not None:
                self.fallback_stt.stream_data(stt_chunk)

            self.timeout_seconds_left -= self.mic.seconds_per_chunk
            self.timeout_seconds_with_silence_left -= self.mic.seconds_per_chunk
            if (
                self.timeout_seconds_with_silence_left <= 0
                or self.timeout_seconds_left <= 0
            ):
                # Recording has timed out
                self.state = ListeningState.AFTER_COMMAND
                LOG.debug(f"STATE: {self.state}")
                break

            # Wait for enough speech before looking for the end of the
            # command (silence).
            try:
                self._chunk_info.is_speech = not self.vad.is_silence(stt_chunk)
            except Exception as e:
                LOG.exception(
                    f"Error processing chunk of "
                    f"size={len(stt_chunk)} with "
                    f"SR={self.vad.sample_rate}: {e}"
                )

            if self._chunk_info.is_speech:
                self.speech_seconds_left -= self.mic.seconds_per_chunk
                if self.speech_seconds_left <= 0:
                    # Voice command has started, so start looking for the
                    # end.
                    self.state = ListeningState.IN_COMMAND
                    self.silence_seconds_left = self.silence_seconds
                    LOG.debug(f"STATE: {self.state}")
                    break
            else:
                # Reset
                self.speech_seconds_left = self.speech_seconds

    def _in_cmd(self, chunk: bytes):
        """
        Handle audio chunks after VAD has identified speech and before the end
        of user speech is identified
        @param chunk: bytes of audio captured
        """
        self.transformers.feed_speech(chunk)

        # Recording voice command until user stops speaking
        self.stt_audio_bytes += chunk
        self.stt_chunks.append(chunk)
        while self.stt_chunks:
            stt_chunk = self.stt_chunks.popleft()

            self.stt.stream_data(stt_chunk)
            if self.fallback_stt is not None:
                self.fallback_stt.stream_data(stt_chunk)

            self.timeout_seconds_left -= self.mic.seconds_per_chunk
            if self.timeout_seconds_left <= 0:
                # Recording has timed out
                self.state = ListeningState.AFTER_COMMAND
                LOG.debug(f"STATE: {self.state}")
                break

            # Wait for enough silence before considering the command to be
            # ended.
            self._chunk_info.is_speech = not self.vad.is_silence(stt_chunk)
            if not self._chunk_info.is_speech:
                self.silence_seconds_left -= self.mic.seconds_per_chunk
                if self.silence_seconds_left <= 0:
                    # End of voice command detected
                    self.state = ListeningState.AFTER_COMMAND
                    LOG.debug(f"STATE: {self.state}")
                    break
            else:
                # Reset
                self.silence_seconds_left = self.silence_seconds

    def _validate_lang(self, lang: str) -> str:
        """
        ensure lang classification from speech is one of the valid langs
        if not then drop classification, as there are no speakers of that
        language around this device
        @param lang: BCP-47 language code to evaluate
        @return: validated language (or default)
        """
        default_lang = Configuration().get("lang", "en-us")
        valid_langs = [default_lang] + Configuration().get("secondary_langs", [])
        valid_langs = [lg.lower().split("-")[0] for lg in valid_langs]
        lang2 = lang.lower().split("-")[0]
        if lang2 in valid_langs:
            if lang2 != default_lang.lower().split("-")[0]:
                LOG.info(f"replaced {default_lang} with {lang}")
                return lang
        else:
            LOG.warning(
                f"ignoring classification: {lang} is not in enabled "
                f"languages: {valid_langs}"
            )

        return default_lang

    @staticmethod
    def _drop_empty(
        utts: Optional[List[Tuple[Optional[str], float]]],
    ) -> List[Tuple[str, float]]:
        """A plugin that heard nothing returns one empty transcription."""
        return [u for u in utts or [] if u[0] and u[0].strip()]

    def _set_stream_lang(
        self, stt: StreamingSTT, lang: str, audio: Optional[bytes]
    ) -> None:
        """
        Make a started stream use `lang`. A plugin that streams read the language
        when the stream started, so it gets the recording again.
        """
        started_in = stt.stream.language.lower().split("-")[0]
        stt.stream.language = lang
        if (
            not isinstance(stt, FakeStreamingSTT)
            and started_in != lang.lower().split("-")[0]
        ):
            stream_recording(
                stt, audio or self.stt_audio_bytes, lang, self.mic.chunk_size
            )

    def _get_tx(
        self, stt_context: dict, audio: Optional[bytes] = None
    ) -> (str, dict):
        """
        Get a string transcription of audio that was previously streamed to STT.
        @param stt_context: dict context determined by transformers service
        @param audio: full utterance audio to transcribe, None to read the
        audio as streamed to the STT buffer during recording
        @return: string transcription and dict context
        """
        # handle lang detection from speech
        lang = self.stt.lang
        if "stt_lang" in stt_context:
            lang = self._validate_lang(stt_context["stt_lang"])
            stt_context["stt_lang"] = lang

        # get text and trigger callback
        primary_failed = False
        try:
            if "stt_lang" in stt_context:
                self._set_stream_lang(self.stt, lang, audio)
            utts = self._drop_empty(self.stt.transcribe(audio, lang=lang))
        except Exception as e:
            LOG.exception(f"Primary STT transcription failed: {str(e)}")
            LOG.exception("STT failed")
            utts = []
            primary_failed = True

        # an empty text is the right answer for a capture without speech
        if (
            not utts
            and self.fallback_stt is not None
            and (primary_failed or self.speech_heard)
        ):
            LOG.info("Attempting fallback STT plugin")
            try:
                if "stt_lang" in stt_context:
                    self._set_stream_lang(self.fallback_stt, lang, audio)
                utts = self._drop_empty(self.fallback_stt.transcribe(audio, lang=lang))
            except Exception as e:
                LOG.exception(f"Fallback STT transcription failed: {str(e)}")
                LOG.exception("Fallback STT failed")

        if not utts:
            LOG.warning("STT transcription failed!")
            stt_context["transcriptions"] = []
            return [], stt_context

        filtered = [u for u in utts if u[1] >= self.min_stt_confidence]
        if not filtered:
            # ensure min 1 transcript
            filtered = [max(utts, key=lambda k: k[1])]
            LOG.warning("STT transcription below minimum confidence level!!!")

        if filtered != utts:
            ignored = [u for u in utts if u not in filtered]
            LOG.info(f"Ignoring low confidence STT transcriptions: {ignored}")

        if len(filtered) > self.max_transcripts:
            LOG.debug(f"selecting top {self.max_transcripts} transcriptions")
            filtered = filtered[: self.max_transcripts]

        stt_context["transcriptions"] = filtered
        return filtered, stt_context

    def _vad_remove_silence(self, audio: Optional[bytes] = None) -> bytes:
        """removes silence from the STT audio using the VAD plugin
        trimmed audio will never be < 1 second

        @param audio: utterance audio to trim, defaults to the recorded
        utterance; may be audio modified by the transformers pipeline
        @return: trimmed audio, or the input audio unchanged if trimming
        did not apply
        """
        audio = audio if audio is not None else self.stt_audio_bytes
        n_chunks = len(audio) / self.mic.chunk_size
        seconds = n_chunks * self.mic.seconds_per_chunk
        LOG.debug(f"recorded {seconds} seconds of audio")
        if seconds > 1:
            extracted_speech = self.vad.extract_speech(audio)
            if extracted_speech is None:
                LOG.debug(
                    "audio appears to be full silence! skipping VAD silence removal"
                )
                return audio
            n_chunks = len(extracted_speech) / self.mic.chunk_size
            seconds2 = n_chunks * self.mic.seconds_per_chunk
            LOG.debug(
                f"removed {seconds - seconds2} seconds of silence, "
                f"trimmed audio has {seconds2} seconds"
            )
            if extracted_speech and seconds2 >= 1:
                return extracted_speech
            LOG.debug("trimmed audio is too short! skipping VAD silence removal")
        else:
            LOG.debug("skipping silence removal")
        return audio

    def _after_cmd(self, chunk: bytes):
        """
        Handle audio chunk after VAD has determined a command is ended.
        Calls `stt_audio_callback` and `text_callback` with finalized utterance
        recording and transcript. The loop is reset to the appropriate state for
        the next command.
        @param chunk: bytes of audio captured after the command ended; not
        part of the recorded utterance
        """
        # Command has ended, run the transformers pipeline over the full
        # recorded utterance before STT. When a plugin modified the audio,
        # the transformed utterance is what gets transcribed
        utterance, stt_context = self.transformers.transform(self.stt_audio_bytes)
        if isinstance(self.stt, FakeStreamingSTT) and self.remove_silence:
            utterance = self._vad_remove_silence(utterance)

        # None reads the audio streamed to the STT buffer during recording
        stt_audio = utterance if utterance != self.stt_audio_bytes else None
        utts, stt_context = self._get_tx(stt_context, stt_audio)
        LOG.info(f"Raw transcription: {utts}")
        if utts:
            LOG.debug(f"transformers metadata: {stt_context}")

        # Voice command has finished recording
        if self.stt_audio_callback is not None:
            self.stt_audio_callback(self.stt_audio_bytes, stt_context)

        self.stt_audio_bytes = bytes()

        if self.record_end_callback is not None:
            # emit record_end
            self.record_end_callback()

        # Callback to handle STT text
        if self.text_callback is not None:
            self.text_callback(utts, stt_context)

        # Back to detecting wake word
        if (
            self.listen_mode == ListeningMode.CONTINUOUS
            or self.listen_mode == ListeningMode.HYBRID
        ):
            self.state = ListeningState.WAITING_CMD
        elif self.vad_pre_wake_enabled:
            self.state = ListeningState.PRE_WAKE_VAD
        else:
            self.state = ListeningState.DETECT_WAKEWORD
        LOG.debug(f"STATE: {self.state}")

        # Clear any buffered STT chunks
        self.stt_chunks.clear()

        # Reset wakeword detector state, if available
        self.hotwords.reset()

        # Reset the VAD internal state to avoid the model getting
        # into a degenerative state where it always reports silence.
        if hasattr(self.vad, "reset"):
            LOG.debug("reset VAD")
            self.vad.reset()

        self.timeout_seconds_left = self.timeout_seconds
        self.timeout_seconds_with_silence_left = self.timeout_seconds_with_silence

    def stop(self):
        """
        Signal the VoiceLoop to stop processing audio.
        """
        self._is_running = False
