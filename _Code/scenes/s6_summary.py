"""Scene 6: Summary & Credits — Three core takeaways, answer, and AI disclosure."""
from manim import (
    Create,
    DOWN,
    FadeIn,
    FadeOut,
    LEFT,
    Line,
    MathTex,
    RIGHT,
    Text,
    UP,
    VGroup,
    Write,
)

from components.visuals import make_card
from config import (
    BLUE_LIGHT,
    BLUE_SURFACE,
    COURSE,
    GREEN_Y,
    INK,
    MUSIC_CREDIT,
    MUTED,
    ORANGE_DIR,
    SANS_FONT,
    STUDENT_ID,
    STUDENT_NAME,
    TEAL_X,
    TITLE,
    YELLOW_GRAD,
)
from utilities.base_scene import NarratedScene


class Scene6Summary(NarratedScene):
    KEY = "s6"

    def construct(self):
        # ------------------------------------------------------------------
        # Segment 1: Three Core Takeaways
        # ------------------------------------------------------------------
        with self.segment("takeaways") as dur:
            heading = Text("Three Core Takeaways", font=SANS_FONT, font_size=40, color=INK, weight="BOLD").to_edge(UP, buff=0.55)
            rule = Line(LEFT * 3.2, RIGHT * 3.2, color=YELLOW_GRAD, stroke_width=2.5).next_to(heading, DOWN, buff=0.18)

            c1 = make_card(
                VGroup(
                    Text("1. Components", font=SANS_FONT, font_size=24, color=TEAL_X, weight="BOLD"),
                    MathTex(
                        r"\nabla f(x, y) = \begin{bmatrix} \partial f/\partial x \\ \partial f/\partial y \end{bmatrix}",
                        color=INK,
                        font_size=28,
                    ),
                    Text("Bundles axis-aligned slopes into one vector.", font=SANS_FONT, font_size=20, color=MUTED),
                ).arrange(DOWN, aligned_edge=LEFT, buff=0.14),
                buff=0.24,
                border_color=TEAL_X,
            )

            c2 = make_card(
                VGroup(
                    Text("2. Steepest Ascent", font=SANS_FONT, font_size=24, color=YELLOW_GRAD, weight="BOLD"),
                    MathTex(
                        r"D_{\mathbf{u}} f = \nabla f \cdot \mathbf{u} = \|\nabla f\|\cos\theta",
                        color=INK,
                        font_size=28,
                    ),
                    Text("Max rate ||∇f|| occurs at θ = 0° (along ∇f).", font=SANS_FONT, font_size=20, color=MUTED),
                ).arrange(DOWN, aligned_edge=LEFT, buff=0.14),
                buff=0.24,
                border_color=YELLOW_GRAD,
            )

            c3 = make_card(
                VGroup(
                    Text("3. Contour Geometry", font=SANS_FONT, font_size=24, color=BLUE_LIGHT, weight="BOLD"),
                    MathTex(
                        r"\nabla f \perp \text{level curve } f(x,y) = c",
                        color=INK,
                        font_size=28,
                    ),
                    Text("Zero change along contours; denser lines = larger ||∇f||.", font=SANS_FONT, font_size=20, color=MUTED),
                ).arrange(DOWN, aligned_edge=LEFT, buff=0.14),
                buff=0.24,
                border_color=BLUE_LIGHT,
            )

            cards = VGroup(c1, c2, c3).arrange(DOWN, buff=0.26).next_to(rule, DOWN, buff=0.35)
            # Ensure uniform width
            target_w = max(c.width for c in cards)
            for c in cards:
                c[0].stretch_to_fit_width(target_w)
                c[0].move_to(c[1], coor_mask=[0, 1, 0])
                c[0].align_to(cards, LEFT)
                c[1].align_to(c[0], LEFT).shift(RIGHT * 0.24)

            self.play(Write(heading, run_time=0.9), Create(rule, run_time=0.7))
            self.play(FadeIn(c1, shift=UP * 0.18, run_time=1.0))
            self.hold(leave=max(1.0, dur - 11.5))
            self.play(FadeIn(c2, shift=UP * 0.18, run_time=1.0))
            self.wait(min(3.5, max(1.0, (dur - 6.0) * 0.45)))
            self.play(FadeIn(c3, shift=UP * 0.18, run_time=1.0))
            self.hold(leave=0.9)
            self.play(FadeOut(heading), FadeOut(rule), FadeOut(cards), run_time=0.8)

        # ------------------------------------------------------------------
        # Segment 2: Answer & Credits Frame
        # ------------------------------------------------------------------
        with self.segment("closing") as dur:
            answer = make_card(
                VGroup(
                    Text("Answer to the Foggy Mountain Puzzle:", font=SANS_FONT, font_size=22, color=ORANGE_DIR, weight="BOLD"),
                    MathTex(
                        r"\text{Climb steepest: follow } +\nabla f \quad|\quad \text{Descend fastest: follow } -\nabla f",
                        color=YELLOW_GRAD,
                        font_size=26,
                    ),
                ).arrange(DOWN, buff=0.15),
                buff=0.24,
                border_color=YELLOW_GRAD,
            ).to_edge(UP, buff=0.55)

            credits_block = VGroup(
                Text(f"{TITLE}  ·  {COURSE}", font=SANS_FONT, font_size=24, color=INK, weight="BOLD"),
                Text(f"Student: {STUDENT_NAME}  |  ID: {STUDENT_ID}", font=SANS_FONT, font_size=20, color=BLUE_LIGHT),
                Line(LEFT * 4.5, RIGHT * 4.5, color=MUTED, stroke_width=1.0),
                Text(
                    "References: OpenStax Calculus Vol. 3 (§4.6 Directional Derivatives & Gradient)  ·  Inspiration: 3Blue1Brown",
                    font=SANS_FONT,
                    font_size=16,
                    color=MUTED,
                ),
                Text(
                    f"Tools: Manim Community v0.22.1, Python 3.13, LaTeX, FFmpeg  ·  Music: {MUSIC_CREDIT}",
                    font=SANS_FONT,
                    font_size=16,
                    color=MUTED,
                ),
                Text(
                    "AI Disclosure: AI assistance (Antigravity / Gemini) used for script, animation code & docs; AI voice via edge-tts.",
                    font=SANS_FONT,
                    font_size=16,
                    color=GREEN_Y,
                ),
            ).arrange(DOWN, buff=0.18).next_to(answer, DOWN, buff=0.45)

            thanks = Text("Thank you for watching.", font=SANS_FONT, font_size=26, color=INK).to_edge(DOWN, buff=0.55)

            self.play(FadeIn(answer, shift=UP * 0.15, run_time=1.0))
            self.play(FadeIn(credits_block, run_time=1.4))
            self.play(Write(thanks, run_time=1.0))
            self.hold()
