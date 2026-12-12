# Voice authentication

## Purpose

Explain the separate owner-verification components without treating voice matching as general API authentication.

## Source components

The inspected source includes enrollment, speaker verification, challenge and voice-auth routes. Main references include `backend/app/voice/master_voice.py`, `speaker_verification.py`, `auth.py`, `challenge.py`, `backend/app/api/voice_auth.py` and voice-pipeline approval challenge endpoints.

## Conceptual flow

Enrollment stores a voice representation. A protected operation may request speaker verification and/or a challenge. The action approval remains a separate tool control. The source research describes encrypted template storage and single-use challenge mechanisms, but actual deployment readiness depends on local setup and security configuration.

## Security considerations

Voice biometrics are sensitive data. Never publish recordings, templates, enrollment samples or local credential stores. Code presence is not evidence of biometric accuracy, liveness detection, resistance to replay, key rotation or independent security review. A voice match does not replace API authentication.

## Status

Partial; live hardware path, model assets, false accept/false reject rates and attack resistance are not verified by the supplied research.
