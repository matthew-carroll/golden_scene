# GoldenScene Architecture

GoldenScene is a cross-platform family of golden screenshot libraries built on the [OpenGolden](https://opengolden.org) protocol.

## Architectural Principles

### 1. Cross-Platform API Parity

Whenever possible, **all platform APIs are expected to match**.

An engineer moving between Flutter, Swift, TypeScript, Kotlin, or other supported platforms should encounter the same mental model, vocabulary, and behavior everywhere:

- **Same scene types:** `SingleShot`, `Gallery`, `Timeline`, and `FailureScene`.
- **Same standard layouts:** `Row`, `Column`, `Grid`, `Magazine`, and `Timeline`.
- **Same comparison outcomes:** `pass`, `pixelMismatch`, `wrongSize`, `missingGolden`, and `missingCandidate`—always matching items by `id` and cropping strictly inside each item's OpenGolden `bounds` (never comparing borders, labels, or scene chrome).
- **Same 2×2 `FailureScene` layout:** Top-left **Golden**, top-right **Candidate**, bottom-left **Absolute Diff**, bottom-right **Relative Severity Diff**—written as a single PNG with `sceneType: "failure"` OpenGolden metadata.
- **Same extraction workflow:** Extracting individual PNGs from any scene using embedded OpenGolden `bounds`.
- **Idiomatic where platforms genuinely differ:** Language casing, async models, builder/DSL syntax, and test-runner hooks (`testWidgets`, Swift Testing `@Test`, Playwright `expect`, JUnit rules) follow each platform's conventions, while keeping names, concepts, and capabilities aligned.

### 2. Pure Native Per Ecosystem

Each ecosystem implements its own scene engine natively using idiomatic platform libraries, mirroring how `open_golden` ships zero-FFI native packages across languages:

- **No native-binary distribution friction.** Consumers install standard pub, SwiftPM, npm, or Maven packages without platform-specific prebuilt binaries, C ABI headers, WASM initialization quirks, or cross-compilation pipelines.
- **Idiomatic graphics & image stacks.** Each language uses the imaging primitives its ecosystem already relies on (`dart:ui` / `image` in Dart/Flutter, CoreGraphics on Apple platforms, pure-JS/TS PNG buffers in Node/browsers, BufferedImage/Skia on JVM/Kotlin, Pillow in Python, ImageSharp in .NET, `image` in Rust).
- **Verified parity via shared fixtures.** Implementations validate consistent bounds cropping, comparison counts, extraction, and OpenGolden metadata against the shared fixtures in [`conformance/`](conformance/README.md).

### 3. Clean Core vs. Adapter Split

Every ecosystem separates **UI-agnostic scene mechanics** from **renderer and test-runner integration**:

```mermaid
flowchart TB
    subgraph Adapters["Ecosystem Adapters (Capture + Test Runner)"]
        A1["Renderer / Capture Adapter<br/>(Flutter RepaintBoundary, SwiftUI/UIKit, Playwright, Paparazzi/Roborazzi/Skiko)"]
        A2["Test Runner Integration<br/>(flutter_test, Swift Testing/XCTest, Playwright/Vitest, JUnit)"]
    end

    subgraph Core["GoldenScene Core (UI-Agnostic, Pure Native)"]
        C1["Scene Builders & Layouts<br/>(SingleShot, Gallery, Timeline)"]
        C2["Canvas Compositor<br/>(Theme, Labels, Borders, Bounds Tracking)"]
        C3["Comparison Engine<br/>(Bounds Cropping, Pixel & Severity Diffs)"]
        C4["FailureScene Painter<br/>(2x2 Golden / Candidate / Diff / Severity)"]
        C5["Scene Extractor & Reporter<br/>(Extract Individual PNGs, Console Reports)"]
    end

    subgraph Protocol["OpenGolden Protocol Package"]
        P1["open_golden / open-golden / OpenGolden<br/>(Lossless PNG iTXt Metadata I/O & Validation)"]
    end

    A1 -->|"Captured RGBA / PNG items + Environment"| C1
    A2 -->|"Golden file lookup, update mode, assertions"| C3
    C1 --> C2
    C2 --> P1
    C3 --> C4
    C4 --> P1
    C5 --> P1
```

#### Core Responsibilities
The core layer in every language has **zero dependency on any UI framework or test runner**:

1. **Image abstraction:** Accept captured screenshots as raw RGBA pixel buffers or PNG bytes, each paired with an item `id`, optional display label, and per-item `Environment` metadata.
2. **Scene layout & compositing:** Arrange items using standard layouts (`SingleShot`, `Row`, `Column`, `Grid`, `Magazine`, `Timeline`), apply `GoldenSceneTheme` styling, and record exact integer pixel `bounds` (`x`, `y`, `width`, `height`) enclosing only the captured screenshot pixels.
3. **OpenGolden I/O:** Delegate all `"opengolden"` `iTXt` reading, writing, stripping, and validation to the official native `open_golden` package for that language. Never hand-roll PNG metadata chunk parsing.
4. **Independent per-item comparison:** Read an existing golden scene PNG (with plain-PNG fallback for single-shot migrations), crop each expected item via its OpenGolden `bounds`, and compare it against the corresponding candidate item by `id`.
5. **Failure scene generation:** Render a single diagnostic `FailureScene` PNG containing failing items as 2×2 composites (Golden, Candidate, Absolute Diff, Relative Severity Diff) and embed `sceneType: "failure"` OpenGolden metadata with pass/fail counts and pixel metrics.
6. **Scene extraction & reporting:** Extract individual PNGs from any OpenGolden scene using embedded `bounds`, and format concise terminal reports (`GoldenSceneReport`).

#### Adapter Responsibilities
Adapters are intentionally thin and separated cleanly from core logic so projects only pull in what they use:

1. **Capture:** Invoke an existing renderer (Flutter `RepaintBoundary`, SwiftUI `ImageRenderer`, Playwright `locator.screenshot()`, Paparazzi, Roborazzi, Compose Desktop Skia) to obtain pixel buffers or PNG bytes.
2. **Environment introspection:** Populate OpenGolden `Environment` fields automatically (`hostOs`, `simulatedPlatform`, `devicePixelRatio`, `colorScheme`, `locale`, browser/engine metadata, font scale / Dynamic Type).
3. **Test runner ergonomics:** Provide idiomatic assertions, golden file path conventions, update-goldens flags (`--update-goldens`, `UPDATE_GOLDENS=1`, `--update-snapshots`), and failure artifact output paths.

### 4. Strict Boundary With OpenGolden

`open_golden` and `golden_scene` have complementary, non-overlapping responsibilities:

| Responsibility | `open_golden` | `golden_scene` |
| --- | --- | --- |
| PNG `iTXt` chunk wire format & validation | Owns | Consumes |
| Protocol schema & coordinate system | Owns | Conforms to |
| Image decoding, compositing, cropping | Never | Owns |
| Scene layouts (`SingleShot`, `Gallery`, `Timeline`) | Never | Owns |
| Pixel comparison & severity diffing | Never | Owns |
| `FailureScene` 2×2 rendering | Never | Owns |
| Test runner & UI capture adapters | Never | Owns |

---

## Ecosystem Strategy

OpenGolden ships protocol packages across seven ecosystems, and each ecosystem in GoldenScene gets the package shape that best fits its UI and renderer landscape rather than forcing a single mold everywhere:

| Priority | Ecosystem | Recommended Shape | Rationale |
| --- | --- | --- | --- |
| **Tier 1** | **Flutter / Dart** | Full native package (`golden_scene` on pub.dev) | Single UI framework with built-in headless widget-test renderer, `RepaintBoundary` pixel extraction, and native 2D canvas. |
| **Tier 1** | **Swift** *(iOS / macOS)* | Full native toolkit (`GoldenScene` + `GoldenSceneUI` + optional `swift-snapshot-testing` bridge) | Consolidated UI frameworks (SwiftUI/UIKit/AppKit), native CoreGraphics capture, and severe 1-PNG-per-variant explosion today. |
| **Tier 1** | **TypeScript** *(Web)* | Runner-level packages (`@golden-scene/core`, `@golden-scene/playwright`, `@golden-scene/vitest`) | Web UI frameworks are fragmented, but capture has converged on Playwright and Vitest Browser Mode. One layer serves React, Vue, Svelte, Angular, etc. |
| **Tier 1** | **Kotlin** *(Android / CMP)* | Scene layer with pluggable adapters (`golden-scene-core`, `golden-scene-compose`, Paparazzi / Roborazzi / Skiko) | Avoid building a 4th Android renderer (LayoutLib/Robolectric maintenance across AGP versions is brutal); add scenes, per-item diffs, and failure scenes on top. |
| **Tier 2** | **Python** | Lightweight `pytest` plugin (`golden-scene` + `pytest-golden-scene`) | No single raster UI toolkit, but a real gap exists for Pillow images, Matplotlib figures, and Playwright Python (which lacks built-in `to_have_screenshot()`). |
| **Tier 2** | **C# / .NET** | `GoldenScene.Verify` extension (optional `GoldenScene.Avalonia`) | .NET UI splits across 5 incompatible rendering models (Avalonia, Blazor, MAUI, WPF, WinUI 3), while `Verify` is the shared snapshot backbone. |
| **Tier 2** | **Rust** | Framework-agnostic RGBA / `DynamicImage` scene crate (`golden-scene`) | Rust GUI is pre-1.0 and fragmented (`egui`, `iced`, `Masonry`, `Slint`, `GPUI`, `Dioxus`). Stay at the pixel-buffer level until standards solidify. |

### Key Non-Goals
- **No custom browser or Android layout engines.** Reuse Flutter's widget test renderer, Apple native renderers, Playwright, Vitest Browser Mode, Paparazzi, Roborazzi, and Skiko.
- **No React-only or Vue-only web packages.** Target Playwright and Vitest Browser Mode so every web framework works out of the box.
- **No monolithic .NET UI abstraction.** Extend `Verify` rather than maintaining five incompatible pixel extractors.
- **No pre-1.0 Rust GUI lock-in.**

---

## Package Naming & OpenGolden Identifiers

GoldenScene uses a unified **GoldenScene** brand across registries while following each ecosystem's casing and scoping conventions:

| Ecosystem | Registry | Primary Package (`0.0.1`) | Planned Adapter Packages | OpenGolden `generator.name` (`framework`) |
| --- | --- | --- | --- | --- |
| **Flutter / Dart** | pub.dev | `golden_scene` | — | `"golden-scene-flutter"` (`"flutter"`) |
| **Swift** | SwiftPM | `GoldenScene` | `GoldenSceneUI`, `GoldenSceneSnapshotTesting` | `"golden-scene-swift"` (`"swiftui"` / `"uikit"` / `"appkit"`) |
| **TypeScript** | npm | `golden-scene` | `@golden-scene/playwright`, `@golden-scene/vitest` | `"golden-scene-playwright"` (`"playwright"`), `"golden-scene-vitest"` (`"vitest-browser"`) |
| **Kotlin** | Maven Central (`org.opengolden`) | `golden-scene` | `golden-scene-compose`, `golden-scene-paparazzi`, `golden-scene-roborazzi`, `golden-scene-skiko` | `"golden-scene-kotlin"` (`"compose-paparazzi"` / `"compose-roborazzi"` / `"compose-skiko"`) |
| **Python** *(Tier 2)* | PyPI | `golden-scene` | `pytest-golden-scene` | `"golden-scene-python"` (`"pytest"` / `"playwright-python"` / `"matplotlib"`) |
| **.NET** *(Tier 2)* | NuGet | `GoldenScene` | `GoldenScene.Verify`, `GoldenScene.Avalonia` *(optional)* | `"golden-scene-dotnet"` (`"verify"` / `"avalonia"`) |
| **Rust** *(Tier 2)* | crates.io | `golden-scene` | — | `"golden-scene-rust"` *(caller-supplied or omitted)* |

`generator.version` should always be set to the publishing package's SemVer version string.

---

## Repository Structure

- `ARCHITECTURE.md` — This document (cross-cutting principles, ecosystem strategy, and package naming).
- `Package.swift` — Repo-root SwiftPM manifest exposing `GoldenScene` from `packages/swift/`.
- `conformance/` — Shared PNG fixtures and JSON expectations used to verify parity across native implementations.
- `packages/flutter/` — Flutter pub package (`golden_scene`).
- `packages/swift/` — SwiftPM package sources and tests (`GoldenScene`).
- `packages/typescript/` — TypeScript npm package (`golden-scene`).
- `packages/kotlin/` — Kotlin/JVM Maven Central package (`org.opengolden:golden-scene`).
- `packages/python/` — Python PyPI package (`golden-scene`).
- `packages/dotnet/` — .NET NuGet package (`GoldenScene`).
- `packages/rust/` — Rust crates.io package (`golden-scene`).

---

## Versioning & Releases

Each platform package is **versioned and released independently** using `<platform>-vX.Y.Z` tags (`flutter`, `swift`, `typescript`, `kotlin`, `python`, `dotnet`, `rust`).

Because SwiftPM ignores prefixed Git tags, pushing `swift-vX.Y.Z` triggers CI to validate Swift and automatically create a companion bare `X.Y.Z` tag on the same commit strictly for SwiftPM version resolution. Bare `X.Y.Z` tags are SwiftPM-only and never represent monorepo-wide versions.

See [`RELEASING.md`](RELEASING.md) for the full release workflow, manual dispatch instructions, and registry setup.
