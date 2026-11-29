# Your first video with Codex

Open the whole repository in a local Codex session. Follow [official Codex documentation](https://developers.openai.com/codex) to install and sign in. Review AGENTS.md and the four skills before trusting the project. Keep normal sandbox and permission settings.

1. Ask "$setup — check what is installed without changing anything." Review the proposed fixes. Use a local Python virtual environment; review trusted installers and package managers before approval. If administrator access is required, stop and ask an authorized device administrator.
2. Initialize local configuration when ready. Choose a local recording, prepared Kokoro, online Edge TTS, or optional ElevenLabs. Online services receive narration. Keep API keys out of chat and Git; do not include private details in narration.
3. Ask "$town-story-scripts — give me three original 45-second In This Town ideas with visual hooks and a satisfying ending." Pick one and approve or revise the script.
4. Ask "$make-town-video — turn the approved script into a video; use bundled characters, preview and verify before rendering." Codex stages every beat, runs checks, reviews preview images and fixes defects.
5. Review the actual output at bounce/clips/<name>/out.mp4. Watch and listen for timing, readability, quality and continuity. If Codex cannot inspect images or audio, review them yourself. Publishing is your decision.

## Troubleshooting

- Missing skill: reopen the repository root and start a new Codex session.
- Missing tools: request a diagnostic; review the proposed installation.
- Slow render: reduce render jobs with permission; keep sandbox enabled.
- Voice error: fix the selected provider or explicitly select a different one.
- Missing visual action: revise the staging and repeat checks and preview.
- Never provide Roblox passwords or session cookies.

Use [docs/QUALITY.md](docs/QUALITY.md) to diagnose a mediocre result.
