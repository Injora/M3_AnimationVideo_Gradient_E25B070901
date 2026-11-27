"""Manim entry point for all six scenes of the Gradient animation video."""
from scenes import (
    s1_hook,
    s2_concept,
    s3_intuition,
    s4_worked_example,
    s5_interpretation,
    s6_summary,
)


class Scene1Hook(s1_hook.Scene1Hook):
    pass


class Scene2Concept(s2_concept.Scene2Concept):
    pass


class Scene3Intuition(s3_intuition.Scene3Intuition):
    pass


class Scene4WorkedExample(s4_worked_example.Scene4WorkedExample):
    pass


class Scene5Interpretation(s5_interpretation.Scene5Interpretation):
    pass


class Scene6Summary(s6_summary.Scene6Summary):
    pass
