# GoldenScene Packages

Each subdirectory under `packages/` contains a pure-native ecosystem package. All seven packages currently ship minimal `0.0.1` releases to establish registry coordinates ahead of full implementation.

## Tier 1

| Ecosystem | Directory | Primary Package (`0.0.1`) | Registry | Architecture |
| --- | --- | --- | --- | --- |
| **Flutter / Dart** | [`flutter/`](flutter/README.md) | `golden_scene` | pub.dev | [Flutter Architecture](flutter/ARCHITECTURE.md) |
| **Swift** *(iOS / macOS)* | [`swift/`](swift/README.md) | `GoldenScene` | SwiftPM | [Swift Architecture](swift/ARCHITECTURE.md) |
| **TypeScript** *(Web)* | [`typescript/`](typescript/README.md) | `golden-scene` | npm | [TypeScript Architecture](typescript/ARCHITECTURE.md) |
| **Kotlin** *(Android / CMP)* | [`kotlin/`](kotlin/README.md) | `org.opengolden:golden-scene` | Maven Central | [Kotlin Architecture](kotlin/ARCHITECTURE.md) |

## Tier 2

| Ecosystem | Directory | Primary Package (`0.0.1`) | Registry |
| --- | --- | --- | --- |
| **Python** | [`python/`](python/README.md) | `golden-scene` | PyPI |
| **.NET / C#** | [`dotnet/`](dotnet/README.md) | `GoldenScene` | NuGet |
| **Rust** | [`rust/`](rust/README.md) | `golden-scene` | crates.io |

See [`ARCHITECTURE.md`](../ARCHITECTURE.md) for cross-platform API parity, planned adapter sub-packages, and ecosystem strategy.
