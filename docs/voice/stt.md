# Speech recognition

## Purpose

Document speech-to-text behavior in the inspected backend.

## Implementation

The local path uses faster-whisper through `backend/app/voice/stt.py`. Voice routes support transcription and a broader pipeline in `backend/app/api/voice_pipeline.py`. Audio may pass through decoding, resampling, noise handling, VAD and wake checks before recognition.

## Inputs and outputs

Input is route-specific audio data or an audio segment. The recognition service returns text and associated status/metadata. The resulting text may be sent into chat/agent handling, subject to route behavior and authentication controls.

## Dependencies

The model/package must be installed and accessible, with compatible audio libraries and hardware for live capture. Test research reports two voice integration skips because STT was unavailable in that test environment.

## Limitations

No word error rate, language coverage, latency or microphone compatibility benchmark is claimed. See [Testing](../engineering/testing.md).
