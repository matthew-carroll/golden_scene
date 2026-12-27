# Conformance Fixtures

This directory will house shared binary PNG fixtures and JSON expectations used to verify behavioral parity across every native GoldenScene core implementation (Flutter/Dart, Swift, TypeScript, Kotlin, and future Tier 2 packages).

## What Fixtures Verify

- **Bounds & OpenGolden integrity:** Cropping every entry from a composed scene PNG using its embedded OpenGolden `bounds` reproduces pixel-identical RGBA buffers, and every generated scene passes OpenGolden validation.
- **Comparison parity:** Given a golden scene PNG and candidate inputs, every implementation reports identical item classifications (`pass`, `pixelMismatch`, `wrongSize`, `missingGolden`, `missingCandidate`) and exact pixel mismatch counts.
- **Plain-PNG fallback:** Comparing a `SingleShot` candidate against a plain PNG without an `"opengolden"` chunk works cleanly without pre-migration.
- **Failure scene validity:** Generated failure PNGs pass OpenGolden validation with `sceneType: "failure"` and record every failing item and metric.
- **Extraction parity:** Extracting items from a multi-item scene produces pixel-exact matches against ground-truth PNGs.

> Comparisons verify decoded RGBA pixels inside OpenGolden `bounds` and parsed metadata—not raw PNG compression bytes or OS-specific label font rendering.

## Planned Layout

- `inputs/` — Deterministic synthetic PNG tiles (solid colors, gradients, transparency, 1-pixel regressions, resized variants) used to assemble scenes without OS font variance.
- `scenes/` — Pre-built golden scene PNGs with embedded OpenGolden metadata (`single_shot.png`, `gallery_3_items.png`, `plain_legacy.png`).
- `cases/` — JSON test case manifests listing golden scene, candidate inputs, tolerances, and expected comparison outcomes.
- `expected_extracted/` — Ground-truth cropped item PNGs for extraction verification.

> **Status:** Blueprint placeholder. Fixture generator and binary `.png` assets will be added when the first core engine is implemented.
