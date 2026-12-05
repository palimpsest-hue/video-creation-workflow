# Video Creation Workflow

An end-to-end, agent-ready workflow for creating finished videos with AI: virtual-crew pre-production, a locked creative package, per-segment generation with frame-level verification, decoupled audio/subtitle layers, and deterministic FFmpeg assembly.

Distilled and fused from 15 open-source projects (muse-video-skill, muse-video-prompt-skill, Muse-animated-short-film, motion-design-skill, Remotion skills, Chatterbox, Stable Audio, WhisperX, FunClip, PySceneDetect, VideoLingo, video2x, MuseLink, awesome-muse-skills, FFmpeg).

## What it does

- **Routes the project first** — three production routes (AI-generated video / code-rendered video with Remotion or Three.js + GSAP / source re-edit), chosen by where the picture comes from.
- **Locks a creative package before generating anything** — brief, script, shot list, art direction with hex palette, character/subject lock sheets, and one compiled prompt per shot, with reusable assets cited by ID so references cannot drift between shots.
- **Verifies every segment** — frame extraction and per-segment QC before assembly, instead of discovering failures in the final render.
- **Keeps audio and subtitles decoupled** — separate layers compiled on their own tracks, then assembled deterministically with FFmpeg.
- **States its limits up front** — environment check (GPU/no-GPU), known upstream limits, and routing of heavy jobs (voice cloning, super-resolution) to suitable hardware.

## Repository layout

- `SKILL.md` — the full workflow: routing, environment check, creative-package lock, generation, verification, assembly.
- `references/workflow-details.md` — source mapping to the 15 upstream projects, templates and command recipes.
- `scripts/extract_frames.py` — frame-extraction helper used by the verification stage.

## Usage

Load `SKILL.md` as the operating playbook for an AI agent (or as a checklist for a human producer), read `references/workflow-details.md` before the first run of a project, and follow the stage gates in order.

## License

MIT
