"""Project-wide settings: student identity, 3Blue1Brown palette, and timing plan."""
import json
from pathlib import Path

CODE_DIR = Path(__file__).resolve().parent
ROOT_DIR = CODE_DIR.parent

# ---- Identity (shown on Opening Frame and Closing Credits) -----------------
STUDENT_NAME = "Injora"
STUDENT_ID = "E25B070901"
COURSE = "Linear Algebra and Calculus (M3)"
TITLE = "The Gradient Vector"
SUBTITLE = "Why it points in the direction of steepest increase"
CONCEPT = "Gradient & Steepest Ascent (Multivariable Calculus)"
MUSIC_CREDIT = "No background music"

# ---- 3Blue1Brown Aesthetic Palette -----------------------------------------
BG_COLOR = "#000000"      # Classic 3b1b pure black canvas
PANEL_BG = "#0B111A"      # Subtle dark slate for callout cards
PANEL_BORDER = "#2B3A4E"

BLUE_SURFACE = "#29ABCA"  # BLUE_D: 3D surface & contour curves
BLUE_LIGHT = "#58C4DD"    # BLUE_C: highlighted curves / tangent plane
TEAL_X = "#5CD0B3"        # TEAL_C: x-axis partial derivative (df/dx)
GREEN_Y = "#83C167"       # GREEN_C: y-axis partial derivative (df/dy)
YELLOW_GRAD = "#F9E04C"   # Classic 3b1b yellow: the gradient vector & base point
ORANGE_DIR = "#FF862F"    # ORANGE: unit direction vector u & directional derivative
PURPLE_ANGLE = "#B189C6"  # PURPLE: angle theta & projection
RED_ALERT = "#FC6255"     # RED_C: zero / orthogonal / descent / highlights
INK = "#F2F4F8"           # Crisp off-white for equations and labels
MUTED = "#8A95A5"         # Axes, grid lines, subtle captions

SANS_FONT = "Avenir Next"

# ---- Narration timing ------------------------------------------------------
TIMING_PATH = CODE_DIR / "timing.json"


def load_timing():
    return json.loads(TIMING_PATH.read_text())


def scene_plan(key):
    """Return list of segment dicts for scene `key`."""
    data = load_timing()
    return next(s for s in data["scenes"] if s["key"] == key)["segments"]
