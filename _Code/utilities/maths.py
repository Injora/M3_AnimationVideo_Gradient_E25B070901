"""Exact mathematics for the Gradient animation video.

All worked-example quantities are computed with exact Fractions so that
scripts/validate.py can verify every number shown on screen without
floating-point rounding ambiguity.
"""
from fractions import Fraction
import math
import numpy as np


# ---------------------------------------------------------------------------
# 1. Smooth mountain terrain used in Scenes 1-3 (visual intuition)
# ---------------------------------------------------------------------------
def terrain(x, y):
    """Asymmetric two-peak hill z = h(x, y) for geometric intuition."""
    g1 = 2.5 * np.exp(-0.26 * (x**2 + 1.35 * y**2))
    g2 = 0.95 * np.exp(-0.48 * ((x - 1.35) ** 2 + (y - 0.85) ** 2))
    return g1 + g2


def terrain_grad(x, y):
    """Exact analytical gradient (dh/dx, dh/dy) of the terrain surface."""
    g1 = 2.5 * np.exp(-0.26 * (x**2 + 1.35 * y**2))
    g2 = 0.95 * np.exp(-0.48 * ((x - 1.35) ** 2 + (y - 0.85) ** 2))
    dh_dx = g1 * (-0.52 * x) + g2 * (-0.96 * (x - 1.35))
    dh_dy = g1 * (-0.702 * y) + g2 * (-0.96 * (y - 0.85))
    return float(dh_dx), float(dh_dy)


def terrain_tangent_z(x, y, x0, y0):
    """Linear tangent plane approximation to terrain at (x0, y0)."""
    z0 = float(terrain(x0, y0))
    gx, gy = terrain_grad(x0, y0)
    return z0 + gx * (x - x0) + gy * (y - y0)


# ---------------------------------------------------------------------------
# 2. Worked example in Scenes 4-5: f(x, y) = x^2 + 2 y^2 at P = (3, 2)
# ---------------------------------------------------------------------------
P0 = (Fraction(3), Fraction(2))


def f_exact(x, y):
    """f(x, y) = x^2 + 2y^2."""
    return x**2 + 2 * y**2


def df_dx_exact(x, y):
    """Partial derivative df/dx = 2x."""
    return 2 * x


def df_dy_exact(x, y):
    """Partial derivative df/dy = 4y."""
    return 4 * y


def grad_exact(x, y):
    """Gradient vector (df/dx, df/dy) = (2x, 4y)."""
    return (df_dx_exact(x, y), df_dy_exact(x, y))


def grad_norm_sq_exact(x, y):
    """Squared Euclidean norm ||grad f||^2."""
    gx, gy = grad_exact(x, y)
    return gx**2 + gy**2


def directional_derivative_exact(x, y, ux, uy):
    """D_u f(x, y) = grad f(x, y) . u for unit vector u = (ux, uy)."""
    gx, gy = grad_exact(x, y)
    return gx * ux + gy * uy


# Pre-verified constants for P0 = (3, 2)
F_AT_P0 = f_exact(*P0)                               # 17
GRAD_AT_P0 = grad_exact(*P0)                         # (6, 8)
GRAD_NORM_AT_P0 = math.isqrt(int(grad_norm_sq_exact(*P0)))  # 10
U_STAR = (Fraction(3, 5), Fraction(4, 5))            # (0.6, 0.8) steepest ascent
U_EAST = (Fraction(1), Fraction(0))                  # (1, 0)
U_TILT = (Fraction(4, 5), Fraction(3, 5))            # (0.8, 0.6)
U_TANGENT = (Fraction(4, 5), Fraction(-3, 5))        # (0.8, -0.6) orthogonal to grad
U_DESCENT = (Fraction(-3, 5), Fraction(-4, 5))       # (-0.6, -0.8) steepest descent
