"""Scene 4: Worked Example — Step-by-step calculation for f(x, y) = x^2 + 2y^2 at (3, 2)."""
import math
import numpy as np
from manim import (
    Arrow,
    Circle,
    Create,
    DOWN,
    DashedVMobject,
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


class Scene4WorkedExample(NarratedScene):
    KEY = "s4"

    def construct(self):
        # ------------------------------------------------------------------
        # Segment 1: Function and Point Setup
        # ------------------------------------------------------------------
        with self.segment("example_setup") as dur:
            plane = make_3b1b_plane(
                x_range=(-1, 7, 1),
                y_range=(-1, 6, 1),
                x_length=6.4,
                y_length=5.6,
            ).to_edge(RIGHT, buff=0.45)

            x_lbl = MathTex("x", color=MUTED, font_size=26).next_to(plane.x_axis.get_end(), DOWN + LEFT, buff=0.15)
            y_lbl = MathTex("y", color=MUTED, font_size=26).next_to(plane.y_axis.get_end(), LEFT + DOWN, buff=0.15)

            # Ellipse x^2 + 2y^2 = 17 in first-quadrant neighborhood (parametric)
            a_el = math.sqrt(17)
            b_el = math.sqrt(17 / 2)
            ellipse_17 = ParametricFunction(
                lambda t: plane.c2p(a_el * math.cos(t), b_el * math.sin(t)),
                t_range=(-0.22, math.pi / 2 + 0.15, 0.03),
                color=BLUE_SURFACE,
                stroke_width=3.2,
            )

            p_coord = plane.c2p(3, 2)
            p_dot = Dot(p_coord, radius=0.09, color=YELLOW_GRAD)
            p_lbl = MathTex("P(3, 2)", color=YELLOW_GRAD, font_size=26).next_to(p_dot, DOWN + LEFT, buff=0.14)

            header_card = make_card(
                VGroup(
                    MathTex(r"f(x, y) = x^2 + 2y^2", color=BLUE_LIGHT, font_size=34),
                    MathTex(r"f(3, 2) = 3^2 + 2(2^2) = 9 + 8 = 17", color=INK, font_size=28),
                ).arrange(DOWN, aligned_edge=LEFT, buff=0.16),
                buff=0.22,
                border_color=BLUE_SURFACE,
            ).to_corner(UP + LEFT, buff=0.45)

            self.play(
                Create(plane, run_time=1.0),
                FadeIn(x_lbl),
                FadeIn(y_lbl),
                FadeIn(header_card, run_time=1.0),
            )
            self.play(Create(ellipse_17, run_time=1.2), FadeIn(p_dot, scale=1.3), Write(p_lbl))
            self.hold()

        # ------------------------------------------------------------------
        # Segment 2: Partial Derivatives at (3, 2)
        # ------------------------------------------------------------------
        with self.segment("compute_partials") as dur:
            partials_card = make_card(
                VGroup(
                    MathTex(
                        r"\frac{\partial f}{\partial x} = 2x \;\Rightarrow\; \frac{\partial f}{\partial x}(3, 2) = 6",
                        color=TEAL_X,
                        font_size=28,
                    ),
                    MathTex(
                        r"\frac{\partial f}{\partial y} = 4y \;\Rightarrow\; \frac{\partial f}{\partial y}(3, 2) = 8",
                        color=GREEN_Y,
                        font_size=28,
                    ),
                ).arrange(DOWN, aligned_edge=LEFT, buff=0.2),
                buff=0.22,
                border_color=TEAL_X,
            ).next_to(header_card, DOWN, aligned_edge=LEFT, buff=0.25)

            # Scaled display vectors (scale 0.28 in data coords so (6,8)->(1.68, 2.24) fits neatly!)
            sc = 0.28
            vec_fx = Arrow(
                p_coord,
                plane.c2p(3 + sc * 6, 2),
                buff=0,
                color=TEAL_X,
                stroke_width=4.5,
                max_tip_length_to_length_ratio=0.16,
            )
            vec_fy = Arrow(
                plane.c2p(3 + sc * 6, 2),
                plane.c2p(3 + sc * 6, 2 + sc * 8),
                buff=0,
                color=GREEN_Y,
                stroke_width=4.5,
                max_tip_length_to_length_ratio=0.14,
            )
            fx_tag = MathTex("6", color=TEAL_X, font_size=24).next_to(vec_fx, DOWN, buff=0.1)
            fy_tag = MathTex("8", color=GREEN_Y, font_size=24).next_to(vec_fy, RIGHT, buff=0.1)

            self.play(FadeIn(partials_card, run_time=1.2))
            self.play(Create(vec_fx, run_time=1.0), Write(fx_tag))
            self.play(Create(vec_fy, run_time=1.0), Write(fy_tag))
            self.hold()

        # ------------------------------------------------------------------
        # Segment 3: Assemble Gradient, Norm = 10, Unit Vector u*
        # ------------------------------------------------------------------
        with self.segment("assemble_norm") as dur:
            grad_vec = Arrow(
                p_coord,
                plane.c2p(3 + sc * 6, 2 + sc * 8),
                buff=0,
                color=YELLOW_GRAD,
                stroke_width=6.0,
                max_tip_length_to_length_ratio=0.13,
            )
            grad_tag = MathTex(r"\nabla f(3,2)=\begin{bmatrix}6\\8\end{bmatrix}", color=YELLOW_GRAD, font_size=24).next_to(
                grad_vec.get_end(), UP + LEFT, buff=0.08
            )

            # Unit circle around P (radius 1 in plane coordinates)
            unit_r_px = plane.c2p(4, 2)[0] - plane.c2p(3, 2)[0]
            u_circle = DashedVMobject(
                Circle(radius=unit_r_px, color=MUTED, stroke_width=1.4).move_to(p_coord),
                num_dashes=28,
            )
            u_star_vec = Arrow(
                p_coord,
                plane.c2p(3 + 0.6, 2 + 0.8),
                buff=0,
                color=ORANGE_DIR,
                stroke_width=5.5,
                max_tip_length_to_length_ratio=0.22,
            )

            norm_card = make_card(
                VGroup(
                    MathTex(
                        r"\nabla f(3,2) = \begin{bmatrix} 6 \\ 8 \end{bmatrix},\quad"
                        r"\|\nabla f\| = \sqrt{6^2 + 8^2} = 10",
                        color=YELLOW_GRAD,
                        font_size=26,
                    ),
                    MathTex(
                        r"\mathbf{u}^* = \frac{1}{10}\begin{bmatrix} 6 \\ 8 \end{bmatrix} = \begin{bmatrix} 0.6 \\ 0.8 \end{bmatrix}",
                        color=ORANGE_DIR,
                        font_size=26,
                    ),
                ).arrange(DOWN, aligned_edge=LEFT, buff=0.16),
                buff=0.22,
                border_color=YELLOW_GRAD,
            ).next_to(partials_card, DOWN, aligned_edge=LEFT, buff=0.25)

            self.play(Create(grad_vec, run_time=1.1), Write(grad_tag), FadeIn(norm_card, run_time=1.2))
            self.play(Create(u_circle, run_time=0.8), Create(u_star_vec, run_time=0.9))
            self.hold()

        # ------------------------------------------------------------------
        # Segment 4: Compare Unit Directions (6.0 vs 9.6 vs 10.0)
        # ------------------------------------------------------------------
        with self.segment("compare_dirs") as dur:
            # Fade partials card & move norm_card up slightly? Or replace left stack cleanly!
            self.play(FadeOut(partials_card), norm_card.animate.next_to(header_card, DOWN, aligned_edge=LEFT, buff=0.22), run_time=0.8)

            row1 = MathTex(r"\mathbf{u}_1 = (1, 0): \quad D_{\mathbf{u}_1} f = 6(1) + 8(0) = 6.0", color=INK, font_size=24)
            row2 = MathTex(r"\mathbf{u}_2 = (0.8, 0.6): \quad D_{\mathbf{u}_2} f = 4.8 + 4.8 = 9.6", color=INK, font_size=24)
            row3 = MathTex(r"\mathbf{u}^* = (0.6, 0.8): \quad D_{\mathbf{u}^*} f = 3.6 + 6.4 = 10.0 \;\text{(Max)}", color=YELLOW_GRAD, font_size=24)

            comp_card = make_card(
                VGroup(row1, row2, row3).arrange(DOWN, aligned_edge=LEFT, buff=0.16),
                buff=0.2,
                border_color=ORANGE_DIR,
            ).next_to(norm_card, DOWN, aligned_edge=LEFT, buff=0.22)

            test_u1 = Arrow(p_coord, plane.c2p(3 + 1.0, 2), buff=0, color=RED_ALERT, stroke_width=4.0, max_tip_length_to_length_ratio=0.22)
            test_u2 = Arrow(p_coord, plane.c2p(3 + 0.8, 2 + 0.6), buff=0, color=TEAL_X, stroke_width=4.0, max_tip_length_to_length_ratio=0.22)

            self.play(FadeIn(comp_card[0], run_time=0.5), Write(row1, run_time=0.9), Create(test_u1, run_time=0.8))
            self.play(Write(row2, run_time=0.9), Create(test_u2, run_time=0.8))
            self.play(Write(row3, run_time=1.0), u_star_vec.animate.set_stroke(width=7.5))
            self.hold()

        # ------------------------------------------------------------------
        # Segment 5: Orthogonal Direction u_perp = (0.8, -0.6) -> 0
        # ------------------------------------------------------------------
        with self.segment("perp_zero") as dur:
            row4 = MathTex(
                r"\mathbf{u}_{\perp} = (0.8, -0.6): \quad D_{\mathbf{u}_{\perp}} f = 4.8 - 4.8 = 0",
                color=BLUE_LIGHT,
                font_size=24,
            )
            perp_card = make_card(row4, buff=0.18, border_color=BLUE_LIGHT).next_to(comp_card, DOWN, aligned_edge=LEFT, buff=0.2)

            u_perp_vec = Arrow(
                p_coord,
                plane.c2p(3 + 0.8, 2 - 0.6),
                buff=0,
                color=BLUE_LIGHT,
                stroke_width=5.0,
                max_tip_length_to_length_ratio=0.22,
            )
            right_angle = RightAngle(
                Line(p_coord, plane.c2p(3 + 0.6, 2 + 0.8)),
                Line(p_coord, plane.c2p(3 + 0.8, 2 - 0.6)),
                length=0.24,
                color=BLUE_LIGHT,
                stroke_width=2.5,
            )

            self.play(
                FadeOut(test_u1),
                FadeOut(test_u2),
                FadeIn(perp_card, run_time=0.9),
                Create(u_perp_vec, run_time=1.0),
                Create(right_angle, run_time=0.8),
            )
            self.hold(leave=0.9)
            self.play(
                FadeOut(plane),
                FadeOut(x_lbl),
                FadeOut(y_lbl),
                FadeOut(ellipse_17),
                FadeOut(p_dot),
                FadeOut(p_lbl),
                FadeOut(vec_fx),
                FadeOut(vec_fy),
                FadeOut(fx_tag),
                FadeOut(fy_tag),
                FadeOut(grad_vec),
                FadeOut(grad_tag),
                FadeOut(u_circle),
                FadeOut(u_star_vec),
                FadeOut(u_perp_vec),
                FadeOut(right_angle),
                FadeOut(header_card),
                FadeOut(norm_card),
                FadeOut(comp_card),
                FadeOut(perp_card),
                run_time=0.8,
            )
