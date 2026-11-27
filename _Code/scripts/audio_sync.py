#!/usr/bin/env python3
"""Mux the rendered silent scenes with AI narration tracks into Gradient_Video.mp4."""
import argparse
import json
import subprocess
import sys
from pathlib import Path

CODE_DIR = Path(__file__).resolve().parent.parent
ROOT_DIR = CODE_DIR.parent
TIMING = json.loads((CODE_DIR / "timing.json").read_text())
N_SCENES = len(TIMING["scenes"])


def duration(path: Path) -> float:
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)],
        capture_output=True, text=True, check=True,
    ).stdout
    return float(out)


def build_and_mux(args):
    vdir = ROOT_DIR / args.video_dir
    adir = ROOT_DIR / args.audio_dir
    out_path = ROOT_DIR / args.out

    inputs, filters, labels, plan = [], [], [], []
    total = 0.0

    for i in range(N_SCENES):
        n = i + 1
        video = vdir / f"scene{n}.mp4"
        audio = adir / f"scene{n}.wav"
        if not video.exists():
            sys.exit(f"Missing {video} — run render.py first.")
        if not audio.exists():
            sys.exit(f"Missing {audio} — run tts.py first.")

        dv = duration(video)
        da = duration(audio)
        hold = max(0.0, da - dv)
        length = max(dv, da)

        inputs += ["-i", str(video)]
        vi = len(inputs) // 2 - 1
        inputs += ["-i", str(audio)]
        ai = len(inputs) // 2 - 1

        vf = f"[{vi}:v]settb=AVTB,fps=30"
        if hold > 0.02:
            vf += f",tpad=stop_mode=clone:stop_duration={hold:.3f}"
        filters.append(vf + f",trim=0:{length:.3f},setpts=PTS-STARTPTS[v{i}]")
        filters.append(
            f"[{ai}:a]aresample=48000,aformat=sample_fmts=fltp:channel_layouts=stereo,"
            f"apad,atrim=0:{length:.3f}[a{i}]"
        )
        labels.append(f"[v{i}][a{i}]")
        plan.append(f"  scene {n}: video={dv:6.2f}s  audio={da:6.2f}s  final={length:6.2f}s")
        total += length

    filters.append(f"{''.join(labels)}concat=n={N_SCENES}:v=1:a=1[v][voice_raw]")
    filters.append("[voice_raw]loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000[voice]")

    out_path.parent.mkdir(parents=True, exist_ok=True)
    cmd = [
        "ffmpeg", "-y", "-v", "error", "-stats",
        *inputs,
        "-filter_complex", ";".join(filters),
        "-map", "[v]", "-map", "[voice]",
        "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", "-r", "30",
        "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart",
        str(out_path),
    ]
    print("Audio sync plan:")
    print("\n".join(plan))
    print(f"  total  : {int(total // 60)}:{total % 60:05.2f} ({total:.2f}s)")
    if total > 420:
        print("WARNING: Video exceeds 7:00 strict maximum!")
    subprocess.run(cmd, check=True)
    d = duration(out_path)
    print(f"Wrote {out_path.relative_to(ROOT_DIR)} ({int(d // 60)}:{d % 60:05.2f})")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--video-dir", default="renders/silent_video")
    ap.add_argument("--audio-dir", default="audio")
    ap.add_argument("--out", default="Gradient_Video.mp4")
    args = ap.parse_args()
    build_and_mux(args)


if __name__ == "__main__":
    main()
