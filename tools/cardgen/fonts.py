"""Cross-platform monospace font lookup for the card generators.

The print pipeline was born on macOS and hard-coded /System font paths,
so every builder died on Linux/Windows. Fonts are resolved in this
order:

1. $IZ_FONT_BOLD / $IZ_FONT_MONO environment overrides
2. known paths per platform (macOS Courier/Menlo, Linux DejaVu/Liberation,
   Windows Courier New/Consolas)

Rendered metrics differ slightly per font; committed PDFs were built
with the macOS fonts. Any of these produce a correct, printable pack.
"""

from __future__ import annotations

import os
from pathlib import Path

from PIL import ImageFont

_BOLD_CANDIDATES = [
    "/System/Library/Fonts/Supplemental/Courier New Bold.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf",
    "/usr/share/fonts/truetype/liberation/LiberationMono-Bold.ttf",
    "/usr/share/fonts/TTF/DejaVuSansMono-Bold.ttf",
    "C:/Windows/Fonts/courbd.ttf",
]
_MONO_CANDIDATES = [
    "/System/Library/Fonts/Supplemental/Courier New.ttf",
    "/System/Library/Fonts/Menlo.ttc",
    "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",
    "/usr/share/fonts/truetype/liberation/LiberationMono-Regular.ttf",
    "/usr/share/fonts/TTF/DejaVuSansMono.ttf",
    "C:/Windows/Fonts/cour.ttf",
    "C:/Windows/Fonts/consola.ttf",
]


def _resolve(env_var: str, candidates: list[str], what: str) -> str:
    override = os.environ.get(env_var)
    if override:
        if Path(override).exists():
            return override
        raise SystemExit(f"{env_var}={override} does not exist")
    for candidate in candidates:
        if Path(candidate).exists():
            return candidate
    raise SystemExit(
        f"No {what} monospace font found. Install DejaVu Sans Mono "
        f"(fonts-dejavu-core) or set ${env_var} to a .ttf/.ttc path.\n"
        f"Tried: {', '.join(candidates)}"
    )


def bold_path() -> str:
    """Path to a bold monospace font."""
    return _resolve("IZ_FONT_BOLD", _BOLD_CANDIDATES, "bold")


def mono_path() -> str:
    """Path to a regular monospace font."""
    return _resolve("IZ_FONT_MONO", _MONO_CANDIDATES, "regular")


def load(which: str, size: int) -> ImageFont.FreeTypeFont:
    """Load the named font ("bold" or "mono") at a size."""
    return ImageFont.truetype(bold_path() if which == "bold" else mono_path(), size)
