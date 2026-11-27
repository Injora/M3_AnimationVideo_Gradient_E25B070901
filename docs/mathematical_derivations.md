# Mathematical Derivations & Verification

All calculations shown in the film are derived below and cross-checked with exact rational arithmetic in `_Code/scripts/validate.py`.

---

## 1. Definition of the Gradient Vector

For a differentiable scalar function $f : \mathbb{R}^2 \to \mathbb{R}$, $(x, y) \mapsto z = f(x, y)$, the **gradient** at $(x, y)$ is the vector of first-order partial derivatives:
$$\nabla f(x, y) = \begin{bmatrix} \dfrac{\partial f}{\partial x}(x, y) \\[8pt] \dfrac{\partial f}{\partial y}(x, y) \end{bmatrix} = \frac{\partial f}{\partial x}\,\hat{\mathbf{i}} + \frac{\partial f}{\partial y}\,\hat{\mathbf{j}}.$$

- $\frac{\partial f}{\partial x}(x_0, y_0)$ holds $y = y_0$ constant and measures the rate of change in the $+x$ (East) direction.
- $\frac{\partial f}{\partial y}(x_0, y_0)$ holds $x = x_0$ constant and measures the rate of change in the $+y$ (North) direction.

---

## 2. Why $\nabla f$ Points in the Direction of Steepest Increase

Let $\mathbf{u} = (u_x, u_y)$ be any **unit direction vector**, so $\|\mathbf{u}\| = \sqrt{u_x^2 + u_y^2} = 1$.

Because $f$ is differentiable at $\mathbf{x}_0 = (x_0, y_0)$, zooming in reveals its linear tangent plane approximation for small steps $h\mathbf{u} = (h u_x, h u_y)$:
$$f(x_0 + h u_x, y_0 + h u_y) - f(x_0, y_0) = \frac{\partial f}{\partial x}(x_0, y_0)\,(h u_x) + \frac{\partial f}{\partial y}(x_0, y_0)\,(h u_y) + o(h).$$

Dividing by $h$ and taking $h \to 0$ gives the **directional derivative**:
$$D_{\mathbf{u}} f(x_0, y_0) = \lim_{h \to 0} \frac{f(\mathbf{x}_0 + h\mathbf{u}) - f(\mathbf{x}_0)}{h} = \frac{\partial f}{\partial x} u_x + \frac{\partial f}{\partial y} u_y = \nabla f(x_0, y_0) \cdot \mathbf{u}.$$

Using the geometric dot-product identity (where $\theta$ is the angle between $\nabla f$ and $\mathbf{u}$, assuming $\nabla f \neq \mathbf{0}$):
$$D_{\mathbf{u}} f(x_0, y_0) = \|\nabla f(x_0, y_0)\|\,\underbrace{\|\mathbf{u}\|}_{=\,1}\,\cos\theta = \|\nabla f(x_0, y_0)\|\cos\theta.$$

Since $-1 \le \cos\theta \le 1$:
1. **Steepest increase ($\theta = 0$):** $\cos 0 = +1$, achieved uniquely when $\mathbf{u}^* = \dfrac{\nabla f}{\|\nabla f\|}$, giving maximum rate $+\|\nabla f\|$.
2. **Zero change ($\theta = 90^\circ$):** $\cos 90^\circ = 0$, achieved when $\mathbf{u} \perp \nabla f$, tangent to the level curve $f(x, y) = c$.
3. **Steepest decrease ($\theta = 180^\circ$):** $\cos 180^\circ = -1$, achieved when $\mathbf{u} = -\dfrac{\nabla f}{\|\nabla f\|}$, giving minimum rate $-\|\nabla f\|$.

---

## 3. Worked Example: $f(x, y) = x^2 + 2y^2$ at $P = (3, 2)$

1. **Function value at $P(3, 2)$:**
   $$f(3, 2) = 3^2 + 2(2^2) = 9 + 8 = 17.$$
   So $P$ lies on the elliptical level curve $x^2 + 2y^2 = 17$.

2. **Partial derivatives:**
   $$\frac{\partial f}{\partial x} = 2x \implies \frac{\partial f}{\partial x}(3, 2) = 2(3) = 6,$$
   $$\frac{\partial f}{\partial y} = 4y \implies \frac{\partial f}{\partial y}(3, 2) = 4(2) = 8.$$

3. **Gradient vector, magnitude, and steepest unit direction:**
   $$\nabla f(3, 2) = \begin{bmatrix} 6 \\ 8 \end{bmatrix}, \qquad \|\nabla f(3, 2)\| = \sqrt{6^2 + 8^2} = \sqrt{36 + 64} = \sqrt{100} = 10,$$
   $$\mathbf{u}^* = \frac{\nabla f(3, 2)}{\|\nabla f(3, 2)\|} = \frac{1}{10}\begin{bmatrix} 6 \\ 8 \end{bmatrix} = \begin{bmatrix} 0.6 \\ 0.8 \end{bmatrix}.$$

4. **Directional derivative comparisons:**
   - Due East $\mathbf{u}_1 = (1, 0)$: $D_{\mathbf{u}_1} f = 6(1) + 8(0) = 6.0$.
   - Tilted $\mathbf{u}_2 = (0.8, 0.6)$: $D_{\mathbf{u}_2} f = 6(0.8) + 8(0.6) = 4.8 + 4.8 = 9.6$.
   - Gradient direction $\mathbf{u}^* = (0.6, 0.8)$: $D_{\mathbf{u}^*} f = 6(0.6) + 8(0.8) = 3.6 + 6.4 = 10.0$ (maximum).
   - Orthogonal direction $\mathbf{u}_\perp = (0.8, -0.6)$: $D_{\mathbf{u}_\perp} f = 6(0.8) + 8(-0.6) = 4.8 - 4.8 = 0$.

5. **Linear approximation check ($\Delta s = 0.1$ along $\mathbf{u}^*$):**
   - New point: $(3, 2) + 0.1(0.6, 0.8) = (3.06, 2.08)$.
   - Linear prediction: $17 + 10(0.1) = 18.0$.
   - Exact value: $3.06^2 + 2(2.08)^2 = 9.3636 + 8.6528 = 18.0164 \approx 18$.

---

## 4. Mountain Terrain Used in Scenes 1–3

For geometric intuition in Scenes 1–3, we use the smooth two-peak function:
$$h(x, y) = 2.5\,e^{-0.26(x^2 + 1.35y^2)} + 0.95\,e^{-0.48\left((x - 1.35)^2 + (y - 0.85)^2\right)},$$
whose analytical gradient is verified against central finite differences to $<10^{-6}$ in `_Code/scripts/validate.py`.
