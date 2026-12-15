"""Verify PEP 561 py.typed marker ships with the installed package."""

from __future__ import annotations

from pathlib import Path

import artificial_emotions


def test_py_typed_marker_is_present() -> None:
    marker = Path(artificial_emotions.__file__).resolve().parent / "py.typed"
    assert marker.is_file()
