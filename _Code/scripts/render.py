#!/usr/bin/env python3
"""Render all six Manim scenes (in parallel) and concatenate into a silent film.

Usage:
    python _Code/scripts/render.py                 # fast 480p15 preview
    python _Code/scripts/render.py --quality final # 1920x1080 @ 30fps
    python _Code/scripts/render.py --scenes 1 3    # specific scenes only
"""
import argparse
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

CODE_DIR = Path(__file__).resolve().parent.parent
ROOT_DIR = CODE_DIR.parent
TIMING = json.loads((CODE_DIR / "timing.json").read_text())
SCENES = TIMING["scenes"]
VENV_PY = ROOT_DIR / ".venv" / "bin" / "python"
PYTHON = str(VENV_PY) if VENV_PY.exists() else sys.executable

QUALITY = {
    "preview": (["-ql"], "480p15", ROOT_DIR / "renders" / "previews", "preview_full.mp4"),
    "final": (["-qh", "--frame_rate", "30"], "1080p30", ROOT_DIR / "renders" / "silent_video", "silent_full.mp4"),
}


def probe_duration(path: Path) -> float:
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)],
        capture_output=True, text=True, check=True,
    ).stdout
    return float(out)


def render_scene(number: int, quality: str):
    flags, qdir, out_dir, _ = QUALITY[quality]
    cls = SCENES[number - 1]["class"]
    cmd = [
        PYTHON, "-m", "manim", *flags,
        "--media_dir", str(ROOT_DIR / "renders" / "media" / f"scene{number}"),
        "--progress_bar", "none",
        str(CODE_DIR / "main.py"), cls,
    ]
    t0 = time.time()
    proc = subprocess.run(cmd, cwd=CODE_DIR, capture_output=True, text=True)
    produced = ROOT_DIR / "renders" / "media" / f"scene{number}" / "videos" / "main" / qdir / f"{cls}.mp4"
    if proc.returncode != 0 or not produced.exists():
        log = ROOT_DIR / "renders" / f"scene{number}_error.log"
        log.parent.mkdir(parents=True, exist_ok=True)
        log.write_text(proc.stdout + "\n" + proc.stderr)
        raise RuntimeError(f"Scene {number} ({cls}) failed — see {log}")
    target = out_dir / f"scene{number}.mp4"
    shutil.copyfile(produced, target)
    return number, target, time.time() - t0


def concat(files, target: Path):
    with tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False) as lst:
        lst.writelines(f"file '{f.resolve()}'\n" for f in files)
    try:
        subprocess.run(
            ["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst.name,
             "-c", "copy", "-movflags", "+faststart", str(target)],
            check=True,
        )
    finally:
        os.unlink(lst.name)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--quality", choices=QUALITY, default="preview")
    ap.add_argument("--scenes", type=int, nargs="+", choices=range(1, len(SCENES) + 1),
                    default=list(range(1, len(SCENES) + 1)))
    ap.add_argument("--jobs", type=int, default=max(1, min(len(SCENES), (os.cpu_count() or 2) // 2)))
    args = ap.parse_args()

    out_dir = QUALITY[args.quality][2]
    out_dir.mkdir(parents=True, exist_ok=True)
    print(f"Rendering scenes {args.scenes} at '{args.quality}' with {args.jobs} workers...")
    failures = []
    with ThreadPoolExecutor(args.jobs) as pool:
        futs = [pool.submit(render_scene, n, args.quality) for n in args.scenes]
        for fut in futs:
            try:
                n, path, secs = fut.result()
                plan = sum(s["seconds"] for s in SCENES[n - 1]["segments"])
                print(f"  scene {n}: {probe_duration(path):6.2f}s (plan {plan:.2f}s) in {secs:5.1f}s -> {path.relative_to(ROOT_DIR)}")
            except RuntimeError as e:
                failures.append(str(e))
                print(f"  FAILED: {e}")
    if failures:
        sys.exit(1)

    if sorted(args.scenes) == list(range(1, len(SCENES) + 1)):
        full = out_dir / QUALITY[args.quality][3]
        concat([out_dir / f"scene{n}.mp4" for n in range(1, len(SCENES) + 1)], full)
        d = probe_duration(full)
        print(f"Joined silent film: {full.relative_to(ROOT_DIR)} ({int(d // 60)}:{d % 60:05.2f})")


if __name__ == "__main__":
    main()
