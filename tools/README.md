# Build tools

Everything printable in this repo is generated from the markdown under
`cards/` and `docs/`. The generated files are committed on purpose:
people print them straight from GitHub.

Setup (any platform):

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r tools/requirements.txt pytest
```

Card rendering needs a monospace font. `tools/cardgen/fonts.py`
searches the usual macOS, Linux and Windows locations. Install DejaVu
Sans Mono on Linux (`fonts-dejavu-core`), or set `IZ_FONT_BOLD` and
`IZ_FONT_MONO` to font file paths.

Checks, run before committing card or docs changes:

```bash
python3 tools/check.py
python3 -m pytest tools/tests -q
```

Rebuilds:

```bash
python3 tools/build_bundles.py                 # downloads/*.html
python3 tools/cardgen/build_print_pack.py      # downloads/print-pack/*.pdf
python3 tools/cardgen/build_mats.py            # play mats
python3 tools/cardgen/build_tiles.py           # network zone tiles
python3 tools/cardgen/build_instructions.py    # print instructions
python3 tools/cardgen/build_site_images.py     # landing page previews
python3 tools/cardgen/build_hero.py            # hero banner (needs raw art)
python3 tools/cardgen/build_icons.py           # icon masks (needs raw icons)
```

The print-pack build fails if a card still overflows at minimum text
size, and regenerates `downloads/print-pack/trimmed-cards.md` listing
cards whose faces omit trailing sections.
