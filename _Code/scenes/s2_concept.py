"""Scene 2: Concept Introduction — Partial derivatives and the gradient vector."""
import math
import numpy as np
from manim import (
    Arrow3D,
    Create,
    DEGREES,
    DOWN,
    DashedVMobject,
    Dot3D,
    FadeIn,
    FadeOut,
    LEFT,
    Line,
    MathTex,
    ParametricFunction,
    Polygon,
    RIGHT,
    Text,
    UP,
    VGroup,
    Write,
)

from components.visuals import make_3d_axes, make_card, make_surface
from config import (
    BLUE_LIGHT,
    BLUE_SURFACE,
    GREEN_Y,
    INK,
    MUTED,
    SANS_FONT,
    TEAL_X,
    YELLOW_GRAD,
)
from utilities.base_scene import NarratedThreeDScene
from utilities.maths import terrain, terrain_grad


class Scene2Concept(NarratedThreeDScene):
    KEY = "s2"

    def construct(self):
        x0, y0 = -0.75, -0.55
        z0 = float(terrain(x0, y0))
        gx, gy = terrain_grad(x0, y0)

        # ------------------------------------------------------------------
        # Segment 1: Function Setup z = f(x, y)
        # ------------------------------------------------------------------
        with self.segment("function_setup") as dur:
            self.set_camera_orientation(phi=62 * DEGREES, theta=-46 * DEGREES)
            axes = make_3d_axes(
                x_range=(-3, 3, 1),
                y_range=(-3, 3, 1),
                z_range=(0, 3.6, 1),
                x_length=6.2,
                y_length=6.2,
                z_length=3.4,
            ).shift(RIGHT * 1.1)

            surf = make_surface(axes, terrain, (-2.5, 2.5), (-2.5, 2.5), resolution=(32, 32), fill_opacity=0.74)

            p_xy = Dot3D(axes.c2p(x0, y0, 0.0), radius=0.07, color=YELLOW_GRAD)
            p_surf = Dot3D(axes.c2p(x0, y0, z0), radius=0.085, color=YELLOW_GRAD)
            v_line = DashedVMobject(
                Line(axes.c2p(x0, y0, 0.0), axes.c2p(x0, y0, z0), color=YELLOW_GRAD, stroke_width=2.0),
                num_dashes=9,
            )

            fn_card = make_card(
                VGroup(
                    MathTex(r"f : \mathbb{R}^2 \to \mathbb{R}", color=BLUE_LIGHT, font_size=30),
                    MathTex(r"(x, y) \mapsto z = f(x, y)", color=INK, font_size=28),
                ).arrange(DOWN, aligned_edge=LEFT, buff=0.14),
                buff=0.22,
                border_color=BLUE_SURFACE,
            ).to_corner(UP + LEFT, buff=0.4)

            self.add_fixed_in_frame_mobjects(fn_card)
            self.play(
                FadeIn(fn_card, run_time=0.9),
                Create(axes, run_time=1.1),
                Create(surf, run_time=2.0),
            )
            self.play(FadeIn(p_xy), Create(v_line), FadeIn(p_surf), run_time=1.0)
            self.hold()

        # ------------------------------------------------------------------
        # Segment 2: Slice along constant y -> df/dx
        # ------------------------------------------------------------------
        with self.segment("partial_x") as dur:
            plane_y = Polygon(
                axes.c2p(-2.5, y0, 0.0),
                axes.c2p(2.5, y0, 0.0),
                axes.c2p(2.5, y0, 3.2),
                axes.c2p(-2.5, y0, 3.2),
                fill_color=TEAL_X,
                fill_opacity=0.14,
                stroke_color=TEAL_X,
                stroke_width=1.4,
            )
            curve_x = ParametricFunction(
                lambda t: axes.c2p(t, y0, float(terrain(t, y0)) + 0.02),
                t_range=(-2.5, 2.5, 0.05),
                color=TEAL_X,
                stroke_width=4.5,
            )
            tan_x = Arrow3D(
                start=axes.c2p(x0, y0, z0 + 0.03),
                end=axes.c2p(x0 + 0.9, y0, z0 + 0.03 + 0.9 * gx),
                color=TEAL_X,
                thickness=0.03,
            )

            px_card = make_card(
                VGroup(
                    Text("Hold y = y₀ fixed:", font=SANS_FONT, font_size=20, color=MUTED),
                    MathTex(r"\frac{\partial f}{\partial x}(x_0, y_0) = \text{slope in } x", color=TEAL_X, font_size=28),
                ).arrange(DOWN, aligned_edge=LEFT, buff=0.1),
                buff=0.2,
                border_color=TEAL_X,
            ).next_to(fn_card, DOWN, aligned_edge=LEFT, buff=0.25)

            self.add_fixed_in_frame_mobjects(px_card)
            self.play(FadeIn(plane_y, run_time=0.9), Create(curve_x, run_time=1.6), FadeIn(px_card, run_time=0.8))
            self.play(FadeIn(tan_x, run_time=0.8))
            self.hold()

        # ------------------------------------------------------------------
        # Segment 3: Slice along constant x -> df/dy
        # ------------------------------------------------------------------
        with self.segment("partial_y") as dur:
            plane_x = Polygon(
                axes.c2p(x0, -2.5, 0.0),
                axes.c2p(x0, 2.5, 0.0),
                axes.c2p(x0, 2.5, 3.2),
                axes.c2p(x0, -2.5, 3.2),
                fill_color=GREEN_Y,
                fill_opacity=0.14,
                stroke_color=GREEN_Y,
                stroke_width=1.4,
            )
            curve_y = ParametricFunction(
                lambda t: axes.c2p(x0, t, float(terrain(x0, t)) + 0.02),
                t_range=(-2.5, 2.5, 0.05),
                color=GREEN_Y,
                stroke_width=4.5,
            )
            tan_y = Arrow3D(
                start=axes.c2p(x0, y0, z0 + 0.03),
                end=axes.c2p(x0, y0 + 0.9, z0 + 0.03 + 0.9 * gy),
                color=GREEN_Y,
                thickness=0.03,
            )

            py_card = make_card(
                VGroup(
                    Text("Hold x = x₀ fixed:", font=SANS_FONT, font_size=20, color=MUTED),
                    MathTex(r"\frac{\partial f}{\partial y}(x_0, y_0) = \text{slope in } y", color=GREEN_Y, font_size=28),
                ).arrange(DOWN, aligned_edge=LEFT, buff=0.1),
                buff=0.2,
                border_color=GREEN_Y,
            ).next_to(px_card, DOWN, aligned_edge=LEFT, buff=0.25)

            self.add_fixed_in_frame_mobjects(py_card)
            self.play(
                plane_y.animate.set_fill(opacity=0.05).set_stroke(opacity=0.3),
                FadeIn(plane_x, run_time=0.9),
                Create(curve_y, run_time=1.6),
                FadeIn(py_card, run_time=0.8),
            )
            self.play(FadeIn(tan_y, run_time=0.8))
            self.hold()

        # ------------------------------------------------------------------
        # Segment 4: Formal Gradient Vector Definition & Learning Goal
        # ------------------------------------------------------------------
        with self.segment("gradient_def") as dur:
            # Show vector components in xy-plane adding up to grad f
            scale = 0.8
            vec_x_xy = Arrow3D(
                start=axes.c2p(x0, y0, 0.02),
                end=axes.c2p(x0 + scale * gx, y0, 0.02),
                color=TEAL_X,
                thickness=0.028,
            )
            vec_y_xy = Arrow3D(
                start=axes.c2p(x0 + scale * gx, y0, 0.02),
                end=axes.c2p(x0 + scale * gx, y0 + scale * gy, 0.02),
                color=GREEN_Y,
                thickness=0.028,
            )
            grad_xy = Arrow3D(
                start=axes.c2p(x0, y0, 0.03),
                end=axes.c2p(x0 + scale * gx, y0 + scale * gy, 0.03),
                color=YELLOW_GRAD,
                thickness=0.038,
            )

            grad_card = make_card(
                VGroup(
                    MathTex(
                        r"\nabla f(x, y) = \begin{bmatrix} \frac{\partial f}{\partial x} \\[4pt] \frac{\partial f}{\partial y} \end{bmatrix}"
                        r" = \frac{\partial f}{\partial x}\,\hat{\mathbf{i}} + \frac{\partial f}{\partial y}\,\hat{\mathbf{j}}",
                        color=YELLOW_GRAD,
                        font_size=28,
                    ),
                    Text(
                        "Goal: Why does this point along the steepest climb?",
                        font=SANS_FONT,
                        font_size=19,
                        color=INK,
                    ),
                ).arrange(DOWN, aligned_edge=LEFT, buff=0.16),
                buff=0.22,
                border_color=YELLOW_GRAD,
            ).to_corner(DOWN + LEFT, buff=0.4)

            self.add_fixed_in_frame_mobjects(grad_card)
            self.play(
                FadeOut(plane_y),
                FadeOut(plane_x),
                FadeIn(vec_x_xy),
                FadeIn(vec_y_xy),
                run_time=1.0,
            )
            self.play(FadeIn(grad_xy, scale=1.05), FadeIn(grad_card, run_time=1.1))
            self.hold(leave=0.9)
            self.play(
                FadeOut(axes),
                FadeOut(surf),
                FadeOut(p_xy),
                FadeOut(p_surf),
                FadeOut(v_line),
                FadeOut(curve_x),
                FadeOut(curve_y),
                FadeOut(tan_x),
                FadeOut(tan_y),
                FadeOut(vec_x_xy),
                FadeOut(vec_y_xy),
                FadeOut(grad_xy),
                FadeOut(fn_card),
                FadeOut(px_card),
                FadeOut(py_card),
                FadeOut(grad_card),
                run_time=0.8,
            )
            self.remove(fn_card, px_card, py_card, grad_card)
