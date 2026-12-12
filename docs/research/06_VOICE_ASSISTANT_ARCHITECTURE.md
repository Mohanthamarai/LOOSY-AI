# Voice Assistant Architecture

## Implemented voice modules

| Component | Path | Responsibility | Status |
|---|---|---|---|
| Audio capture | `backend/app/voice/audio_capture.py` | WASAPI, PyAudio, and local microphone abstractions | Implemented, platform-dependent |
| Noise suppression | `backend/app/voice/noise.py` | RNNoise/noisereduce/high-pass/AGC quality metrics | Partial/optional |
| VAD | `backend/app/voice/vad.py` | RMS/ZCR/WebRTC speech segment detection | Implemented |
| Wake word | `backend/app/voice/wakeword.py`, `wake_word.py` | Text/audio wake-word checking | Partial/platform-dependent |
| STT | `backend/app/voice/stt.py` | faster-whisper transcription | Implemented if installed/model available |
| TTS | `backend/app/services/tts.py`, `backend/app/voice/tts_streaming.py` | pyttsx3 streaming/native synthesis | Implemented with platform fallback |
| Voice auth | `backend/app/voice/master_voice.py`, `auth.py`, `speaker_verification.py` | Enrollment, embeddings, verification, PIN/challenges | Implemented/partial |
| Emotion | `backend/app/voice/emotion.py` | Audio/text/fused emotion classification | Implemented |
| Skills | `backend/app/voice/skills/` | timer, weather, translation, device control | Implemented |
| Voice pipeline | `backend/app/voice/pipeline.py` | End-to-end orchestration | Implemented |
| Diagnostics | `backend/app/voice/diagnostics.py` | stage latencies and success metrics | Implemented |

## Audio lifecycle

1. Capture PCM/WAV from microphone or decode base64 input.
2. Validate minimum duration for REST pipeline.
3. Suppress noise and calibrate quality.
4. Run VAD to identify speech segments.
5. If required, check wake word from audio.
6. Run STT and detect language.
7. Emotion analysis.
8. Text wake-word extraction and voice skill dispatch.
9. Route command through the agent graph.
10. Generate text and voice response.
11. Stream/synthesize TTS.
12. Return transcript, response, audio, latencies, and error fields.

## Streaming

`backend/app/api/voice_pipeline.py` implements a `/api/v1/voice/ws/stream` WebSocket and REST streaming endpoints. `StreamingTTSService` yields audio chunks and supports sentence streaming.

## Pipeline error handling

- 400 for invalid base64, too short audio, or missing transcript/audio.
- 413 for oversized base64 payload.
- No-speech and wake-word-missed terminal results.
- Provider fallbacks and status fields.
- Diagnostics records wake/VAD/STT/TTS/LLM and exceptions.

## Authentication behavior

Pre-transcribed text is explicitly marked `is_authorized=False`; a complete biometric audio flow can proceed through voice authorization. Voice auth data and templates are stored locally; master templates use machine entropy/DPA PI and ONNX where available.
