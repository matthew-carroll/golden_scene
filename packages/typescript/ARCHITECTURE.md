# TypeScript Architecture Blueprint (`packages/typescript`)

TypeScript is Priority #2 in Tier 1. Instead of building separate React, Vue, or Svelte snapshot packages, GoldenScene targets the two converged browser test runners: **Playwright** and **Vitest Browser Mode**.

## Planned Workspace Layout

```text
packages/typescript/
├── package.json                       # Workspace root (added in Phase 1)
└── packages/
    ├── core/                          # @golden-scene/core
    │   ├── src/                       # PNG codec, layouts, compositor, diffing, FailureScene, extractor, CLI
    │   └── test/                      # Conformance suite + unit tests
    ├── playwright/                    # @golden-scene/playwright
    │   ├── src/                       # Fixtures, Gallery/Timeline builders, expect matcher, reporter hook
    │   └── test/                      # End-to-end Playwright capture & failure scene tests
    └── vitest/                        # @golden-scene/vitest
        ├── src/                       # Vitest Browser Mode matcher & scene builders
        └── test/                      # Vitest browser integration tests
```

## Imaging & Compositing Strategy (`@golden-scene/core`)

A core design goal is avoiding heavy native Node addons (`sharp`, `node-canvas`) that break across Node versions, Alpine/musl containers, and CI environments:

- **PNG decoding & encoding:** Pure-JS/TS PNG codec (e.g., lightweight `pngjs` / `fast-png` or minimal `node:zlib`-backed RGBA PNG codec) operating on `Uint8Array` RGBA buffers.
- **Metadata I/O:** Delegates all `"opengolden"` `iTXt` chunk operations to the official [`open-golden`](https://www.npmjs.com/package/open-golden) npm package.
- **Scene chrome & labels:** Keep `@golden-scene/core` zero-native-addon by rendering scene titles and item labels with an embedded lightweight bitmap/vector font renderer (or optional pluggable text rasterizer), ensuring deterministic output on Linux, macOS, and Windows CI without system font dependencies.
- **CLI utility:** Ship a `golden-scene` bin entry point in `@golden-scene/core` supporting `golden-scene extract <scene.png>` and `golden-scene inspect <scene.png>`.

## Adapter Design

### `@golden-scene/playwright`
- **Capture:** Uses `page.screenshot({ type: "png", animations: "disabled" })` and `locator.screenshot({ type: "png", animations: "disabled" })` as pixel extractors.
- **Matrix helpers:** Supports toggling `page.emulateMedia({ colorScheme, reducedMotion })`, `page.setViewportSize(...)`, and browser contexts for locale/DPR variants inside a single `Gallery`.
- **Timeline helper:** Records sequential screenshots interleaved with arbitrary user interactions (`click`, `fill`, `press`, `hover`) and auto-labels steps.
- **Assertions & update flow:** Respects Playwright's native `--update-snapshots` (`testInfo.config.updateSnapshots`), writes failure scenes into `testInfo.outputPath(...)`, and attaches the single failure scene PNG via `testInfo.attach(...)` so it renders directly inside Playwright's HTML report.

### `@golden-scene/vitest`
- **Capture:** Targets Vitest 4 Browser Mode's Playwright provider (`page.screenshot()` / element capture), running `@golden-scene/core` compositing and diffing on the Node runner side (via Vitest browser commands) so filesystem golden reads/writes stay clean and synchronous with Vitest's `-u` / `--update` snapshot workflow.

## OpenGolden Metadata Mapping

Automatically populated by `@golden-scene/playwright` and `@golden-scene/vitest`:
- `generator`: `{ name: "golden-scene-playwright" | "golden-scene-vitest", version: "<semver>", framework: "playwright" | "vitest-browser" }`
- `environment.hostOs`: `"macos"` / `"linux"` / `"windows"` (from `process.platform`)
- `environment.devicePixelRatio`: active context `deviceScaleFactor`
- `environment.colorScheme`: `"light"` / `"dark"` (from emulated media)
- `environment.locale`: active browser context locale
- `extensions`: browser engine (`chromium`, `firefox`, `webkit`), browser version, viewport dimensions, headless flag

## Open Design Questions

1. **Zero-dependency PNG codec vs. small pure-JS dep:** Implement a small `node:zlib`-based RGBA PNG decoder/encoder directly inside `@golden-scene/core` (zero runtime deps beyond `open-golden`) vs. depending on a battle-tested pure-JS PNG package like `fast-png`?
2. **Label typography:** Ship a compact embedded bitmap font (tiny, 100% deterministic everywhere) vs. lightweight OpenType rasterizer for crisp retina labels?
3. **Storybook helper:** Decide whether Storybook story-matrix helpers belong in `@golden-scene/playwright` or a separate optional package later.
