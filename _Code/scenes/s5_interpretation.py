"""Scene 5: Interpretation — Contour orthogonality, gradient vector field, ascent/descent."""
import math
import numpy as np
from manim import (
    Arrow,
    ArrowVectorField,
    Create,
    DOWN,
    DashedLine,
    Dot,
    FadeIn,
    FadeOut,
    LEFT,
    Line,
    MathTex,
    ParametricFunction,
    RIGHT,
    RightAngle,
    Text,
    TracedPath,
    UP,
    VGroup,
    Write,
)

from components.visuals import make_3b1b_plane, make_card
from config import (
    BLUE_LIGHT,
    BLUE_SURFACE,
    GREEN_Y,
    INK,
    MUTED,
    ORANGE_DIR,
    RED_ALERT,
    SANS_FONT,
    TEAL_X,
    YELLOW_GRAD,
)
from utilities.base_scene import NarratedScene


class Scene5Interpretation(NarratedScene):
    KEY = "s5"

    def construct(self):
        # ------------------------------------------------------------------
        # Segment 1: Contour Orthogonality on x^2 + 2y^2 = c
        # ------------------------------------------------------------------
        with self.segment("contour_orthog") as dur:
            plane = make_3b1b_plane(
                x_range=(-5, 5, 1),
                y_range=(-3.5, 3.5, 1),
                x_length=7.8,
                y_length=5.6,
            ).to_edge(RIGHT, buff=0.4)

            levels = [5, 10, 17, 26, 36]
            ellipses = VGroup()
            for c in levels:
                a_c = math.sqrt(c)
                b_c = math.sqrt(c / 2)
                is_17 = c == 17
                el = ParametricFunction(
                    lambda t, a=a_c, b=b_c: plane.c2p(a * math.cos(t), b * math.sin(t)),
                    t_range=(0, 2 * math.pi, 0.04),
                    color=BLUE_LIGHT if is_17 else BLUE_SURFACE,
                    stroke_width=4.0 if is_17 else 2.0,
                    stroke_opacity=1.0 if is_17 else 0.65,
                )
                ellipses.add(el)

            p_coord = plane.c2p(3, 2)
            p_dot = Dot(p_coord, radius=0.085, color=YELLOW_GRAD)

            # Tangent line to ellipse x^2 + 2y^2 = 17 at (3, 2) has direction (4, -3)
            tan_dir = np.array([4.0, -3.0, 0.0]) / 5.0
            tan_line = Line(
                plane.c2p(3 - 1.5 * tan_dir[0], 2 - 1.5 * tan_dir[1]),
                plane.c2p(3 + 1.5 * tan_dir[0], 2 + 1.5 * tan_dir[1]),
                color=BLUE_LIGHT,
                stroke_width=3.5,
            )
            # Faint radial line from origin to show grad f is NOT radial!
            radial_line = DashedLine(plane.c2p(0, 0), p_coord, color=MUTED, stroke_width=2.0)

            grad_arrow = Arrow(
                p_coord,
                plane.c2p(3 + 0.25 * 6, 2 + 0.25 * 8),
                buff=0,
                color=YELLOW_GRAD,
                stroke_width=6.0,
                max_tip_length_to_length_ratio=0.16,
            )
            perp_sq = RightAngle(
                Line(p_coord, plane.c2p(3 + 0.6, 2 + 0.8)),
                Line(p_coord, plane.c2p(3 + 0.8, 2 - 0.6)),
                length=0.22,
                color=YELLOW_GRAD,
                stroke_width=2.6,
            )

            c_card = make_card(
                VGroup(
                    Text("Level curve through (3, 2):", font=SANS_FONT, font_size=20, color=MUTED),
                    MathTex(r"x^2 + 2y^2 = 17", color=BLUE_LIGHT, font_size=30),
                    MathTex(r"D_{\mathbf{u}_{\perp}} f = 0 \;\Rightarrow\; \nabla f \perp \text{contour}", color=YELLOW_GRAD, font_size=24),
                ).arrange(DOWN, aligned_edge=LEFT, buff=0.14),
                buff=0.22,
                border_color=BLUE_SURFACE,
            ).to_corner(UP + LEFT, buff=0.4)

            self.play(Create(plane, run_time=1.0), Create(ellipses, run_time=2.2), FadeIn(c_card, run_time=1.0))
            self.play(FadeIn(p_dot), Create(radial_line), Create(tan_line), Create(grad_arrow), Create(perp_sq), run_time=1.8)
            self.hold()

        # ------------------------------------------------------------------
        # Segment 2: Full Gradient Vector Field grad f(x, y) = (2x, 4y)
        # ------------------------------------------------------------------
        with self.segment("vector_field") as dur:
            # Map screen point p -> plane coords -> grad(x,y) -> screen vector
            x_scale = plane.x_axis.get_unit_size()
            y_scale = plane.y_axis.get_unit_size()
            origin_px = plane.c2p(0, 0)

            def screen_grad(pt):
                dx = (pt[0] - origin_px[0]) / x_scale
                dy = (pt[1] - origin_px[1]) / y_scale
                gx = 2 * dx
                gy = 4 * dy
                return np.array([gx * x_scale * 0.08, gy * y_scale * 0.08, 0.0])

            field = ArrowVectorField(
                screen_grad,
                x_range=[plane.get_left()[0] + 0.4, plane.get_right()[0] - 0.4, 0.65],
                y_range=[plane.get_bottom()[1] + 0.4, plane.get_top()[1] - 0.4, 0.65],
                colors=[BLUE_SURFACE, TEAL_X, YELLOW_GRAD, ORANGE_DIR],
                length_func=lambda norm: 0.48 * np.tanh(norm * 0.9),
            ).set_opacity(0.82)

            vf_card = make_card(
                VGroup(
                    MathTex(r"\nabla f(x, y) = \begin{bmatrix} 2x \\ 4y \end{bmatrix}", color=YELLOW_GRAD, font_size=28),
                    Text("• Cuts every contour at 90°\n• Longer where contours pack tight", font=SANS_FONT, font_size=19, color=INK, line_spacing=1.25),
                ).arrange(DOWN, aligned_edge=LEFT, buff=0.14),
                buff=0.2,
                border_color=TEAL_X,
            ).next_to(c_card, DOWN, aligned_edge=LEFT, buff=0.25)

            self.play(FadeOut(radial_line), FadeIn(field, run_time=2.2), FadeIn(vf_card, run_time=1.0))
            self.hold()

        # ------------------------------------------------------------------
        # Segment 3: Linear Approximation & Ascent / Descent Trails
        # ------------------------------------------------------------------
        with self.segment("ascent_descent") as dur:
            lin_card = make_card(
                VGroup(
                    Text("Linear estimate (Δs = 0.1):", font=SANS_FONT, font_size=19, color=MUTED),
                    MathTex(r"\Delta f \approx \|\nabla f\|\,\Delta s = 10(0.1) = 1.0", color=GREEN_Y, font_size=24),
                    MathTex(r"17 \to 18.0164 \approx 18", color=INK, font_size=24),
                ).arrange(DOWN, aligned_edge=LEFT, buff=0.12),
                buff=0.2,
                border_color=GREEN_Y,
            ).next_to(vf_card, DOWN, aligned_edge=LEFT, buff=0.25)

            # Ascent particle starting at (2.1, 1.3) following +grad f
            # Descent particle starting at (-3.6, -2.1) following -grad f toward (0,0)
            asc_pt = Dot(plane.c2p(2.1, 1.3), radius=0.075, color=YELLOW_GRAD)
            dsc_pt = Dot(plane.c2p(-3.6, -2.1), radius=0.075, color=RED_ALERT)
            asc_trail = TracedPath(asc_pt.get_center, stroke_color=YELLOW_GRAD, stroke_width=4.0)
            dsc_trail = TracedPath(dsc_pt.get_center, stroke_color=RED_ALERT, stroke_width=4.0)

            # Analytic integral curve of dx/dt = 2x, dy/dt = 4y -> x(t)=x0 e^{2t}, y(t)=y0 e^{4t}
            asc_curve = ParametricFunction(
                lambda t: plane.c2p(2.1 * math.exp(2 * t), 1.3 * math.exp(4 * t)),
                t_range=(0, 0.23, 0.01),
            )
            dsc_curve = ParametricFunction(
                lambda t: plane.c2p(-3.6 * math.exp(-2 * t), -2.1 * math.exp(-4 * t)),
                t_range=(0, 0.85, 0.02),
            )

            self.add(asc_trail, dsc_trail)
            self.play(FadeIn(lin_card, run_time=0.9), FadeIn(asc_pt), FadeIn(dsc_pt))
            from manim import MoveAlongPath
            self.play(
                MoveAlongPath(asc_pt, asc_curve, run_time=2.6),
                MoveAlongPath(dsc_pt, dsc_curve, run_time=2.6),
            )
            self.hold(leave=0.9)
            self.play(
                FadeOut(plane),
                FadeOut(ellipses),
                FadeOut(p_dot),
                FadeOut(tan_line),
                FadeOut(grad_arrow),
                FadeOut(perp_sq),
                FadeOut(field),
                FadeOut(asc_pt),
                FadeOut(dsc_pt),
                FadeOut(asc_trail),
                FadeOut(dsc_trail),
                FadeOut(c_card),
                FadeOut(vf_card),
                FadeOut(lin_card),
                run_time=0.8,
            )
