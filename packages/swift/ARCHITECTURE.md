# Swift Architecture Blueprint (`packages/swift`)

Swift is Priority #1 in Tier 1 because Apple platforms (SwiftUI, UIKit, AppKit) have consolidated UI frameworks, first-party graphics/image primitives, and acute single-PNG explosion across traits.

## Planned Package & Target Layout

Because SwiftPM discovers `Package.swift` at the repository root (matching `open_golden`'s pattern), the root `Package.swift` exposes SwiftPM products backed by paths inside `packages/swift/`. Releases are triggered via `swift-vX.Y.Z` tags, and CI automatically creates a companion bare `X.Y.Z` tag on the same commit for SwiftPM resolution (see [`RELEASING.md`](../../RELEASING.md)):

```text
Package.swift                          # Repo-root SwiftPM manifest (added in Phase 1)
packages/swift/
├── Sources/
│   ├── GoldenScene/                   # Core: RGBA/CGImage, layouts, diffing, FailureScene, OpenGolden I/O
│   ├── GoldenSceneUI/                 # SwiftUI, UIKit, AppKit capture, trait presets, #Preview, Swift Testing & XCTest
│   └── GoldenSceneSnapshotTesting/    # Optional pointfreeco/swift-snapshot-testing bridge
└── Tests/
    ├── GoldenSceneTests/              # Conformance suite + unit tests
    └── GoldenSceneUITests/            # Apple platform rendering & assertion tests
```

### Dependencies
- **`GoldenScene` (Core):** Depends only on [`OpenGolden`](https://github.com/matthew-carroll/open_golden) and system frameworks (`CoreGraphics`, `ImageIO`, `CoreText`, `Foundation`).
- **`GoldenSceneUI`:** Depends on `GoldenScene` plus conditional Apple UI frameworks (`SwiftUI`, `UIKit` on iOS/tvOS/visionOS, `AppKit` on macOS) and `Testing` / `XCTest`.
- **`GoldenSceneSnapshotTesting`:** Optional separate product so users who do not use `swift-snapshot-testing` never pull it into their dependency graph.

## Rendering & Pixel Extraction Strategy

1. **SwiftUI:**
   - Primary offscreen renderer: `UIHostingController` (iOS/iPadOS) and `NSHostingView` (macOS) for accurate layout, safe areas, trait collections, Dynamic Type, and UIKit/AppKit interop.
   - Lightweight alternative: `ImageRenderer` for pure SwiftUI views where hosting-view overhead isn't needed.
2. **UIKit / AppKit:**
   - `UIGraphicsImageRenderer` / `layer.render(in:)` on iOS; `NSBitmapImageRep` / `bitmapImageRepForCachingDisplay(in:)` on macOS.
3. **Scene Compositing & Failure Scenes (`GoldenScene` core):**
   - `CGContext` (sRGB, 8-bit premultiplied RGBA) for deterministic scene backgrounds, borders, CoreText labels, item blitting, and 2×2 failure composites.
   - `CGImageDestination` (`UTType.png`) for PNG encoding, followed immediately by `OpenGolden.write(...)` to attach the `"opengolden"` `iTXt` chunk losslessly.

## OpenGolden Metadata Mapping

Automatically populated by `GoldenSceneUI`:
- `generator`: `{ name: "golden-scene-swift", version: "<semver>", framework: "swiftui" | "uikit" | "appkit" }`
- `environment.hostOs`: `"macos"` (or detected host OS)
- `environment.simulatedPlatform`: `"ios"`, `"ipados"`, `"macos"`, `"watchos"`, `"tvos"`, `"visionos"`
- `environment.devicePixelRatio`: display scale (`1.0`, `2.0`, `3.0`)
- `environment.colorScheme`: `"light"` / `"dark"`
- `environment.locale`: active `Locale.identifier`
- `extensions`: Dynamic Type category, device preset name, simulator runtime / Xcode version

## Test Runner Ergonomics

- **Swift Testing (`@Test`):** First-class async APIs using `#filePath`, `#line`, and `Issue.record(...)` with failure scene file attachments (`Attachment`).
- **`XCTest`:** Companion assertion helpers calling `XCTFail(...)` and attaching failure scenes via `XCTAttachment`.
- **Update mode:** Controlled via environment variable (`GOLDEN_SCENE_UPDATE=1` or `UPDATE_GOLDENS=1`) and optional per-test/suite trait (`withGoldenRecording(true)`).
- **`#Preview` discovery:** Phase 1 follow-up integrating Swift preview discovery so existing `#Preview` blocks can be grouped into `Gallery` scenes with minimal boilerplate.

## Open Design Questions

1. **Linux Swift support for `GoldenScene` core:** Should `GoldenScene` core abstract its pixel buffer/PNG codec so pure-data conformance tests can also run on Linux (without CoreGraphics), or target Apple platforms (`macOS 14+`, `iOS 17+`) exclusively in v0.1?
2. **Exact trait preset API:** How should device/screen frame presets balance cross-platform GoldenScene ergonomics with native Apple trait collections?
3. **Default golden directory resolution:** Colocated `__Goldens__/` sibling folder next to the test file (Swift convention) vs. configurable package-relative root.
