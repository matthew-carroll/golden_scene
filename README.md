<div align="center">
  <h1>GoldenScene</h1>

  <p>Cross-platform golden test scene renderer</p>

  <p>
    <a href="ARCHITECTURE.md">Architecture</a> ·
    <a href="packages/README.md">Packages</a>
  </p>
</div>

## Why Golden Tests?

In the AI agentic world, golden tests are more valuable than ever.

Golden tests take screenshots of your app to make sure AI agents don't accidentally delete the password field from your login screen, break dark mode, or replace your English labels with French. That safety net has always helped human developers, too, but in the age of AI it's mandatory.

## Why GoldenScene?

Every platform already has screenshot test tools, and almost all of them share the same problems:

- Different tools and APIs on every platform, in a world where teams use AI to ship on every platform.
- One screenshot per PNG file, which turns a few screens and states into hundreds of files and makes pull request reviews a mess.
- Bare-bones failure output (scattered `-expected`, `-actual`, and `-diff` files) that leaves developers hunting for tiny pixel changes across dozens of images.
- No record inside the PNG of which OS, browser, or simulated platform actually painted the screenshot.

**GoldenScene** solves this on top of the [OpenGolden](https://opengolden.org) protocol, bringing the workflow pioneered by [`flutter_test_goldens`](https://github.com/Flutter-Bounty-Hunters/flutter_test_goldens) to other platforms:

- **Multiple goldens in one PNG.** Pack related states, themes, locales, or interaction steps into a single golden scene, while still diffing every screenshot independently by its exact bounds.
- **Single-file failure scenes.** When a test fails, GoldenScene renders one diagnostic PNG with the expected golden, the new candidate, an absolute pixel diff, and a severity-weighted diff side by side.
- **Matching APIs across platforms.** Whenever possible, every platform package shares the same concepts, names, and workflows so teams don't relearn golden testing for each stack.
- **Plugs into your renderer.** GoldenScene works with the rendering tools each ecosystem already trusts (SwiftUI/UIKit/AppKit, Playwright, Vitest Browser Mode, Paparazzi, Roborazzi, Compose Desktop) instead of inventing a new one.
- **No extra config files.** Scene bounds, host OS, simulated platform, and failure details live directly inside the PNG using OpenGolden metadata.

## How Scenes Work

Every GoldenScene package builds around the same four scene types:

- **SingleShot** captures one view or screen, either plain or framed with a title, theme, and OpenGolden metadata.
- **Gallery** arranges multiple variants (light/dark, locales, device sizes, component states) into a single row, column, grid, or magazine layout.
- **Timeline** captures an ordered sequence of states across an animation or user interaction (typing, tapping, hovering, submitting) into one strip.
- **FailureScene** is produced automatically when a comparison fails, combining golden, candidate, absolute diff, and relative severity diff into a single PNG with structured failure metadata.

## Ecosystems

Each ecosystem is built as pure-native packages (no shared native binaries or FFI to ship), starting with the platforms where teams feel golden-test pain daily alongside Flutter:

| Ecosystem | Packages | Works With | Status | Guide |
| --- | --- | --- | --- | --- |
| **Swift** *(iOS / macOS)* | `GoldenScene`, `GoldenSceneUI`, `GoldenSceneSnapshotTesting` | SwiftUI, UIKit, AppKit, `#Preview` | Blueprint | [Swift](packages/swift/README.md) |
| **TypeScript** *(Web)* | `@golden-scene/core`, `@golden-scene/playwright`, `@golden-scene/vitest` | Playwright, Vitest Browser Mode (any web framework) | Blueprint | [TypeScript](packages/typescript/README.md) |
| **Kotlin** *(Android / CMP)* | `golden-scene-core`, `golden-scene-compose`, adapters | Paparazzi, Roborazzi, Compose Desktop (Skiko) | Blueprint | [Kotlin](packages/kotlin/README.md) |
| **Dart / Flutter** | `flutter_test_goldens` | Flutter widget tests | Existing reference | [flutter_test_goldens](https://github.com/Flutter-Bounty-Hunters/flutter_test_goldens) |
| **Python, .NET, Rust** | `pytest-golden-scene`, `GoldenScene.Verify`, `golden-scene` | Pillow/Playwright/Matplotlib, Verify/Avalonia, raw RGBA | Planned | [Architecture](ARCHITECTURE.md) |

## Further Reading

- **[Architecture](ARCHITECTURE.md)** covers cross-platform API parity, the core-and-adapter design, ecosystem strategy, and package naming.
- **[Conformance Fixtures](conformance/README.md)** outlines the shared binary test fixtures used to keep native implementations in sync.

## License

Dual-licensed under either the [MIT License](LICENSE-MIT) or the [Apache License, Version 2.0](LICENSE-APACHE), at your option.
