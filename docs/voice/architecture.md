# Voice architecture

## Purpose

Map the backend voice request path and distinguish it from visual UI effects.

```mermaid
flowchart LR
  AUDIO[Uploaded or captured audio] --> DECODE[Decode / resample]
  DECODE --> NOISE[Optional denoise]
  NOISE --> VAD[Energy or optional WebRTC VAD]
  VAD --> WAKE[Wake gate if enabled]
  WAKE --> AUTH[Optional owner verification / challenge]
  AUTH --> STT[Local faster-whisper STT]
  STT --> CHAT[Chat / agent request]
  CHAT --> TEXT[Assistant response]
  TEXT --> TTS[Piper ONNX or pyttsx3/SAPI fallback]
  TTS --> PLAY[Audio output]
```

## Components

- API and WebSocket routes: `backend/app/api/voice_pipeline.py`.
- Pipeline, capture and VAD: `backend/app/voice/pipeline.py`, `audio_capture.py`, `vad.py`.
- Wake phrase: `backend/app/voice/wake_word.py` and related implementation.
- Recognition: `backend/app/voice/stt.py` using faster-whisper in the documented local path.
- Identity/challenge: `master_voice.py`, `speaker_verification.py`, `challenge.py`.
- Speech output: `backend/app/services/tts.py`, with local engines and Windows fallback paths.

## Inputs and outputs

Input routes accept audio payloads and/or transcription requests. Output can include recognized text, pipeline status, assistant response and generated speech data depending on route. Device capture is a separate backend capability; the audited Web UI mic control is labeled preview/no microphone recording.

## Dependencies and limitations

Availability depends on optional audio packages, model files, audio hardware, Windows APIs and device permissions. Accuracy, latency, anti-spoof performance and cross-device behavior were not benchmarked in the supplied research.
