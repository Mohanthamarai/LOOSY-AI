# Wake word and voice activity detection

## Purpose

Describe the gates used to identify speech and optionally wait for an activation phrase.

## Voice activity detection

The audited pipeline includes energy/RMS logic and optional WebRTC VAD paths. Audio is segmented or screened before recognition. faster-whisper can also apply its own VAD filter. Noise suppression and RNNoise paths are optional rather than universal prerequisites.

## Wake phrase

The source snapshot supports an OpenWakeWord path and a fallback phrase-check approach based on VAD plus local speech recognition. Configuration contains a default wake phrase in the audited report. Phrase detection is environment- and model-dependent; do not claim a single detector is always active.

## Flow and references

Audio preparation → VAD → optional wake gate → optional owner check → STT. References: `backend/app/voice/wake_word.py`, `vad.py`, `pipeline.py`, `backend/app/api/voice_pipeline.py` and `backend/app/core/config.py`.

## Limitations

The research does not report device-level false accept/false reject rates or microphone tests. Background noise, distance, sample rate and optional dependencies can change behavior.
