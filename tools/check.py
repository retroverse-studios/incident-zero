#!/usr/bin/env python3
"""Repository consistency checks for Incident Zero.

Catches the failures that used to pass silently: a card heading the
parser drops, a duplicated card ID, a stale card total, a card file no
generator reads, a deck source that moved, a broken internal link, or
a machine with no usable monospace font.

    python3 tools/check.py          # exits 1 listing every problem
"""

from __future__ import annotations

import collections
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlparse

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools/cardgen"))
sys.path.insert(0, str(ROOT / "tools"))

from extract import parse_file  # noqa: E402

problems: list[str] = []


def card_files() -> list[Path]:
    return [
        p
        for p in sorted((ROOT / "cards").rglob("*.md"))
        if p.name not in ("README.md", "CARD_REFERENCE.md")
        and not p.name.startswith("._")  # macOS AppleDouble sidecars on exFAT
        and "print-templates" not in p.parts
    ]


def check_cards() -> dict[str, list[str]]:
    seen: dict[str, list[str]] = collections.defaultdict(list)
    for md in card_files():
        for card in parse_file(md):
            if not card["is_card"]:
                continue
            seen[card["id"]].append(str(md.relative_to(ROOT)))
            if not card["fields"] and not card["sections"]:
                problems.append(f"empty card {card['id']} in {md.relative_to(ROOT)}")
            if not card["title"].strip():
                problems.append(f"card {card['id']} has no title")
            for label, _text in card["sections"]:
                # section labels render on one line; long ones run off the face
                if len(label) > 52:
                    problems.append(
                        f"card {card['id']} section label too long to print: {label!r}"
                    )
    for card_id, files in sorted(seen.items()):
        if len(files) > 1:
            problems.append(f"duplicate card ID {card_id}: {sorted(set(files))}")
    return seen


def check_reference_total(seen: dict[str, list[str]]) -> None:
    ref = (ROOT / "cards/CARD_REFERENCE.md").read_text(encoding="utf-8")
    m = re.search(r"\*\*Total: (\d+) cards\*\*", ref)
    if not m:
        problems.append("CARD_REFERENCE.md: no **Total: N cards** claim found")
    elif int(m.group(1)) != len(seen):
        problems.append(
            f"CARD_REFERENCE.md claims {m.group(1)} cards, parser finds {len(seen)} unique IDs"
        )


def check_generator_coverage() -> None:
    import build_bundles
    from build_print_pack import DECKS

    covered: set[str] = {src for deck in DECKS.values() for src, _t in deck["sources"]}
    for spec in build_bundles.MODULES.values():
        covered.update(spec["files"])
    covered.update(build_bundles.COMMON + build_bundles.TRACKERS + build_bundles.COMPLETE_EXTRAS)
    for rel in sorted(covered):
        if not (ROOT / rel).exists():
            problems.append(f"generator source missing on disk: {rel}")
    for md in card_files():
        rel = str(md.relative_to(ROOT))
        if rel not in covered:
            problems.append(f"card file read by no generator: {rel}")


def check_links() -> None:
    md_link = re.compile(r"\[[^\]]*\]\(([^)\s]+)(?:\s+'[^']*')?\)")
    html_link = re.compile(r"""(?:href|src)=["']([^"']+)["']""")
    for src in list(ROOT.rglob("*.md")) + list(ROOT.rglob("*.html")):
        if ".git" in src.parts or "downloads" in src.parts or src.name.startswith("._"):
            continue
        text = src.read_text(encoding="utf-8", errors="ignore")
        for link in md_link.findall(text) + html_link.findall(text):
            if link.startswith(("http://", "https://", "//", "mailto:", "#", "data:")):
                continue
            target = unquote(urlparse(link).path)
            if not target or target == "path/to/file.md":
                continue
            candidate = ROOT / target.lstrip("/") if target.startswith("/") else src.parent / target
            if not candidate.exists() and candidate.suffix == "":
                candidate = candidate.with_suffix(".md")
            if not candidate.exists():
                problems.append(f"broken link in {src.relative_to(ROOT)}: {link}")


def check_fonts() -> None:
    from fonts import bold_path, mono_path

    for resolver in (bold_path, mono_path):
        try:
            resolver()
        except SystemExit as exc:
            problems.append(str(exc))


def main() -> int:
    seen = check_cards()
    check_reference_total(seen)
    check_generator_coverage()
    check_links()
    check_fonts()
    if problems:
        print(f"{len(problems)} problem(s):")
        for problem in problems:
            print(f"  - {problem}")
        return 1
    print(f"ok: {len(seen)} unique cards, links, generator coverage, fonts")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
