---
name: setup
description: Diagnose or configure the Town Story Engine, install approved prerequisites, select a voice and optionally render the demo.
---

# Setup

Work from the repository root and follow AGENTS.md. Run `python setup_check.py` to diagnose; report missing components and runtime limitations. Do not install on a diagnostics-only request.

1. Ask before creating personal configuration or installing anything. Use a project-local Python virtual environment. Run `python setup_check.py --init` only with approval.
2. Explain the missing packages and system tools. With approval, `python setup_check.py --fix` installs missing packages and may invoke platform package managers for Blender or FFmpeg. If an installer requires administrator access, stop and ask an authorized device administrator. Do not bypass sandboxing.
3. Rerun diagnostics. Select a voice explicitly: local recording, prepared Kokoro, online Edge TTS or optional ElevenLabs. Explain online narration transfer and potential charges. With approval, `python setup_check.py --kokoro` prepares the model. Never read or print keys.env; let the user enter keys privately.
4. With the selected voice and environment ready, render the demo only if requested and any external transfer is approved. Run `python make_video.py demo`; inspect actual output at bounce/clips/demo/out.mp4 and contact sheets if available.
5. Report what passed, what could not be checked and the next step. Never claim unavailable visual or audio verification.
