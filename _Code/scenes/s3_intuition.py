"""Scene 3: Visual Intuition — Local linearity, tangent plane, dot product & cos(theta)."""
import math
import numpy as np
from manim import (
    Angle,
    Arrow,
    Arrow3D,
    Circle,
    Create,
    DEGREES,
    DOWN,
    DashedLine,
    DashedVMobject,
    Dot,
    Dot3D,
    FadeIn,
    FadeOut,
    LEFT,
    Line,
    MathTex,
    Polygon,
    RIGHT,
    Surface,
    Text,
    UP,
    VGroup,
    ValueTracker,
    Vector,
    Write,
    always_redraw,
)

from components.visuals import make_3b1b_plane, make_3d_axes, make_card, make_surface
from config import (
    BLUE_LIGHT,
    BLUE_SURFACE,
    GREEN_Y,
    INK,
    MUTED,
    ORANGE_DIR,
    PURPLE_ANGLE,
    RED_ALERT,
    SANS_FONT,
    TEAL_X,
    YELLOW_GRAD,
)
from utilities.base_scene import NarratedThreeDScene
from utilities.maths import terrain, terrain_grad, terrain_tangent_z


class Scene3Intuition(NarratedThreeDScene):
    KEY = "s3"

    def construct(self):
        x0, y0 = -0.75, -0.55
        z0 = float(terrain(x0, y0))
        gx, gy = terrain_grad(x0, y0)

        # ------------------------------------------------------------------
        # Segment 1: Zoom in -> Local Linearity / Tangent Plane
        # ------------------------------------------------------------------
        with self.segment("local_linearity") as dur:
            self.set_camera_orientation(phi=62 * DEGREES, theta=-42 * DEGREES)
            axes = make_3d_axes(
                x_range=(-3, 3, 1),
                y_range=(-3, 3, 1),
                z_range=(0, 3.6, 1),
                x_length=6.4,
                y_length=6.4,
                z_length=3.5,
            )
            surf = make_surface(axes, terrain, (-2.5, 2.5), (-2.5, 2.5), resolution=(24, 24), fill_opacity=0.78)
            p_surf = Dot3D(axes.c2p(x0, y0, z0), radius=0.075, color=YELLOW_GRAD)

            # Tangent plane patch centered at (x0, y0)
            patch = 0.85
            tan_plane = Surface(
                lambda u, v: axes.c2p(u, v, terrain_tangent_z(u, v, x0, y0) + 0.01),
                u_range=(x0 - patch, x0 + patch),
                v_range=(y0 - patch, y0 + patch),
                resolution=(8, 8),
                fill_color=BLUE_LIGHT,
                fill_opacity=0.45,
                stroke_color=BLUE_LIGHT,
                stroke_width=1.0,
            )

            zoom_lbl = make_card(
                Text("Zoom in: smooth surface ≈ flat tangent plane", font=SANS_FONT, font_size=22, color=BLUE_LIGHT),
                buff=0.2,
                border_color=BLUE_SURFACE,
            ).to_corner(UP + LEFT, buff=0.4)

            self.play(Create(axes, run_time=1.0), Create(surf, run_time=1.5), FadeIn(p_surf))
            self.add_fixed_in_frame_mobjects(zoom_lbl)
            self.play(FadeIn(zoom_lbl, run_time=0.7))
            self.move_camera(
                phi=64 * DEGREES,
                theta=-32 * DEGREES,
                frame_center=axes.c2p(x0, y0, z0 * 0.55),
                zoom=1.85,
                run_time=2.4,
            )
            self.play(Create(tan_plane, run_time=1.4))
            self.hold()

        # ------------------------------------------------------------------
        # Segment 2: Tiny Step h*u -> Delta z expansion
        # ------------------------------------------------------------------
        with self.segment("step_expansion") as dur:
            # Tiny step direction u = (cos(0.95), sin(0.95))
            ang = 0.95
            ux, uy = math.cos(ang), math.sin(ang)
            h_vis = 0.62
            dx, dy = h_vis * ux, h_vis * uy
            z_tan = terrain_tangent_z(x0 + dx, y0 + dy, x0, y0)

            step_x = Arrow3D(
                start=axes.c2p(x0, y0, z0 + 0.015),
                end=axes.c2p(x0 + dx, y0, z0 + 0.015),
                color=TEAL_X,
                thickness=0.022,
            )
            step_y = Arrow3D(
                start=axes.c2p(x0 + dx, y0, z0 + 0.015),
                end=axes.c2p(x0 + dx, y0 + dy, z0 + 0.015),
                color=GREEN_Y,
                thickness=0.022,
            )
            step_u = Arrow3D(
                start=axes.c2p(x0, y0, z0 + 0.02),
                end=axes.c2p(x0 + dx, y0 + dy, z0 + 0.02),
                color=ORANGE_DIR,
                thickness=0.026,
            )
            rise_line = Line(
                axes.c2p(x0 + dx, y0 + dy, z0 + 0.02),
                axes.c2p(x0 + dx, y0 + dy, z_tan + 0.02),
                color=YELLOW_GRAD,
                stroke_width=4.0,
            )

            dz_eq = make_card(
                VGroup(
                    MathTex(r"\text{Step } h\mathbf{u} = (h u_x,\, h u_y)", color=ORANGE_DIR, font_size=26),
                    MathTex(
                        r"\Delta z \approx \frac{\partial f}{\partial x}(h u_x) + \frac{\partial f}{\partial y}(h u_y)",
                        color=INK,
                        font_size=26,
                    ),
                ).arrange(DOWN, aligned_edge=LEFT, buff=0.14),
                buff=0.22,
                border_color=ORANGE_DIR,
            ).to_corner(UP + RIGHT, buff=0.4)

            self.add_fixed_in_frame_mobjects(dz_eq)
            self.play(
                FadeIn(step_x),
                FadeIn(step_y),
                FadeIn(step_u),
                Create(rise_line),
                FadeIn(dz_eq, run_time=1.0),
                run_time=2.2,
            )
            self.hold()

        # ------------------------------------------------------------------
        # Segment 3: Divide by h -> Directional Derivative = grad f . u
        # ------------------------------------------------------------------
        with self.segment("dot_product") as dur:
            dot_eq = make_card(
                VGroup(
                    MathTex(
                        r"D_{\mathbf{u}} f = \lim_{h\to 0}\frac{f(\mathbf{x}_0 + h\mathbf{u}) - f(\mathbf{x}_0)}{h}",
                        color=INK,
                        font_size=25,
                    ),
                    MathTex(
                        r"= \frac{\partial f}{\partial x} u_x + \frac{\partial f}{\partial y} u_y"
                        r" = \nabla f \cdot \mathbf{u}",
                        color=YELLOW_GRAD,
                        font_size=28,
                    ),
                ).arrange(DOWN, aligned_edge=LEFT, buff=0.16),
                buff=0.22,
                border_color=YELLOW_GRAD,
            ).to_corner(DOWN + RIGHT, buff=0.4)

            self.add_fixed_in_frame_mobjects(dot_eq)
            self.play(FadeIn(dot_eq, run_time=1.1))
            self.hold(leave=1.1)

            # Fade out 3D scene and reset camera cleanly to 2D
            self.play(
                FadeOut(axes),
                FadeOut(surf),
                FadeOut(p_surf),
                FadeOut(tan_plane),
                FadeOut(step_x),
                FadeOut(step_y),
                FadeOut(step_u),
                FadeOut(rise_line),
                FadeOut(zoom_lbl),
                FadeOut(dz_eq),
                FadeOut(dot_eq),
                run_time=0.9,
            )
            self.remove(zoom_lbl, dz_eq, dot_eq)

        # ------------------------------------------------------------------
        # Segment 4: 2D Dot Product & cos(theta) Geometry
        # ------------------------------------------------------------------
        with self.segment("cosine_geometry") as dur:
            self.set_camera_orientation(phi=0 * DEGREES, theta=-90 * DEGREES, frame_center=[0, 0, 0], zoom=1.0)

            plane = make_3b1b_plane(
                x_range=(-3, 4, 1),
                y_range=(-2.5, 2.5, 1),
                x_length=6.6,
                y_length=4.8,
            ).to_edge(LEFT, buff=0.55)

            origin = plane.c2p(0, 0)
            grad_dir = np.array([math.cos(0.45), math.sin(0.45), 0.0])
            grad_len_px = 2.55
            u_len_px = 1.45

            grad_vec = Arrow(
                origin,
                origin + grad_len_px * grad_dir,
                buff=0,
                color=YELLOW_GRAD,
                stroke_width=6,
                max_tip_length_to_length_ratio=0.14,
            )
            grad_lbl = MathTex(r"\nabla f", color=YELLOW_GRAD, font_size=34).next_to(
                grad_vec.get_end(), UP + RIGHT, buff=0.1
            )

            unit_circle = DashedVMobject(
                Circle(radius=u_len_px, color=MUTED, stroke_width=1.6).move_to(origin),
                num_dashes=36,
            )
            unit_lbl = MathTex(r"\|\mathbf{u}\| = 1", color=MUTED, font_size=22).next_to(
                unit_circle, DOWN, buff=0.12
            )

            theta_tracker = ValueTracker(0.95)  # offset relative to grad angle 0.45

            u_vec = always_redraw(
                lambda: Arrow(
                    origin,
                    origin
                    + u_len_px
                    * np.array([
                        math.cos(0.45 + theta_tracker.get_value()),
                        math.sin(0.45 + theta_tracker.get_value()),
                        0.0,
                    ]),
                    buff=0,
                    color=ORANGE_DIR,
                    stroke_width=5,
                    max_tip_length_to_length_ratio=0.18,
                )
            )

            # Projection of u onto grad f direction
            proj_line = always_redraw(
                lambda: DashedLine(
                    origin
                    + u_len_px
                    * np.array([
                        math.cos(0.45 + theta_tracker.get_value()),
                        math.sin(0.45 + theta_tracker.get_value()),
                        0.0,
                    ]),
                    origin + (u_len_px * math.cos(theta_tracker.get_value())) * grad_dir,
                    color=PURPLE_ANGLE,
                    stroke_width=2.5,
                )
            )
            proj_seg = always_redraw(
                lambda: Line(
                    origin,
                    origin + (u_len_px * math.cos(theta_tracker.get_value())) * grad_dir,
                    color=TEAL_X,
                    stroke_width=6.0,
                )
            )
            u_lbl = always_redraw(
                lambda: MathTex(r"\mathbf{u}", color=ORANGE_DIR, font_size=32).move_to(
                    origin
                    + (u_len_px + 0.32)
                    * np.array([
                        math.cos(0.45 + theta_tracker.get_value()),
                        math.sin(0.45 + theta_tracker.get_value()),
                        0.0,
                    ])
                )
            )

            cos_card = make_card(
                VGroup(
                    MathTex(
                        r"D_{\mathbf{u}} f = \nabla f \cdot \mathbf{u}",
                        color=INK,
                        font_size=30,
                    ),
                    MathTex(
                        r"= \|\nabla f\|\,\underbrace{\|\mathbf{u}\|}_{=\,1}\,\cos\theta",
                        color=BLUE_LIGHT,
                        font_size=28,
                    ),
                    MathTex(
                        r"= \|\nabla f\|\cos\theta",
                        color=YELLOW_GRAD,
                        font_size=32,
                    ),
                ).arrange(DOWN, aligned_edge=LEFT, buff=0.20),
                buff=0.26,
                border_color=BLUE_SURFACE,
            )
            cos_card[0].stretch_to_fit_width(4.75)
            cos_card[0].move_to(cos_card[1])
            cos_card[1].align_to(cos_card[0], LEFT).shift(RIGHT * 0.26)
            cos_card.to_edge(RIGHT, buff=0.55).shift(UP * 0.95)

            self.play(Create(plane, run_time=1.0), Create(unit_circle, run_time=0.8), FadeIn(unit_lbl))
            self.play(Create(grad_vec), Write(grad_lbl), Create(u_vec), Write(u_lbl), run_time=1.2)
            self.play(Create(proj_line), Create(proj_seg), FadeIn(cos_card, run_time=1.1))
            self.hold()

        # ------------------------------------------------------------------
        # Segment 5: Why theta = 0 Wins (+1, 0, -1)
        # ------------------------------------------------------------------
        with self.segment("maximize_cos") as dur:
            from manim import DecimalNumber, RoundedRectangle
            from config import PANEL_BG

            theta_lbl = MathTex(r"\theta =", color=PURPLE_ANGLE, font_size=28)
            theta_num = DecimalNumber(
                math.degrees(theta_tracker.get_value()),
                num_decimal_places=0,
                font_size=28,
                color=PURPLE_ANGLE,
                unit=r"^{\circ}",
            )
            cos_lbl = MathTex(r"\cos\theta =", color=PURPLE_ANGLE, font_size=28)
            cos_num = DecimalNumber(
                math.cos(theta_tracker.get_value()),
                num_decimal_places=2,
                include_sign=True,
                font_size=28,
                color=PURPLE_ANGLE,
            )

            theta_num.add_updater(lambda m: m.set_value(abs(math.degrees(theta_tracker.get_value()))))
            cos_num.add_updater(lambda m: m.set_value(math.cos(theta_tracker.get_value())))

            row_top = VGroup(theta_lbl, theta_num, cos_lbl, cos_num).arrange(RIGHT, buff=0.14)
            msg_max = Text("Max ascent! (Steepest climb)", font=SANS_FONT, font_size=20, color=YELLOW_GRAD)
            msg_zero = Text("Zero change (along contour)", font=SANS_FONT, font_size=20, color=BLUE_LIGHT)
            msg_min = Text("Steepest descent (-||∇f||)", font=SANS_FONT, font_size=20, color=RED_ALERT)
            msg_mid = Text("Varying angle θ...", font=SANS_FONT, font_size=20, color=INK)

            panel_bg = RoundedRectangle(
                width=4.75,
                height=1.35,
                corner_radius=0.14,
                fill_color=PANEL_BG,
                fill_opacity=0.90,
                stroke_color=BLUE_SURFACE,
                stroke_width=1.6,
            ).next_to(cos_card, DOWN, aligned_edge=LEFT, buff=0.30)
            row_top.move_to(panel_bg.get_top() + DOWN * 0.36).align_to(panel_bg, LEFT).shift(RIGHT * 0.24)
            for msg in (msg_max, msg_zero, msg_min, msg_mid):
                msg.move_to(panel_bg.get_bottom() + UP * 0.36).align_to(panel_bg, LEFT).shift(RIGHT * 0.24)

            self.play(FadeIn(panel_bg), FadeIn(row_top), FadeIn(msg_mid), run_time=0.5)
            # 1) Sweep to theta = 0 (steepest ascent)
            self.play(theta_tracker.animate.set_value(0.0), run_time=2.0)
            self.play(FadeOut(msg_mid, run_time=0.2), FadeIn(msg_max, run_time=0.3))
            self.wait(0.8)
            # 2) Sweep to 90 deg (orthogonal / level curve)
            self.play(FadeOut(msg_max, run_time=0.2), theta_tracker.animate.set_value(math.pi / 2), run_time=2.0)
            self.play(FadeIn(msg_zero, run_time=0.3))
            self.wait(0.8)
            # 3) Sweep to 180 deg (steepest descent)
            self.play(FadeOut(msg_zero, run_time=0.2), theta_tracker.animate.set_value(math.pi), run_time=2.0)
            self.play(FadeIn(msg_min, run_time=0.3))
            self.wait(0.6)
            # Return cleanly to theta = 0
            self.play(FadeOut(msg_min, run_time=0.2), theta_tracker.animate.set_value(0.0), run_time=1.3)
            self.play(FadeIn(msg_max, run_time=0.3))
            self.hold(leave=0.9)
            theta_num.clear_updaters()
            cos_num.clear_updaters()
            self.play(
                FadeOut(plane),
                FadeOut(unit_circle),
                FadeOut(unit_lbl),
                FadeOut(grad_vec),
                FadeOut(grad_lbl),
                FadeOut(u_vec),
                FadeOut(u_lbl),
                FadeOut(proj_line),
                FadeOut(proj_seg),
                FadeOut(cos_card),
                FadeOut(panel_bg),
                FadeOut(row_top),
                FadeOut(msg_max),
                run_time=0.8,
            )
