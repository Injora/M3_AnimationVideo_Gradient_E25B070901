# The Gradient Vector: Why It Points in the Direction of Steepest Increase

**Linear Algebra and Calculus (M3) · Internal Assessment (Project Option 1: Animation Video)**

- **Student:** Injora (`E25B070901`)
- **Concept:** Gradient & Steepest Ascent (Multivariable Calculus)
- **Visual Style:** 3Blue1Brown (Manim Community v0.22.1, pure black canvas, color-coded LaTeX, 3D surfaces & 2D vector fields)
- **Narration:** AI neural voice-over (`edge-tts`: `en-US-AndrewMultilingualNeural`)
- **Format:** `1920×1080` (16:9), `30 fps`, MP4 (`Gradient_Video.mp4`), ~5 minutes

## Learning Objective

> *By the end of this video, the viewer will be able to understand what the gradient vector $\nabla f$ is, compute its components from partial derivatives, and explain geometrically via the directional derivative and dot product why it points in the direction of steepest increase and perpendicular to level curves.*

## Repository Deliverables

| Deliverable | Path | Description |
|---|---|---|
| **Final Video** | [`Gradient_Video.mp4`](Gradient_Video.mp4) | Rendered 1080p 30 fps MP4 with opening frame, AI voice narration, and closing credits |
| **Animation Code** | [`_Code/`](_Code/) | Complete Manim scenes, reusable visual components, math verifier, TTS & render pipeline |
| **Storyboard PDF** | [`Storyboard_Gradient.pdf`](Storyboard_Gradient.pdf) | 6-scene storyboard structure compiled from [`docs/storyboard.tex`](docs/storyboard.tex) |
| **Supporting Docs** | [`docs/`](docs/) | Derivations, timestamped narration script, viva Q&A prep, references & AI disclosure |

## Reproducing the Build

```bash
# 1. Generate AI voice tracks & sync _Code/timing.json
.venv/bin/python _Code/scripts/tts.py

# 2. Render all 6 Manim scenes at 1080p30
.venv/bin/python _Code/scripts/render.py --quality final

# 3. Mux silent scenes with normalized AI voice narration -> Gradient_Video.mp4
.venv/bin/python _Code/scripts/audio_sync.py

# 4. Validate exact mathematics, timing, and output MP4 specs
.venv/bin/python _Code/scripts/validate.py
```

## AI Tools Disclosure

- **Scripting, Animation Code & Documentation:** Antigravity (Google Gemini) was used to draft the 6-scene storyboard, Manim Python animation code, LaTeX documentation, and validation checks.
- **Voice-Over:** AI neural TTS via `edge-tts` (`en-US-AndrewMultilingualNeural`).
- **Mathematical Verification:** All worked calculations ($f(x,y) = x^2 + 2y^2$ at $(3,2)$, $\nabla f(3,2) = (6,8)$, $\|\nabla f\| = 10$, directional derivatives, and analytical terrain gradients) are verified independently in [`_Code/scripts/validate.py`](_Code/scripts/validate.py) and [`docs/mathematical_derivations.md`](docs/mathematical_derivations.md).
