<div align="center">
  <h1>GoldenScene</h1>

  <p>Cross-platform golden test scene renderer</p>

  <p>
    <a href="https://github.com/matthew-carroll/golden_scene/actions/workflows/ci.yml"><img src="https://github.com/matthew-carroll/golden_scene/actions/workflows/ci.yml/badge.svg?branch=main" alt="CI"></a>
    <a href="LICENSE-MIT"><img src="https://img.shields.io/badge/license-MIT%20OR%20Apache--2.0-blue" alt="License: MIT OR Apache-2.0"></a>
  </p>

  <p>
    <a href="https://pub.dev/packages/golden_scene"><img src="https://img.shields.io/pub/v/golden_scene?label=pub.dev" alt="pub.dev"></a>
    <a href="https://www.npmjs.com/package/golden-scene"><img src="https://img.shields.io/npm/v/golden-scene?label=npm" alt="npm"></a>
    <a href="https://pypi.org/project/golden-scene/"><img src="https://img.shields.io/pypi/v/golden-scene?label=PyPI" alt="PyPI"></a>
    <a href="https://crates.io/crates/golden-scene"><img src="https://img.shields.io/crates/v/golden-scene?label=crates.io" alt="crates.io"></a>
    <a href="https://github.com/matthew-carroll/golden_scene/releases"><img src="https://img.shields.io/github/v/tag/matthew-carroll/golden_scene?filter=%21*-v*&amp;sort=semver&amp;label=SwiftPM" alt="SwiftPM"></a>
    <a href="https://central.sonatype.com/artifact/org.opengolden/golden-scene"><img src="https://img.shields.io/maven-central/v/org.opengolden/golden-scene?label=Maven%20Central" alt="Maven Central"></a>
    <a href="https://www.nuget.org/packages/GoldenScene"><img src="https://img.shields.io/nuget/v/GoldenScene?label=NuGet" alt="NuGet"></a>
  </p>

  <p>
    <a href="ARCHITECTURE.md">Architecture</a> ·
    <a href="packages/README.md">Packages</a> ·
    <a href="https://github.com/matthew-carroll/golden_scene/releases">Releases</a>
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

**GoldenScene** solves this on top of the [OpenGolden](https://opengolden.org) protocol:

- **Multiple goldens in one PNG.** Pack related states, themes, locales, or interaction steps into a single golden scene, while still diffing every screenshot independently by its exact bounds.
- **Single-file failure scenes.** When a test fails, GoldenScene renders one diagnostic PNG with the expected golden, the new candidate, an absolute pixel diff, and a severity-weighted diff side by side.
- **Matching APIs across platforms.** Whenever possible, every platform package shares the same concepts, names, and workflows so teams don't relearn golden testing for each stack.
- **Plugs into your renderer.** GoldenScene works with the rendering tools each ecosystem already trusts (Flutter widget tests, SwiftUI/UIKit/AppKit, Playwright, Vitest Browser Mode, Paparazzi, Roborazzi, Compose Desktop) instead of inventing a new one.
- **No extra config files.** Scene bounds, host OS, simulated platform, and failure details live directly inside the PNG using OpenGolden metadata.

## How Scenes Work

Every GoldenScene package builds around the same four scene types:

- **SingleShot** captures one view or screen, either plain or framed with a title, theme, and OpenGolden metadata.
- **Gallery** arranges multiple variants (light/dark, locales, device sizes, component states) into a single row, column, grid, or magazine layout.
- **Timeline** captures an ordered sequence of states across an animation or user interaction (typing, tapping, hovering, submitting) into one strip.
- **FailureScene** is produced automatically when a comparison fails, combining golden, candidate, absolute diff, and relative severity diff into a single PNG with structured failure metadata.

## Ecosystems

Each ecosystem is built as pure-native packages (no shared native binaries or FFI to ship), starting with the UI platforms where teams feel golden-test pain daily:

| Ecosystem | Primary Package | Works With | Registry | Guide |
| --- | --- | --- | --- | --- |
| **Flutter / Dart** | `golden_scene` | Flutter widget tests | pub.dev | [Flutter](packages/flutter/README.md) |
| **Swift** *(iOS / macOS)* | `GoldenScene` | SwiftUI, UIKit, AppKit, `#Preview` | SwiftPM | [Swift](packages/swift/README.md) |
| **TypeScript** *(Web)* | `golden-scene` | Playwright, Vitest Browser Mode (any web framework) | npm | [TypeScript](packages/typescript/README.md) |
| **Kotlin** *(Android / CMP)* | `org.opengolden:golden-scene` | Paparazzi, Roborazzi, Compose Desktop (Skiko) | Maven Central | [Kotlin](packages/kotlin/README.md) |
| **Python** | `golden-scene` | Pillow, Playwright Python, Matplotlib | PyPI | [Python](packages/python/README.md) |
| **.NET / C#** | `GoldenScene` | ImageSharp, Verify, Avalonia | NuGet | [.NET](packages/dotnet/README.md) |
| **Rust** | `golden-scene` | Raw RGBA / `image::DynamicImage` | crates.io | [Rust](packages/rust/README.md) |

## Further Reading

- **[Architecture](ARCHITECTURE.md)** covers cross-platform API parity, the core-and-adapter design, ecosystem strategy, and package naming.
- **[Releasing](RELEASING.md)** explains independent per-package versioning, tag conventions (including SwiftPM companion tags), and publishing.
- **[Conformance Fixtures](conformance/README.md)** outlines the shared binary test fixtures used to keep native implementations in sync.

## License

Dual-licensed under either the [MIT License](LICENSE-MIT) or the [Apache License, Version 2.0](LICENSE-APACHE), at your option.
