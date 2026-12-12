# Speech synthesis

## Purpose

Describe the documented local speech output paths.

## Engines

The source audit identifies Piper ONNX as a preferred local engine and `pyttsx3`/Windows SAPI as a fallback. Main implementation: `backend/app/services/tts.py`; API routes are mounted in `backend/app/main.py` and associated TTS modules.

## Flow

Assistant response text is passed to a selected local synthesis path. Depending on the route, audio may be generated as a file/response or played through a local output service. The exact playback/UI behavior is route-specific.

## Dependencies and limits

The ONNX runtime, voice model/config files, Python audio packages and Windows SAPI availability affect operation. No voice quality, latency or device compatibility benchmark is claimed. TTS availability does not establish microphone recording support in the Web UI.
