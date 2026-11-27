"""Scene 1: Hook / Context — Opening frame and the foggy mountain climb puzzle."""
import math
import numpy as np
from manim import (
    Arrow3D,
    ArrowVectorField,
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
    RIGHT,
    Text,
    UP,
    VGroup,
    ValueTracker,
    Write,
    always_redraw,
    Circle,
)

from components.visuals import make_3d_axes, make_card, make_surface
from config import (
    BLUE_LIGHT,
    BLUE_SURFACE,
    CONCEPT,
    COURSE,
    INK,
    MUTED,
    ORANGE_DIR,
    SANS_FONT,
    STUDENT_ID,
    STUDENT_NAME,
    SUBTITLE,
    TEAL_X,
    TITLE,
    YELLOW_GRAD,
)
from utilities.base_scene import NarratedThreeDScene
from utilities.maths import terrain, terrain_grad


class Scene1Hook(NarratedThreeDScene):
    KEY = "s1"

    def construct(self):
        # ------------------------------------------------------------------
        # Segment 1: Opening Frame (Title, Concept, Student Name & ID)
        # ------------------------------------------------------------------
        with self.segment("title_card") as dur:
            # Subtle 3b1b gradient field backdrop for the opening card
            bg_field = ArrowVectorField(
                lambda p: np.array([p[0] * 0.35, p[1] * 0.55, 0.0]),
                x_range=[-6.5, 6.5, 1.0],
                y_range=[-3.6, 3.6, 0.9],
                colors=[BLUE_SURFACE, TEAL_X, YELLOW_GRAD],
                length_func=lambda n: 0.42 * np.tanh(n * 0.5),
            ).set_opacity(0.24)

            title = Text(TITLE, font=SANS_FONT, font_size=54, color=INK, weight="BOLD")
            accent = Line(LEFT * 3.1, RIGHT * 3.1, color=YELLOW_GRAD, stroke_width=3.5)
            subtitle = Text(SUBTITLE, font=SANS_FONT, font_size=26, color=BLUE_LIGHT)
            concept_lbl = Text(CONCEPT, font=SANS_FONT, font_size=20, color=TEAL_X)
            meta = Text(
                f"{STUDENT_NAME}  |  ID: {STUDENT_ID}  |  {COURSE}",
                font=SANS_FONT,
                font_size=19,
                color=MUTED,
            )

            center_group = VGroup(title, accent, subtitle, concept_lbl).arrange(DOWN, buff=0.28)
            center_group.shift(UP * 0.35)
            meta.to_edge(DOWN, buff=0.45)

            self.add_fixed_in_frame_mobjects(bg_field, center_group, meta)
            self.play(
                FadeIn(bg_field, run_time=1.0),
                Write(title, run_time=1.3),
                Create(accent, run_time=0.9),
            )
            self.play(FadeIn(subtitle, shift=UP * 0.15, run_time=0.8), FadeIn(concept_lbl, run_time=0.7), FadeIn(meta, run_time=0.7))
            self.hold(leave=0.9)
            self.play(FadeOut(bg_field), FadeOut(center_group), FadeOut(meta), run_time=0.8)
            self.remove(bg_field, center_group, meta)

        # ------------------------------------------------------------------
        # Segment 2: Foggy Mountain Terrain z = f(x, y)
        # ------------------------------------------------------------------
        with self.segment("foggy_hill") as dur:
            self.set_camera_orientation(phi=64 * DEGREES, theta=-48 * DEGREES)
            axes = make_3d_axes(
                x_range=(-3, 3, 1),
                y_range=(-3, 3, 1),
                z_range=(0, 3.6, 1),
                x_length=6.4,
                y_length=6.4,
                z_length=3.5,
            )
            surf = make_surface(axes, terrain, (-2.6, 2.6), (-2.6, 2.6), resolution=(24, 24))

            x0, y0 = -0.75, -0.55
            z0 = float(terrain(x0, y0))
            hiker_dot = Dot3D(axes.c2p(x0, y0, z0), radius=0.09, color=YELLOW_GRAD)
            base_dot = Dot3D(axes.c2p(x0, y0, 0.0), radius=0.06, color=YELLOW_GRAD)
            drop_line = DashedVMobject(
                Line(axes.c2p(x0, y0, 0.0), axes.c2p(x0, y0, z0), color=YELLOW_GRAD, stroke_width=2.0),
                num_dashes=10,
            )

            hud_eq = make_card(
                MathTex("z = f(x, y)", color=BLUE_LIGHT, font_size=34),
                buff=0.2,
                border_color=BLUE_SURFACE,
            ).to_corner(UP + LEFT, buff=0.45)

            self.play(Create(axes, run_time=1.2), Create(surf, run_time=2.4))
            self.add_fixed_in_frame_mobjects(hud_eq)
            self.play(FadeIn(hud_eq, run_time=0.8), FadeIn(base_dot), Create(drop_line), FadeIn(hiker_dot, scale=1.3))
            self.begin_ambient_camera_rotation(rate=0.09)
            self.hold()

        # ------------------------------------------------------------------
        # Segment 3: 360-degree Compass Puzzle
        # ------------------------------------------------------------------
        with self.segment("compass_puzzle") as dur:
            angle = ValueTracker(0.0)
            gx, gy = terrain_grad(x0, y0)
            grad_norm = math.hypot(gx, gy)
            theta_best = math.atan2(gy, gx)

            # Compass ring around base point on xy-plane
            ring_r = 0.85
            compass_ring = DashedVMobject(
                Circle(radius=axes.c2p(ring_r, 0, 0)[0] - axes.c2p(0, 0, 0)[0], color=MUTED, stroke_width=1.8)
                .move_to(axes.c2p(x0, y0, 0.0)),
                num_dashes=28,
            )

            u_arrow = always_redraw(
                lambda: Line(
                    axes.c2p(x0, y0, 0.03),
                    axes.c2p(
                        x0 + ring_r * math.cos(angle.get_value()),
                        y0 + ring_r * math.sin(angle.get_value()),
                        0.03,
                    ),
                    color=ORANGE_DIR,
                    stroke_width=6,
                )
            )
            u_tip = always_redraw(
                lambda: Dot3D(
                    axes.c2p(
                        x0 + ring_r * math.cos(angle.get_value()),
                        y0 + ring_r * math.sin(angle.get_value()),
                        0.03,
                    ),
                    radius=0.06,
                    color=ORANGE_DIR,
                )
            )

            # Tangent line + tip on surface in direction u
            surf_arrow = always_redraw(
                lambda: Line(
                    axes.c2p(x0, y0, z0 + 0.04),
                    axes.c2p(
                        x0 + 0.85 * math.cos(angle.get_value()),
                        y0 + 0.85 * math.sin(angle.get_value()),
                        z0 + 0.04 + 0.85 * (gx * math.cos(angle.get_value()) + gy * math.sin(angle.get_value())),
                    ),
                    color=ORANGE_DIR,
                    stroke_width=6.5,
                )
            )
            surf_tip = always_redraw(
                lambda: Dot3D(
                    axes.c2p(
                        x0 + 0.85 * math.cos(angle.get_value()),
                        y0 + 0.85 * math.sin(angle.get_value()),
                        z0 + 0.04 + 0.85 * (gx * math.cos(angle.get_value()) + gy * math.sin(angle.get_value())),
                    ),
                    radius=0.065,
                    color=ORANGE_DIR,
                )
            )

            q_card = make_card(
                Text("Which unit direction u climbs steepest?", font=SANS_FONT, font_size=24, color=INK),
                buff=0.22,
                border_color=ORANGE_DIR,
            ).to_corner(UP + RIGHT, buff=0.45)

            self.add_fixed_in_frame_mobjects(q_card)
            self.play(
                Create(compass_ring, run_time=0.8),
                FadeIn(u_arrow, run_time=0.8),
                FadeIn(u_tip, run_time=0.8),
                FadeIn(surf_arrow, run_time=0.8),
                FadeIn(surf_tip, run_time=0.8),
                FadeIn(q_card, run_time=0.7),
            )
            self.play(angle.animate.set_value(2 * math.pi + theta_best), run_time=min(4.8, dur - 2.6))
            self.hold()

        # ------------------------------------------------------------------
        # Segment 4: Bridge to the Gradient Vector
        # ------------------------------------------------------------------
        with self.segment("bridge") as dur:
            self.stop_ambient_camera_rotation()
            # Replace dynamic arrow with glowing YELLOW gradient arrow
            best_len = 0.95
            ux_b, uy_b = gx / grad_norm, gy / grad_norm
            grad_xy = Arrow3D(
                start=axes.c2p(x0, y0, 0.02),
                end=axes.c2p(x0 + best_len * ux_b, y0 + best_len * uy_b, 0.02),
                color=YELLOW_GRAD,
                thickness=0.035,
            )
            grad_surf = Arrow3D(
                start=axes.c2p(x0, y0, z0 + 0.02),
                end=axes.c2p(
                    x0 + best_len * ux_b,
                    y0 + best_len * uy_b,
                    z0 + 0.02 + best_len * grad_norm,
                ),
                color=YELLOW_GRAD,
                thickness=0.035,
            )
            ans_card = make_card(
                MathTex(r"\nabla f(x_0, y_0)", color=YELLOW_GRAD, font_size=40),
                buff=0.25,
                border_color=YELLOW_GRAD,
            ).to_corner(UP + RIGHT, buff=0.45)

            self.play(
                FadeOut(u_arrow),
                FadeOut(u_tip),
                FadeOut(surf_arrow),
                FadeOut(surf_tip),
                FadeOut(q_card),
                FadeIn(grad_xy),
                FadeIn(grad_surf),
                run_time=1.0,
            )
            self.remove(q_card)
            self.add_fixed_in_frame_mobjects(ans_card)
            self.play(FadeIn(ans_card, scale=1.08, run_time=0.9))
            self.hold(leave=1.1)
            self.play(
                FadeOut(axes),
                FadeOut(surf),
                FadeOut(hiker_dot),
                FadeOut(base_dot),
                FadeOut(drop_line),
                FadeOut(compass_ring),
                FadeOut(grad_xy),
                FadeOut(grad_surf),
                FadeOut(hud_eq),
                FadeOut(ans_card),
                run_time=0.9,
            )
            self.remove(hud_eq, ans_card)
