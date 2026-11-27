"""Shared 3Blue1Brown-styled visual primitives (planes, grids, cards, 3D surfaces)."""
from manim import (
    BLUE_B,
    BLUE_C,
    BLUE_D,
    BLUE_E,
    DOWN,
    GREY_B,
    LEFT,
    MathTex,
    NumberPlane,
    RIGHT,
    RoundedRectangle,
    Surface,
    Text,
    ThreeDAxes,
    UP,
    VGroup,
)
import numpy as np

from config import INK, MUTED, PANEL_BG, PANEL_BORDER, SANS_FONT


def make_3b1b_plane(
    x_range=(-4, 4, 1),
    y_range=(-3, 3, 1),
    x_length=7.5,
    y_length=5.6,
    axis_opacity=0.85,
):
    """Iconic 3Blue1Brown faint-blue coordinate grid on pure black."""
    plane = NumberPlane(
        x_range=x_range,
        y_range=y_range,
        x_length=x_length,
        y_length=y_length,
        background_line_style={
            "stroke_color": BLUE_E,
            "stroke_width": 1.1,
            "stroke_opacity": 0.45,
        },
        faded_line_style={
            "stroke_color": BLUE_E,
            "stroke_width": 0.6,
            "stroke_opacity": 0.20,
        },
        faded_line_ratio=2,
        axis_config={
            "stroke_color": GREY_B,
            "stroke_width": 2.0,
            "stroke_opacity": axis_opacity,
            "include_tip": True,
            "tip_length": 0.16,
            "tip_width": 0.12,
        },
    )
    return plane


def make_3d_axes(
    x_range=(-3, 3, 1),
    y_range=(-3, 3, 1),
    z_range=(0, 3.5, 1),
    x_length=6.4,
    y_length=6.4,
    z_length=3.6,
):
    """Clean 3D axes matching 3b1b dark aesthetic."""
    axes = ThreeDAxes(
        x_range=x_range,
        y_range=y_range,
        z_range=z_range,
        x_length=x_length,
        y_length=y_length,
        z_length=z_length,
        axis_config={
            "stroke_color": MUTED,
            "stroke_width": 1.8,
            "include_tip": True,
            "tip_length": 0.16,
            "tip_width": 0.11,
        },
    )
    return axes


def make_surface(axes, func, u_range, v_range, resolution=(36, 36), fill_opacity=0.82):
    """Classic 3Blue1Brown checkerboard-shaded 3D surface."""
    surf = Surface(
        lambda u, v: axes.c2p(u, v, func(u, v)),
        u_range=u_range,
        v_range=v_range,
        resolution=resolution,
        fill_opacity=fill_opacity,
        checkerboard_colors=[BLUE_D, BLUE_E],
        stroke_color=BLUE_B,
        stroke_width=0.45,
        stroke_opacity=0.45,
    )
    return surf


def make_card(content_mob, buff=0.28, corner_radius=0.14, border_color=PANEL_BORDER, fill_opacity=0.90):
    """Dark translucent panel behind equations/text for legibility over graphs."""
    box = RoundedRectangle(
        width=content_mob.width + 2 * buff,
        height=content_mob.height + 2 * buff,
        corner_radius=corner_radius,
        fill_color=PANEL_BG,
        fill_opacity=fill_opacity,
        stroke_color=border_color,
        stroke_width=1.6,
    )
    box.move_to(content_mob)
    return VGroup(box, content_mob)


def make_caption(text_str, font_size=24, color=INK):
    """Clean sans-serif label."""
    return Text(text_str, font=SANS_FONT, font_size=font_size, color=color)
