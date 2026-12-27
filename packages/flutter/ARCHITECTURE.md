# Flutter Architecture Blueprint (`packages/flutter`)

Flutter is a Tier 1 ecosystem in GoldenScene. Dart has a single UI framework (Flutter) with a built-in headless widget-test renderer, direct pixel extraction (`RepaintBoundary`), and a native 2D canvas, making it a natural fit for a complete, ergonomic golden scene package published as `golden_scene` on [pub.dev](https://pub.dev).

## Planned Package Layout

```text
packages/flutter/
├── pubspec.yaml                       # Pub package: golden_scene (added in Phase 1)
├── bin/
│   └── golden_scene.dart              # CLI entry point (extract, inspect)
├── lib/
│   ├── golden_scene.dart              # Public library barrel
│   └── src/
│       ├── core/                      # UI-agnostic Dart core: RGBA buffers, layouts, diffing, FailureScene, extraction, open_golden I/O
│       ├── flutter/                   # Flutter adapter: WidgetTester capture, RepaintBoundary, pixel alignment, matchers, themes
│       └── fonts/                     # Deterministic test font & icon loading helpers
└── test/
    ├── core/                          # Shared conformance suite + pure-Dart unit tests
    └── flutter/                       # Widget test capture, Gallery/Timeline, and failure scene tests
```

### Dependencies
- **`open_golden`** (pub.dev) — Lossless `"opengolden"` PNG `iTXt` reading, writing, stripping, and validation.
- **Flutter SDK (`flutter`, `flutter_test`)** — Widget rendering, offscreen surface sizing, `RepaintBoundary` capture, and `GoldenFileComparator` integration.
- **Image buffer codec** (`package:image` or `dart:ui` RGBA byte conversion) — Pixel-level cropping, comparison, severity scoring, and 2×2 failure scene painting.

## Rendering & Pixel Extraction Strategy

1. **Widget capture:**
   - Pump each scene item inside a controlled test viewport with explicit logical size, `devicePixelRatio`, `TargetPlatform`, `Brightness`, `TextScaler`, and `Locale`.
   - Extract physical RGBA pixels via `RenderRepaintBoundary.toImage(pixelRatio: ...)` ensuring pixel-aligned bounds.
2. **Scene compositing & FailureScene:**
   - Compose `SingleShot`, `Gallery`, and `Timeline` scenes with deterministic `GoldenSceneTheme` styling, recording exact integer pixel `bounds` enclosing strictly the captured item pixels.
   - Render 2×2 `FailureScene` composites (Golden, Candidate, Absolute Diff, Relative Severity Diff) and attach `sceneType: "failure"` OpenGolden metadata via `open_golden`.
3. **Font & asset determinism:**
   - Provide opt-in helpers to load bundled fonts and icon fonts before pumping tests so text renders consistently instead of falling back to Flutter's default Ahem box font.

## OpenGolden Metadata Mapping

Automatically populated by the Flutter adapter:
- `generator`: `{ name: "golden-scene-flutter", version: "<semver>", framework: "flutter" }`
- `environment.hostOs`: `"macos"` / `"linux"` / `"windows"` (from `Platform.operatingSystem`)
- `environment.simulatedPlatform`: `"ios"`, `"android"`, `"macos"`, `"windows"`, `"linux"`, `"fuchsia"` (from `TargetPlatform`)
- `environment.devicePixelRatio`: active test view `devicePixelRatio`
- `environment.colorScheme`: `"light"` / `"dark"` (from `Brightness`)
- `environment.locale`: active `Locale.toLanguageTag()`
- `extensions`: `textScaleFactor` / `TextScaler`, Flutter SDK channel/version, device preset name

## Test Runner Ergonomics

- **`flutter_test` integration:** Works cleanly inside `testWidgets(...)` and integrates with Flutter's `autoUpdateGoldenFiles` (`flutter test --update-goldens`).
- **CLI utility:** Exposes `golden_scene extract <scene.png>` (via `dart pub global activate golden_scene` or `dart run golden_scene`) to extract individual PNGs from any OpenGolden scene.

## Open Design Questions

1. **Single package vs. split pure-Dart core:** Ship a single `golden_scene` pub package (with internal `lib/src/core/` testable via `dart test` / `flutter test`) or split out a separate `golden_scene_core` pure-Dart package?
2. **Default golden path resolution:** Resolve golden paths relative to the test file directory (matching Flutter's default `matchesGoldenFile`) with optional directory override.
3. **Device chrome / fake screen helpers:** Decide which optional device-frame and status-bar/keyboard simulation helpers belong in v0.1 vs. later releases.
