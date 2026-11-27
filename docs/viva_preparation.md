# Individual Viva / Q&A Preparation

Key questions and concise, rigorous answers to explain the mathematics, visual choices, and code independently during Q&A.

---

## Part A: Mathematical Concepts

### 1. What is the gradient of a function $f(x, y)$?
**One-liner:** It is the vector whose components are the partial derivatives of $f$: $\nabla f(x, y) = \langle f_x, f_y \rangle$.
**Detail:** At any point $(x_0, y_0)$, $\frac{\partial f}{\partial x}$ gives the slope in the $+x$ direction (holding $y$ fixed) and $\frac{\partial f}{\partial y}$ gives the slope in the $+y$ direction (holding $x$ fixed). Notice that $f$ maps $\mathbb{R}^2 \to \mathbb{R}$ (scalar output), while $\nabla f$ maps $\mathbb{R}^2 \to \mathbb{R}^2$ (a vector living in the input domain).

### 2. Why does the gradient point in the direction of steepest increase?
**One-liner:** Because the directional derivative in any unit direction $\mathbf{u}$ is $D_{\mathbf{u}} f = \nabla f \cdot \mathbf{u} = \|\nabla f\|\cos\theta$, which is maximized when $\cos\theta = 1$ ($\theta = 0$).
**Detail:** When a differentiable surface is zoomed in near $(x_0, y_0)$, it behaves like its flat tangent plane. A small step $h\mathbf{u}$ produces height change $\Delta z \approx f_x (h u_x) + f_y (h u_y)$. Dividing by $h$ gives $\nabla f \cdot \mathbf{u}$. Since $\|\mathbf{u}\| = 1$, $\nabla f \cdot \mathbf{u} = \|\nabla f\|\cos\theta$, which achieves its global maximum $+\|\nabla f\|$ exclusively when $\theta = 0$ (i.e., $\mathbf{u} = \nabla f / \|\nabla f\|$).

### 3. Why must $\mathbf{u}$ be a unit vector in $D_{\mathbf{u}} f = \nabla f \cdot \mathbf{u}$?
If $\|\mathbf{u}\| \neq 1$, scaling $\mathbf{u}$ by 2 would double $\nabla f \cdot \mathbf{u}$, which measures change *per parameter step* rather than *per unit distance* in the $xy$-plane. Normalizing to $\|\mathbf{u}\| = 1$ ensures a fair comparison of slopes across all compass directions.

### 4. What does $\|\nabla f(x_0, y_0)\|$ represent?
It is the **maximum directional derivative** — the steepest upward slope at $(x_0, y_0)$. In our example $f(x, y) = x^2 + 2y^2$ at $(3, 2)$, $\nabla f(3, 2) = (6, 8)$ and $\|\nabla f(3, 2)\| = 10$, meaning height increases at a rate of 10 units per unit horizontal step along $\mathbf{u}^* = (0.6, 0.8)$.

### 5. Why is the gradient always perpendicular to level curves (contours)?
Along a level curve $f(x, y) = c$, the height is constant, so a unit tangent vector $\mathbf{u}_\perp$ has directional derivative $D_{\mathbf{u}_\perp} f = 0$. Since $D_{\mathbf{u}_\perp} f = \nabla f \cdot \mathbf{u}_\perp = 0$ (and $\nabla f \neq \mathbf{0}$), $\nabla f$ is orthogonal to $\mathbf{u}_\perp$ and therefore perpendicular to the contour.

### 6. Why did we choose $f(x, y) = x^2 + 2y^2$ at $(3, 2)$ instead of $x^2 + y^2$?
For $x^2 + y^2$, contours are circles, so $\nabla f = (2x, 2y)$ happens to align with the radial position vector $(x, y)$, which can mislead students into thinking gradients always point radially from the origin. Using the elliptical paraboloid $x^2 + 2y^2$ at $(3, 2)$ separates the position vector $(3, 2)$ from $\nabla f(3, 2) = (6, 8)$, visually proving that $\nabla f$ is perpendicular to the **ellipse** $x^2 + 2y^2 = 17$, not parallel to $(3, 2)$ — while still giving the clean Pythagorean triple $(6, 8, 10)$.

### 7. What happens if $\nabla f(x_0, y_0) = \mathbf{0}$?
Then $D_{\mathbf{u}} f = 0$ in every direction: $(x_0, y_0)$ is a **critical (stationary) point** — a local minimum (like $(0, 0)$ for $x^2 + 2y^2$), local maximum, or saddle point.

---

## Part B: Visual & Code Walkthrough

### 8. How does the Manim code synchronize animations with AI narration?
`_Code/scripts/tts.py` synthesizes each segment with `edge-tts`, measures exact audio duration via `ffprobe`, writes rounded slot durations back into `_Code/timing.json`, and builds `audio/scene1.wav` ... `audio/scene6.wav` with segment offsets matching cumulative slot boundaries. Every scene inherits from `NarratedScene` or `NarratedThreeDScene` (`_Code/utilities/base_scene.py`), wrapping beats in `with self.segment(id):`, which asserts zero overrun and pads any spare time cleanly to the exact end of the slot.

### 9. How are 3D surfaces and 2D HUD equations combined without distorting text?
In `ThreeDScene` (`s1_hook.py`, `s2_concept.py`, `s3_intuition.py`), 3D surfaces and `Arrow3D` objects live in 3D world space while equations and cards are registered via `self.add_fixed_in_frame_mobjects(...)` so they stay crisp and legible in screen coordinates regardless of camera orbit or zoom.

### 10. How is mathematical correctness guaranteed?
`_Code/utilities/maths.py` encodes the worked example using Python's exact `fractions.Fraction` type (so `D_u2 f = 48/5 = 9.6` and `D_u* f = 10` are verified algebraically, not approximately), and verifies the analytical gradient of the Scenes 1–3 terrain surface against central finite differences.
