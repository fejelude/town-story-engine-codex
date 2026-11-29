# Town Story Engine for Codex

Create original "In this town..." vertical Roblox-style stories with OpenAI Codex: expressive animation, readable staging, narration, captions, sound and cinematic shots. Codex plans and checks the work; Python, Blender and FFmpeg produce the video locally. This community fork is not affiliated with OpenAI or Roblox.

## Get started

1. Clone or download this repository: https://github.com/fejelude/town-story-engine-codex.
2. Open its root (containing AGENTS.md) in a local Codex desktop or CLI session. See [official Codex documentation](https://developers.openai.com/codex) for platform setup.
3. Ask `$setup` to check the project. Review individual installation and network permission requests.
4. Ask `$town-story-scripts` for ideas, `$make-town-video` to produce an approved story, or `$new-character` to customize the cast.

The four repo-local skills live under .agents/skills/. Keep the whole repository, including assets; skill files alone are not the rendering engine. If skills are not discovered, reopen the project or start a new session. See [TUTORIAL.md](TUTORIAL.md).

## Requirements and output

Python 3.10+, Blender (4.2+ recommended), FFmpeg, sufficient disk space and a local Python virtual environment. Remote environments may lack rendering tools. Codex access depends on your account; a separate OpenAI API key is not required by this engine in a normal authenticated Codex session.

Final video: bounce/clips/<name>/out.mp4 (1080x1920). Bundled characters, props, locations, staging checks and contact sheets are included. [Quality rubric](docs/QUALITY.md) explains how to review and improve each output.

Select a voice explicitly: Edge TTS sends narration online; Kokoro runs locally after approved model preparation; ElevenLabs is optional and sends narration to its API, potentially incurring charges. A local recording is also supported. See [SECURITY.md](SECURITY.md).

## Commands

Use the project virtual environment. Review each install before running it.

```sh
python setup_check.py
python setup_check.py --init
python setup_check.py --fix
python make_video.py cast
python make_video.py demo
python make_video.py new my_video --script scripts/my_video.txt
# Stage plan.json using bounce/STORY_PIPELINE.md, then:
python make_video.py voice my_video --target 45
python make_video.py check my_video
python make_video.py preview my_video
python make_video.py final my_video
```

## License

The code and documentation are MIT licensed; retain [LICENSE](LICENSE) and original attribution. Third-party assets retain their respective terms; review rights before redistribution. See [sound licenses](assets/sfx/LICENSES.md), [texture licenses](assets/textures/LICENSES.md) and the bundled font licenses.
