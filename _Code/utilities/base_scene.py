"""Base Scene and ThreeDScene classes with audio-synced segment timing."""
from contextlib import contextmanager
from manim import Scene, ThreeDScene, ManimColor

from config import BG_COLOR, scene_plan


class _TimingMixin:
    """Shared segment timing logic synchronized to timing.json."""

    KEY = ""

    def _init_timing(self):
        self.camera.background_color = ManimColor(BG_COLOR)
        self._plan = scene_plan(self.KEY)
        self._next = 0
        self._seg_end = 0.0

    @contextmanager
    def segment(self, sid):
        seg = self._plan[self._next]
        assert seg["id"] == sid, f"{self.KEY}: expected '{seg['id']}', got '{sid}'"
        self._next += 1
        self._seg_end += seg["seconds"]
        yield seg["seconds"]
        left = self._seg_end - self.time
        if left < -0.12:
            raise RuntimeError(
                f"{self.KEY}/{sid}: animations overran {seg['seconds']:.2f}s slot by {-left:.2f}s"
            )
        if left > 1e-3:
            self.wait(left)

    def remaining(self):
        return max(0.0, self._seg_end - self.time)

    def hold(self, leave=0.0):
        rem = self.remaining() - leave
        if rem > 1e-3:
            self.wait(rem)

    def _check_all_segments_played(self):
        assert self._next == len(self._plan), (
            f"{self.KEY}: played {self._next}/{len(self._plan)} segments"
        )


class NarratedScene(_TimingMixin, Scene):
    """2D Manim Scene synchronized to narration segments."""

    def setup(self):
        super().setup()
        self._init_timing()

    def tear_down(self):
        self._check_all_segments_played()
        super().tear_down()


class NarratedThreeDScene(_TimingMixin, ThreeDScene):
    """3D Manim Scene synchronized to narration segments."""

    def setup(self):
        super().setup()
        self._init_timing()

    def tear_down(self):
        self._check_all_segments_played()
        super().tear_down()
