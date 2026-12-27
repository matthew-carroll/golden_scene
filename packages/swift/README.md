<div align="center">
  <h1>GoldenScene for Swift</h1>

  <p>Multi-screenshot golden scenes and failure triage for SwiftUI, UIKit, and AppKit.</p>

  <p>
    <a href="ARCHITECTURE.md">Swift Architecture</a> ·
    <a href="https://github.com/matthew-carroll/golden_scene/blob/main/ARCHITECTURE.md">Core Architecture</a>
  </p>
</div>

> **Status:** Early placeholder release (`0.0.1`) establishing the `GoldenScene` SwiftPM package.

## Why GoldenScene for Swift?

Apple UI teams testing light mode, dark mode, Dynamic Type sizes, right-to-left layouts, and multiple device widths end up with an explosion of individual snapshot PNGs. Hand-rolled `VStack`/`HStack` contact sheets reduce file count, but you lose independent per-variant diffing and structured environment metadata.

**GoldenScene for Swift** brings multi-screenshot golden scenes and structured failure triage to Apple platforms, powered by [OpenGolden](https://opengolden.org):

- **Multiple variants in one PNG** using `SingleShot`, `Gallery`, and state `Timeline` builders.
- **Native capture** across SwiftUI (`ImageRenderer` / hosting views), UIKit (`UIGraphicsImageRenderer`), and AppKit (`NSBitmapImageRep`).
- **Swift Testing & XCTest** support with single-file 2×2 failure scenes and automatic environment metadata (`hostOs`, `simulatedPlatform`, `colorScheme`, Dynamic Type, scale).
- **Optional `swift-snapshot-testing` bridge** so teams already using `pointfreeco/swift-snapshot-testing` can adopt GoldenScene incrementally.

## Planned SwiftPM Targets

| Target | Responsibility |
| --- | --- |
| `GoldenScene` | Pure-native core (CoreGraphics/ImageIO compositing, layouts, pixel & severity diffing, 2×2 `FailureScene`, extraction, `OpenGolden` metadata I/O). |
| `GoldenSceneUI` | SwiftUI, UIKit, and AppKit capture adapters, `#Preview` helpers, device/trait presets, and Swift Testing (`@Test`) + `XCTest` assertions. |
| `GoldenSceneSnapshotTesting` | Optional adapter bridging GoldenScene scenes with `pointfreeco/swift-snapshot-testing`. |

## Conceptual API Preview

```swift
// Blueprint illustration — API subject to refinement during Phase 1.
@Test
func loginScreenGallery() async throws {
    try await Gallery("Login Screen")
        .layout(.row(spacing: 32))
        .item("light_default", traits: .iPhone16Pro(colorScheme: .light)) {
            LoginView()
        }
        .item("dark_default", traits: .iPhone16Pro(colorScheme: .dark)) {
            LoginView()
        }
        .item("accessibility_xxl", traits: .iPhone16Pro(dynamicType: .accessibility3)) {
            LoginView()
        }
        .matchGolden(named: "login_screen_gallery")
}
```

See [ARCHITECTURE.md](ARCHITECTURE.md) for the planned module layout, SwiftPM root manifest strategy, capture internals, and open design questions.
