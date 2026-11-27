#!/usr/bin/env python3
"""Generate AI neural voice-over audio per segment and per scene, and sync timing.json.

Uses edge-tts (Microsoft Neural AI TTS) with fallback check, measures exact
durations via ffprobe, pads each segment with a natural breathing pause, and
builds per-scene audio tracks (audio/scene1.wav ... audio/scene6.wav) whose
segment start offsets match timing.json to the millisecond.
"""
import argparse
import asyncio
import json
import math
import subprocess
import sys
from pathlib import Path

CODE_DIR = Path(__file__).resolve().parent.parent
ROOT_DIR = CODE_DIR.parent
TIMING_PATH = CODE_DIR / "timing.json"
AUDIO_DIR = ROOT_DIR / "audio"


def probe_duration(path: Path) -> float:
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "csv=p=0", str(path)],
        capture_output=True, text=True, check=True,
    ).stdout.strip()
    return float(out)


async def synth_edge_tts(text: str, out_mp3: Path, voice: str, rate: str):
    import edge_tts
    communicate = edge_tts.Communicate(text, voice, rate=rate)
    await communicate.save(str(out_mp3))


def trim_silence_and_to_wav(src: Path, dst_wav: Path):
    """Trim trailing/leading digital silence cleanly and convert to 48 kHz stereo WAV."""
    subprocess.run(
        [
            "ffmpeg", "-y", "-v", "error", "-i", str(src),
            "-af", "silenceremove=start_periods=1:start_threshold=-50dB:start_silence=0.05,"
                   "areverse,silenceremove=start_periods=1:start_threshold=-50dB:start_silence=0.08,areverse",
            "-ar", "48000", "-ac", "2", "-c:a", "pcm_s16le", str(dst_wav),
        ],
        check=True,
    )


def build_scene_wav(seg_wavs_and_slots, out_wav: Path, lead: float = 0.0):
    """Place each segment WAV at the exact cumulative start offset of its slot."""
    inputs = []
    filters = []
    offset_ms = int(round(lead * 1000))
    total_s = sum(s for _, s in seg_wavs_and_slots)
    labels = []
    for i, (wav, slot_s) in enumerate(seg_wavs_and_slots):
        inputs += ["-i", str(wav)]
        filters.append(
            f"[{i}:a]adelay={offset_ms}:all=1,apad,atrim=0:{total_s:.3f}[s{i}]"
        )
        labels.append(f"[s{i}]")
        seg_start = offset_ms - (int(round(lead * 1000)) if i == 0 else 0)
        offset_ms = seg_start + int(round(slot_s * 1000))

    filters.append(
        f"{''.join(labels)}amix=inputs={len(seg_wavs_and_slots)}:duration=first:normalize=0,"
        f"atrim=0:{total_s:.3f}[out]"
    )
    subprocess.run(
        ["ffmpeg", "-y", "-v", "error", *inputs, "-filter_complex", ";".join(filters),
         "-map", "[out]", "-ar", "48000", "-ac", "2", "-c:a", "pcm_s16le", str(out_wav)],
        check=True,
    )


async def main_async(voice: str, rate: str, pause: float, lead: float):
    data = json.loads(TIMING_PATH.read_text())
    seg_dir = AUDIO_DIR / "segments"
    seg_dir.mkdir(parents=True, exist_ok=True)

    total_video = 0.0
    for sc in data["scenes"]:
        key = sc["key"]
        seg_wavs_and_slots = []
        for idx, seg in enumerate(sc["segments"]):
            sid = seg["id"]
            mp3_path = seg_dir / f"{key}_{sid}.mp3"
            wav_path = seg_dir / f"{key}_{sid}.wav"
            await synth_edge_tts(seg["text"], mp3_path, voice, rate)
            trim_silence_and_to_wav(mp3_path, wav_path)
            dur = probe_duration(wav_path)
            # Round slot to neat 0.25s boundary with breathing room
            extra = lead if idx == 0 else 0.0
            slot = math.ceil((dur + pause + extra) * 4) / 4.0
            # Give closing credits extra hold if last segment
            if key == "s6" and sid == "closing":
                slot = max(slot, dur + 5.0)
            seg["audio_seconds"] = round(dur, 3)
            seg["seconds"] = round(slot, 2)
            seg_wavs_and_slots.append((wav_path, seg["seconds"]))
            print(f"  {key}/{sid:18s} audio={dur:5.2f}s -> slot={seg['seconds']:5.2f}s")

        scene_num = key[1:]
        scene_wav = AUDIO_DIR / f"scene{scene_num}.wav"
        build_scene_wav(seg_wavs_and_slots, scene_wav, lead=lead)
        sc_dur = sum(s["seconds"] for s in sc["segments"])
        total_video += sc_dur
        print(f"Scene {scene_num} ({sc['title']}): {sc_dur:.2f}s -> {scene_wav.name}\n")

    data["voice"] = voice
    TIMING_PATH.write_text(json.dumps(data, indent=2) + "\n")
    print(f"Updated timing.json! Total film duration: {int(total_video // 60)}:{total_video % 60:05.2f} ({total_video:.2f}s)")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--voice", default="en-US-AndrewMultilingualNeural")
    ap.add_argument("--rate", default="-4%", help="Slightly deliberate documentary pace")
    ap.add_argument("--pause", type=float, default=1.05, help="Breathing pause after each segment (s)")
    ap.add_argument("--lead", type=float, default=0.35, help="Initial lead-in before first segment of scene")
    args = ap.parse_args()
    asyncio.run(main_async(args.voice, args.rate, args.pause, args.lead))


if __name__ == "__main__":
    main()
