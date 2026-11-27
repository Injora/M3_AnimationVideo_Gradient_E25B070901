#!/usr/bin/env python3
"""Validate mathematics, narration timing, rendered 1080p MP4, and export narration script."""
import json
import math
import subprocess
import sys
from fractions import Fraction as Fr
from pathlib import Path

CODE_DIR = Path(__file__).resolve().parent.parent
ROOT_DIR = CODE_DIR.parent
sys.path.insert(0, str(CODE_DIR))

from utilities.maths import (  # noqa: E402
    F_AT_P0,
    GRAD_AT_P0,
    GRAD_NORM_AT_P0,
    P0,
    U_DESCENT,
    U_EAST,
    U_STAR,
    U_TANGENT,
    U_TILT,
    directional_derivative_exact,
    f_exact,
    grad_exact,
    terrain,
    terrain_grad,
)

TIMING = json.loads((CODE_DIR / "timing.json").read_text())
failures = []


def check(ok: bool, what: str):
    print(f"  {'PASS' if ok else 'FAIL'}  {what}")
    if not ok:
        failures.append(what)


def verify_maths():
    print("Mathematics")
    check(f_exact(*P0) == 17 and F_AT_P0 == 17, "f(3, 2) = 3^2 + 2(2^2) = 17")
    check(grad_exact(*P0) == (Fr(6), Fr(8)) and GRAD_AT_P0 == (6, 8), "grad f(3, 2) = (2*3, 4*2) = (6, 8)")
    check(GRAD_NORM_AT_P0 == 10 and 6**2 + 8**2 == 100, "||grad f(3, 2)|| = sqrt(36 + 64) = 10")
    check(U_STAR[0]**2 + U_STAR[1]**2 == 1, "u* = (0.6, 0.8) is a unit vector")
    check(U_TILT[0]**2 + U_TILT[1]**2 == 1, "u_2 = (0.8, 0.6) is a unit vector")
    check(U_TANGENT[0]**2 + U_TANGENT[1]**2 == 1, "u_perp = (0.8, -0.6) is a unit vector")

    check(directional_derivative_exact(*P0, *U_EAST) == Fr(6), "D_u1 f = 6 for u1 = (1, 0)")
    check(directional_derivative_exact(*P0, *U_TILT) == Fr(48, 5), "D_u2 f = 9.6 for u2 = (0.8, 0.6)")
    check(directional_derivative_exact(*P0, *U_STAR) == Fr(10), "D_u* f = 10 (maximum) for u* = (0.6, 0.8)")
    check(directional_derivative_exact(*P0, *U_TANGENT) == Fr(0), "D_u_perp f = 0 for u_perp = (0.8, -0.6)")
    check(directional_derivative_exact(*P0, *U_DESCENT) == Fr(-10), "D_-u* f = -10 (steepest descent)")

    # Linear approximation check: step ds = 0.1 along u* = (0.6, 0.8)
    x1, y1 = Fr(3) + Fr(1, 10) * U_STAR[0], Fr(2) + Fr(1, 10) * U_STAR[1]
    exact_next = f_exact(x1, y1)
    check(exact_next == Fr(180164, 10000), "f(3.06, 2.08) = 18.0164 approx 17 + 10*0.1 = 18")

    # Finite-difference check on terrain analytical gradient
    eps = 1e-6
    for x, y in [(-0.75, -0.55), (0.4, 0.9), (-1.2, 0.3)]:
        gx, gy = terrain_grad(x, y)
        fd_x = (terrain(x + eps, y) - terrain(x - eps, y)) / (2 * eps)
        fd_y = (terrain(x, y + eps) - terrain(x, y - eps)) / (2 * eps)
        check(abs(gx - fd_x) < 1e-6 and abs(gy - fd_y) < 1e-6,
              f"terrain analytical gradient matches central diff at ({x}, {y})")


def verify_timing():
    print("Timing & Audio")
    total = 0.0
    for sc in TIMING["scenes"]:
        for seg in sc["segments"]:
            total += seg["seconds"]
            if "audio_seconds" in seg:
                check(seg["seconds"] >= seg["audio_seconds"] + 0.3,
                      f"{sc['key']}/{seg['id']}: slot {seg['seconds']}s >= audio {seg['audio_seconds']}s")
    check(240 <= total <= 420, f"planned length {int(total // 60)}:{total % 60:05.2f} is ~5 min (limit 7:00)")
    return total


def probe(path: Path):
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries",
         "stream=codec_type,width,height,r_frame_rate:format=duration", "-of", "json", str(path)],
        capture_output=True, text=True, check=True,
    ).stdout
    return json.loads(out)


def verify_video():
    print("Output Video")
    final = ROOT_DIR / "Gradient_Video.mp4"
    if not final.exists():
        print("  ----  Gradient_Video.mp4 not built yet")
        return
    info = probe(final)
    v = next(s for s in info["streams"] if s["codec_type"] == "video")
    has_a = any(s["codec_type"] == "audio" for s in info["streams"])
    dur = float(info["format"]["duration"])
    check((v["width"], v["height"]) == (1920, 1080), "Gradient_Video.mp4 is 1920x1080 (16:9)")
    check(v["r_frame_rate"] == "30/1", "Gradient_Video.mp4 is 30 fps")
    check(has_a, "Gradient_Video.mp4 has an audio stream")
    check(240 <= dur <= 420, f"Gradient_Video.mp4 duration {int(dur // 60)}:{dur % 60:05.2f} within 4:00-7:00")


def export_narration_script():
    lines = [
        "# Narration Script (Timestamped)",
        "",
        f"AI Voice: `{TIMING.get('voice', 'edge-tts')}` · Generated automatically from `_Code/timing.json`.",
        "",
    ]
    film = 0.0
    for n, sc in enumerate(TIMING["scenes"], 1):
        dur = sum(s["seconds"] for s in sc["segments"])
        lines += [
            f"## Scene {n}: {sc['title']} ({dur:.2f} s, starts at {int(film // 60)}:{film % 60:05.2f})",
            "",
            "| Scene Time | Film Time | Slot (s) | Audio (s) | Narration |",
            "|---|---|---|---|---|",
        ]
        t = 0.0
        for seg in sc["segments"]:
            ft = film + t
            aud = f"{seg['audio_seconds']:.2f}" if "audio_seconds" in seg else "-"
            lines.append(
                f"| {int(t // 60)}:{t % 60:05.2f} | {int(ft // 60)}:{ft % 60:05.2f} | {seg['seconds']:.2f} | {aud} | {seg['text']} |"
            )
            t += seg["seconds"]
        film += dur
        lines.append("")
    lines.append(f"**Total Film Length: {int(film // 60)}:{film % 60:05.2f}**")
    (ROOT_DIR / "docs" / "narration_script.md").write_text("\n".join(lines) + "\n")
    print("Exported docs/narration_script.md")


if __name__ == "__main__":
    verify_maths()
    verify_timing()
    verify_video()
    export_narration_script()
    print(f"\n{'ALL CHECKS PASSED' if not failures else f'{len(failures)} CHECK(S) FAILED'}")
    sys.exit(1 if failures else 0)
