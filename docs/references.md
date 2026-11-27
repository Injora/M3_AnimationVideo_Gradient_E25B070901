# References, Credits & AI Disclosure

## Mathematical References
1. Herman, E., & Strang, G. (2016). *Calculus Volume 3*. OpenStax, Rice University.
   https://openstax.org/details/books/calculus-volume-3
   - §4.3 *Partial Derivatives*: geometric slices and partial slopes.
   - §4.6 *Directional Derivatives and the Gradient*: $D_{\mathbf{u}} f = \nabla f \cdot \mathbf{u}$, steepest ascent, and orthogonality to level curves.
2. Stewart, J. *Calculus: Early Transcendentals* (Multivariable Calculus — Directional Derivatives and the Gradient Vector).

## Visual & Pedagogical Inspiration
3. Sanderson, G. (*3Blue1Brown*). Visual storytelling style (pure black canvas, color-coded mathematical symbols, local linearity, vector fields).
   https://www.3blue1brown.com/
   All scenes, animations, code, and narration scripts were authored specifically for this project.

## Software & Tools
4. **Manim Community Edition v0.22.1** — https://www.manim.community/
5. **Python 3.13** — https://www.python.org/
6. **TeX Live 2026 (`pdflatex` / `latex` / `dvisvgm`)** — https://tug.org/texlive/
7. **FFmpeg** — https://ffmpeg.org/
8. **edge-tts** (Microsoft Neural Text-to-Speech) — AI voice-over generation.

## Music Credit
- None (`No background music`). Narration audio is normalized to -16 LUFS for clarity.

## AI Tools Disclosure
In accordance with the M3 Internal Assessment originality policy, AI tools were used as follows:
- **Scripting, Animation Code & Documentation:** Antigravity (Google Gemini) assisted in designing the 6-scene storyboard, writing Manim Python scripts, LaTeX documentation, and validation tests.
- **Voice-Over Narration:** AI neural speech synthesis via `edge-tts` (`en-US-AndrewMultilingualNeural`).
- **Verification:** All mathematical equations, derivations, and numerical results were independently verified using exact rational arithmetic (`fractions.Fraction`) in `_Code/scripts/validate.py` and documented in `docs/mathematical_derivations.md`.
