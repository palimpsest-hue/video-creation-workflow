#!/usr/bin/env python3
"""Extract QC frames from a video: first, middle, last plus evenly spaced frames.

Usage: extract_frames.py <video> <out_dir> [count]
Only calls local ffprobe/ffmpeg. No network, no credentials.
"""
import json
import subprocess
import sys
from pathlib import Path


def main() -> int:
    if len(sys.argv) < 3:
        print(__doc__)
        return 2
    video, out_dir = sys.argv[1], Path(sys.argv[2])
    count = int(sys.argv[3]) if len(sys.argv) > 3 else 6
    out_dir.mkdir(parents=True, exist_ok=True)

    probe = subprocess.run(
        ["ffprobe", "-v", "quiet", "-print_format", "json",
         "-show_format", "-show_streams", video],
        capture_output=True, text=True, check=True)
    info = json.loads(probe.stdout)
    duration = float(info["format"]["duration"])
    vstream = next(s for s in info["streams"] if s["codec_type"] == "video")
    print(f"duration={duration:.2f}s size={vstream['width']}x{vstream['height']}")

    times = sorted({round(duration * i / (count + 1), 2) for i in range(1, count + 1)}
                   | {0.1, round(duration - 0.1, 2)})
    for idx, t in enumerate(times, 1):
        out = out_dir / f"frame_{idx:02d}_{t:.1f}s.png"
        subprocess.run(
            ["ffmpeg", "-v", "error", "-ss", str(t), "-i", video,
             "-frames:v", "1", "-y", str(out)], check=True)
        print(f"  {out.name}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
