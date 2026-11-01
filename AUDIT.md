# Incident Zero: full audit

Date: 2026-10-31. Scope: card data (271 printed cards, 247 unique IDs),
the Python print pipeline in `tools/` (bundles, cardgen), the landing
page, the Docsify documentation site, generated downloads, and repo
hygiene. This is a content project; "logic" here means the generation
pipeline and data consistency, and "unwired UI" means broken site paths.

## Baseline (verified by running)

- Bundle rebuild in a scratch copy: all 7 `downloads/*.html` files
  regenerate byte-identical. Print-pack rebuild: same card counts and
  page counts; PDFs differ only in metadata bytes. Generated files are
  not stale, and both generators are deterministic.
- Local link check over markdown + HTML (excluding downloads): 257
  local links, 3 "broken", all `path/to/file.md` examples inside
  `docs/DOCSIFY_SETUP.md`. Effectively clean.
- Card reference audit: `CARD_REFERENCE.md` claims 247 cards; the
  parser finds exactly 247 unique IDs. Rulebook ID references resolve
  (apparent misses are template examples, `SHA-256`, and the
  `FRAMEWORK-CIS-01` long-form IDs).
- The live docs site is broken (H1, verified with curl).

## HIGH

### H1. Docsify documentation does not load on the custom domain

`docs.html` sets `basePath: '/incident-zero/'`. The site now serves from
the root of `incidentzero.retroverse.studio` (see `CNAME`), so Docsify
fetches `/incident-zero/README.md` and `/incident-zero/_sidebar.md` and
gets 404 for both (verified live; the same files at the root return
200). Every "rules" link on the landing page points into `docs.html`,
so the main documentation path from the published site is a dead end.
Fix: drop `basePath` (or compute it), then re-check hash routing.

### H2. Nobody but this Mac can rebuild the print pack

- Font paths are hard-coded to macOS system fonts in three places:
  `tools/cardgen/render.py` (`_FONT_DIRS`), `build_mats.py` and
  `build_hero.py` (`BOLD`/`MONO`). `build_tiles.py` and
  `build_instructions.py` import those constants, so they inherit the
  crash. On Linux or Windows every cardgen script dies in
  `ImageFont.truetype`.
- Dependencies are declared nowhere. There is no `requirements.txt` or
  `pyproject.toml` for `Pillow` and `markdown`.
- There is no CI (`.github/` does not exist) and no test or check
  script. A card heading in a new format is silently dropped from the
  print decks. The only signals are stdout notes during a manual build.

Together: the print pipeline has a bus factor of one laptop.

## MEDIUM

### M1. The shared defense deck is authored twice and renders differently

D-01 to D-24 exist in both
`cards/hardening/core-deck/defense-cards.md` (field format) and
`cards/incident-response/core-deck/threat-defense-cards.md` (box
format). Titles match, bodies have drifted in structure: hardening
carries `Vector` and `Used Against` fields; the IR copies call it
`Countermeasure` and put Effect in a section instead of a field.
`CARD_REFERENCE.md` calls this the "Shared Defense Deck", but nothing
checks the copies against each other, and the two printed PDFs
(hardening-core, ir-core) already show different faces for the same
card. Any future edit to one copy silently forks the other.

### M2. Twenty-seven printed cards lose text, reported only on stdout

A full print-pack rebuild logs 27 `trimmed to fit` notes (all five
stakeholder cards, all eight disaster-recovery scenarios, cloud and
legacy sets, others). `render_face` drops trailing sections until the
card fits. The face does print "▸ CONTINUED IN MODULE RULES", so it is
not silent on paper, but there is no list of affected cards anywhere
durable, and nothing fails when a card at minimum size still overflows
(just a stdout `WARNING`). Scenario cards that lose their later
sections may be missing resolution text at the table.

### M3. CDN dependencies unpinned and unchecksummed

`docs.html` loads four Docsify scripts plus CSS from
`//cdn.jsdelivr.net/npm/docsify/...` with no version pin (the URL
serves latest), protocol-relative, no SRI. A jsdelivr or package
compromise is a direct script injection into the docs site. Docsify 4
to 5 breaking changes would also arrive unannounced. Pin exact
versions with SRI, or vendor the files (the repo already ships
everything else).

### M4. Privacy claim contradicts the landing page

The footer of `index.html` says "No servers, no accounts, no
telemetry". The page loads Google Fonts (Press Start 2P, VT323),
which sends every visitor's IP to Google. The claim is about the game,
but it sits on the page making the request. Self-host the two fonts or
adjust the line.

## LOW

- `tools/cardgen/extract.py` as a CLI crashes with `IndexError` on a
  file with no cards (`cards[0]`). `build_print_pack.py` raises a raw
  `KeyError` traceback for a mistyped deck name. `render.py` reads
  `lines[-1]` for field values, which would crash on an empty value
  that wraps to nothing.
- `assets/art/illustrations/inv-attribution.png` is never used. The
  THREAT-01 attribution card gets the generic type illustration because
  `ILL_BY_ID_PREFIX` has no `THREAT` entry.
- Landing images total about 1.7 MB (hero 1.0 MB, components fan
  0.6 MB) with no `loading="lazy"` on below-fold images. Width/height
  attributes are present, so layout shift is handled.
