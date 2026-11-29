# Security and privacy

This local engine is not a sandbox. Review instructions and scripts before granting trust in a normal restricted Codex workspace. Do not grant blanket filesystem, network or administrator permissions.

- Use a local virtual environment and review dependencies and installers. Dependencies are not fully locked or independently audited. Keep Python, Blender and FFmpeg patched.
- Ordinary rendering uses plan.json with the trusted engine. The developer-only Python scene interface remains executable code; never run untrusted scenes or scripts.
- Keep credentials private in environment variables or keys.env; never include them in prompts, logs, commits or screenshots. Prefer scoped, expiring keys. Never use a Roblox session cookie.
- Online Edge TTS and ElevenLabs receive narration. Roblox requests contact external servers. Kokoro preparation downloads models; explicitly approve each such operation. No silent provider fallback.
- Treat downloaded assets, media and metadata as untrusted. Binary provenance, full dependency locking, download integrity and parser limits remain follow-up work. No independent security certification is claimed.

Report vulnerabilities privately to the maintainer, without credentials.
