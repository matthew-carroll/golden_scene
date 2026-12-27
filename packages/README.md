# GoldenScene Packages

Each subdirectory under `packages/` contains a pure-native ecosystem implementation split into a UI-agnostic core and thin renderer/test-runner adapters.

## Tier 1 (Active Blueprints)

| Ecosystem | Directory | Planned Packages | Architecture |
| --- | --- | --- | --- |
| **Swift** *(iOS / macOS)* | [`swift/`](swift/README.md) | `GoldenScene`, `GoldenSceneUI`, `GoldenSceneSnapshotTesting` | [Swift Architecture](swift/ARCHITECTURE.md) |
| **TypeScript** *(Web)* | [`typescript/`](typescript/README.md) | `@golden-scene/core`, `@golden-scene/playwright`, `@golden-scene/vitest` | [TypeScript Architecture](typescript/ARCHITECTURE.md) |
| **Kotlin** *(Android / CMP)* | [`kotlin/`](kotlin/README.md) | `golden-scene-core`, `golden-scene-compose`, `golden-scene-paparazzi`, `golden-scene-roborazzi`, `golden-scene-skiko` | [Kotlin Architecture](kotlin/ARCHITECTURE.md) |

## Tier 2 (Planned Extension Points)

These ecosystems will be added directly alongside Tier 1 under `packages/<ecosystem>/` once Tier 1 APIs and conformance fixtures stabilize:

- **`packages/python/`** — `golden-scene` (Pillow-based core) + `pytest-golden-scene` plugin with Playwright Python and Matplotlib helpers.
- **`packages/dotnet/`** — `GoldenScene` (ImageSharp-based core) + `GoldenScene.Verify` extension (and optional `GoldenScene.Avalonia`).
- **`packages/rust/`** — `golden-scene` framework-agnostic RGBA / `image::DynamicImage` scene and diff crate.

See [`ARCHITECTURE.md`](../ARCHITECTURE.md) for full ecosystem strategy and package naming details.

## Reference Implementation

- **Dart / Flutter:** [`flutter_test_goldens`](https://github.com/Flutter-Bounty-Hunters/flutter_test_goldens) lives in its own repository and serves as the reference implementation for GoldenScene layouts, diffing, failure scenes, and OpenGolden metadata.
