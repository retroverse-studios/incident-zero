"""Parser tests for the two card markdown formats."""

import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "cardgen"))
from extract import parse_file  # noqa: E402

BOX = """#### Card T-99: Test Threat
```
┌─────────────────────────────────────┐
│ THREAT CARD                         │
├─────────────────────────────────────┤
│ TEST THREAT                         │
├─────────────────────────────────────┤
│ Step:    INITIAL COMPROMISE         │
│ Vector:  MALWARE                    │
├─────────────────────────────────────┤
│ DESCRIPTION:                        │
│ A test threat does test things.     │
└─────────────────────────────────────┘
```
"""

FIELD = """### D-99: Test Defense
**Tier:** BASIC (10 Budget)
**Vector:** MALWARE

**Description:**
Stops test threats dead.

**Effect:** Blocks the test vector entirely.
"""


def write(tmp_path: Path, text: str) -> Path:
    p = tmp_path / "cards.md"
    p.write_text(text, encoding="utf-8")
    return p


def test_box_format(tmp_path: Path) -> None:
    (card,) = parse_file(write(tmp_path, BOX))
    assert card["id"] == "T-99"
    assert card["title"] == "Test Threat"
    assert card["card_type"] == "Threat Card"
    assert card["is_card"]
    assert card["fields"]["Vector"] == "MALWARE"
    assert any("test things" in text for _label, text in card["sections"])


def test_field_format(tmp_path: Path) -> None:
    (card,) = parse_file(write(tmp_path, FIELD), "Defense Card")
    assert card["id"] == "D-99"
    assert card["card_type"] == "Defense Card"
    assert card["fields"]["Vector"] == "MALWARE"
    assert any("Stops test threats" in text for _label, text in card["sections"])


def test_print_stop_marker_keeps_rest_out_of_face(tmp_path: Path) -> None:
    text = FIELD + "\n<!-- print:stop -->\n\n**Deep Detail:**\nLong rules-only text.\n"
    (card,) = parse_file(write(tmp_path, text), "Defense Card")
    labels = [label for label, _text in card["sections"]]
    assert "Deep Detail" not in labels
    assert card["fields"]["Vector"] == "MALWARE"


def test_heading_without_body_is_a_cross_reference(tmp_path: Path) -> None:
    text = "### PT-01: Some Cross Reference (DC 12)\n- **Counters:** D-01\n"
    (card,) = parse_file(write(tmp_path, text))
    assert not card["is_card"]


def test_extract_cli_survives_cardless_file(tmp_path: Path) -> None:
    empty = write(tmp_path, "# Notes\n\nNo cards here.\n")
    script = Path(__file__).resolve().parent.parent / "cardgen" / "extract.py"
    result = subprocess.run(
        [sys.executable, str(script), str(empty)],
        capture_output=True, text=True, timeout=30,
    )
    assert result.returncode == 0
    assert "0 cards" in result.stdout