- Sidecar `*.png.json` files next to 50+ art assets contain generation
  prompts and model names. Nothing sensitive spotted (the hero prompt
  is style direction), but they are published to the site as-is. Worth
  a glance before assuming all 50 are shareable.
- Root clutter: `FUTURE_WORK.md` (37 KB) and `SESSION_SUMMARY.md`
  (16 KB) sit beside `README.md`; `docs/DOCSIFY_STATUS.md` claims
  `index.html` is the Docsify entry point, which stopped being true
  when the landing page replaced it. A status index like the one added
  to glomph-maze would keep a reader oriented.
- `.claude/settings.local.json` exists locally and is ignored via
  global gitignore, not the repo's. One machine-local setting away
  from being committed by accident. Add `.claude/` to `.gitignore`.
- `docs.html` still uses the pre-rebrand purple Docsify theme, so the
  docs look nothing like the landing page. Cosmetic, but it is the
  page every rule link lands on.

## Checked and found sound

- Generated downloads are current and reproducible (baseline above).
- No card file is missing from a print deck; every deck source exists;
  every deck has its PDF; cross-reference headings (PT-01 to PT-08 in
  advanced-defenses) are correctly detected and skipped at print time
  while the bundles keep them as rules text.
- No empty cards (every parsed card has fields or sections).
- Icon and illustration wiring is otherwise complete: every referenced
  asset exists, and only the one unused illustration above.
- Bundles contain no `<img>` or `<script>` surprises; markdown image
  links do not exist in the sources, so the bundles really are
  self-contained.
- `fopen`-style path handling in the builders is all repo-relative via
  `Path(__file__).resolve().parents[2]`; no user input reaches a path
  or shell. Generator security surface is minimal; the site is the
  exposure (M3, M4).

---

## Resolution (same day; decisions: single-source defense deck, full scope)

- H1 fixed. `basePath` removed from `docs.html`; the site is served
  from the domain root, so Docsify now finds `README.md` and
  `_sidebar.md`. Local serve check returns 200 for the landing page,
  `docs.html`, both markdown entry files and every vendored asset.
- H2 fixed. New `tools/cardgen/fonts.py` resolves monospace fonts on
  macOS, Linux and Windows (plus `IZ_FONT_BOLD`/`IZ_FONT_MONO`
  overrides). `tools/requirements.txt` declares Pillow and Markdown.
  `tools/check.py` validates cards, duplicate IDs, the
  CARD_REFERENCE total, generator coverage, internal links and font
  availability. `tools/tests/` holds parser tests. New CI workflow
  runs all of it plus a bundle-freshness diff and a one-deck print
  build. Verified in a `python:3.12` container with fonts-dejavu-core:
  check, tests and `ir-core` build all pass.
- M1 fixed by decision. The hardening file is the single canonical
  source for D-01 to D-24 (it carries Vector and Used Against). The
  IR file keeps its threats and now points at the canonical deck.
  Both print decks and both module bundles build defenses from it.
  References in `core-rules.md`, `CARD_REFERENCE.md`,
  `cards/README.md`, the root README and `_sidebar.md` updated.
  `build_site_images.py` had indexed D-01 positionally in the old
  combined file; it now looks cards up by ID.
- M2 first recorded, then fixed. Trimming was recorded in
  `downloads/print-pack/trimmed-cards.md` (28 cards). Cards that still
  overflow at minimum size fail the build instead of warning. Then,
  by decision, all 28 were rewritten: each got a focused face version
  (every DC, cost, timer and modifier kept, verified by comparing
  number tokens against the originals) and a `<!-- print:stop -->`
  marker with the full original text preserved below it for bundles
  and docs. The report now reads "None. Every card fits its face."
  The parser honours the marker (`extract._parse_fields`), with a
  regression test, and `check.py` also flags section labels too long
  to print on one line.
- M3 fixed by vendoring. Docsify 4.13.1 and its plugins live in
  `assets/vendor/docsify/`. The old copy plugin URL
  (`docsify-copy-to-clipboard`) returned 404; it never worked. The
  real package is `docsify-copy-code`; version 3 is vendored.
- M4 fixed. Press Start 2P and VT323 are self-hosted from
  `assets/fonts/` with their OFL licences. The landing page makes no
  third-party requests now.
- Low items: `extract.py` CLI no longer crashes on cardless files;
  unknown deck names get a readable error; empty field values can no
  longer crash the renderer; `inv-attribution.png` is wired to the
  THREAT-01 attribution card; below-fold landing images lazy-load;
  `.claude/` is gitignored; `docs/STATUS.md` indexes current versus
  historical documents and `DOCSIFY_STATUS.md` is marked superseded;
  the docs theme now uses the landing palette instead of the stock
  purple. The 55 art sidecar JSON files were reviewed: keys are only
  prompt, provider, model and size.
- Regenerated: all 7 bundles, all 12 print decks, play mats, zone
  tiles, print instructions and the three site preview images.
  `docs/rules/core-rules.md` is in every bundle, so its one-line link
  fix touched all of them. Card counts are unchanged (ir-core still
  36 cards, 8 pages).
- Not verified: Docsify rendering and the new docs theme in a real
  browser. The serve check proves every file resolves. The visual
  result still needs eyes.
