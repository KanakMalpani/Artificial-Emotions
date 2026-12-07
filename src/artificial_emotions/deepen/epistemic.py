"""Per-emotion deepening specs for all 22 Epistemic emotions."""

from __future__ import annotations

from artificial_emotions.deepen.base import EmotionSpec
from artificial_emotions.deepen.epistemic_part1 import EPISTEMIC_PART1_SPECS
from artificial_emotions.deepen.epistemic_part2 import EPISTEMIC_PART2_SPECS

__all__ = ["EPISTEMIC_SPECS"]

EPISTEMIC_SPECS: dict[str, EmotionSpec] = {
    **EPISTEMIC_PART1_SPECS,
    **EPISTEMIC_PART2_SPECS,
}

if len(EPISTEMIC_SPECS) != 22:  # pragma: no cover — structural invariant guard
    raise RuntimeError(f"Expected 22 epistemic specs, got {len(EPISTEMIC_SPECS)}")
