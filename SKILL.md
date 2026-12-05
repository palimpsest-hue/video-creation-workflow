# Video Creation Workflow (Fused)

A fused, landing-ready pipeline distilled from 15 open-source projects (muse-video-skill, muse-video-prompt-skill, Muse-animated-short-film, motion-design-skill, Remotion skills, Chatterbox, Stable Audio, WhisperX, FunClip, PySceneDetect, VideoLingo, video2x, MuseLink, awesome-muse-skills, FFmpeg). Full source mapping, templates and command recipes live in `references/workflow-details.md` beside this file. Read it before the first run of a project and whenever a stage fails.

## Route the project first

- Ask only three intake questions before any work, and stop if they are unanswered: target duration, language, and aspect ratio (16:9 or 9:16).

- Pick exactly one of three routes by where the picture comes from, and write the choice into the project brief.
  - Route A, generated video: AI video clips carry the picture, for short videos and animated shorts.
  - Route B, code video: Remotion or Three.js plus GSAP renders the picture frame by frame, for explainers, data, product motion and anything that must be exact and repeatable.
  - Route C, source re-edit: the user supplies long footage, and the job is cutting, subtitling, translating or highlight extraction.

- Default to Route B when the content is text, data, diagrams or a repeatable template, because code rendering is deterministic and reruns are free.

- Default to Route A only when the shot needs real or animated photographed motion that code cannot fake convincingly.

## Run the environment check before promising anything

- Check the local toolchain once per project with `muse.exec`: `ffmpeg -version`, `ffprobe`, `node --version`, and whether a GPU is present.

- Treat this VM as a no-GPU environment unless the check proves otherwise: FFmpeg, Node and Python work, while Chatterbox, Stable Audio, WhisperX full models and video2x do not run at production speed here.

- Route heavy jobs (voice cloning, AI music generation, large WhisperX models, super-resolution and frame interpolation) to the user's own GPU machine when one is connected, and say so in the plan instead of silently downgrading quality.

- State the current hard limits in the brief before generation: Muse built-in video has been region-blocked upstream (403 video_not_available, still blocked 2026-12-01 in the source repo), built-in video face-lock is weak, and a single generated clip is about 10 seconds.

## Lock a creative package before generating anything

- Run a six-role virtual crew pass on paper, loading only the role needed at each step: Director, Writer, Cinematographer, Art Director, VFX, Sound Designer.

- Produce the creative package as files, not chat text: brief, script, shot list or storyboard, art direction with a hex palette, character or subject lock sheet, and one compiled prompt per shot.

- Reference style by naming a known case or work (for example a named ad or film) instead of describing a mood in adjectives, because a name carries more shared technique than a paragraph.

- Give every reusable asset an ID (characters, products, key props, keyframes) and cite assets by ID everywhere downstream, never by re-description, so references cannot drift between shots.

- Keep the subtitle layer and the audio layer as separate briefs from the picture prompts, each compiled later on its own track.

- Apply the Director gate: review each stage at most 2 rounds, then lock it. Reopening a locked stage requires naming what changed.

- Use the fast-track variant (merge script and storyboard into one pass) only for a single-scene piece under 30 seconds with no recurring character.

## Build the picture

- For Route A, write every shot prompt in the six-part template: duration and aspect, subject, setting, timed beats, camera language, audio and dialogue, restrictions. Fill it from the locked package without rewriting the user's approved wording.

- For Route A animation, generate a character sheet first (multiple angles plus expressions) and lock it, then generate keyframes K1 to K(N+1) so consecutive clips share a first frame and a last frame and can match-cut.

- For Route A, keep every reference image in the same aspect ratio as the target output, and generate each clip from its first frame toward its last frame.

- For Route B, decide motion before writing animation code using the three pillars: why it moves, what property moves, and how it should feel. Pick one motion personality per project and take durations, easing and stagger from the tables in the reference file.

- For Route B, apply the adapted Disney principles that matter on screen: anticipation before a move, ease-out entrances, follow-through on stops, and no linear motion except mechanical subjects.

- For Route C, detect scene cuts deterministically first (PySceneDetect logic, or FFmpeg scene detection as the local fallback) and split the footage into shots before any human or AI judgement about content.

- For Route C, transcribe before cutting: highlight selection follows the transcript (the FunClip principle), never scrubbing by eye alone.

## Verify every segment before assembly

- Extract frames from every generated or rendered segment with `scripts/extract_frames.py` (full path under this skill folder) before the segment is accepted.

- Write the verdict per segment in the project tracking file: what matched the prompt, what drifted (face, hands, text, signage, proportions, continuity), and the decision (accept, regenerate with the named fix, or drop the shot).

- Regenerate a failed segment at most twice with a changed variable each time. A third failure means redesign the shot, not another roll of the same prompt.

- Never promise face-lock on generated video. When a project needs a locked face across shots, say so at intake and route to a locked reference workflow or Route B compositing instead.

## Produce audio and subtitles as separate layers

- Write the voiceover script as its own file with time marks per line, in a storytelling register, after the picture is locked, not before.

- Choose the voice route in this order: Muse built-in speech for drafts and ordinary narration, Chatterbox-style cloning only for the user's own voice or a voice they have the rights to, on a GPU machine, and a human recording when the piece is a flagship release.

- Brief music and sound effects as text prompts with duration, mood, instrumentation and the exact hit points, and generate or source them separately from the voice so levels can be mixed independently.

- Build subtitles from word-level timestamps when accuracy matters (WhisperX logic: transcribe, align per word, label speakers), and split subtitle lines by meaning, never by raw character count (the VideoLingo principle).

- For translated subtitles, follow the fixed order: transcribe, split by meaning, translate, re-time to the new text, then dub only if the user asked for dubbing.

## Assemble and export deterministically

- Normalize every segment before joining: same resolution, frame rate, codec and loudness, using the FFmpeg recipes in the reference file. Most stitching failures are mismatched segments, not bad clips.

- Join with the FFmpeg concat demuxer, mix voice over music with ducking, and burn subtitles only at export, keeping a clean master without burned subtitles.

- Export two files by default: the platform file (aspect, resolution and bitrate for the named destination) and an archive master.

- Run video2x-style upscaling or frame interpolation only as an optional final step, only on a GPU machine, and never as a fix for a bad source segment.

## Close the loop

- Run the final QC checklist from the reference file on the exported file itself (not the project): duration, aspect, black frames, silence gaps, subtitle sync, loudness, and first-frame and last-frame thumbnails.

- Save a case card for every finished or failed project in the project folder: the prompts that worked, the drift that happened, the fix that solved it, and the cost in generations. The case library is what makes the next project faster.

- Deliver the video file as an attachment with its duration, resolution and route stated in one line, and name any segment that was accepted with known drift.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with the custom connector setup skill, or build a custom connector.
