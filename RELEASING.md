# Releasing GoldenScene

Each platform package in this repository is **versioned and released independently**. A bug fix or renderer update in one ecosystem never forces version bumps in the others.

## Release Tag Conventions

Every platform uses the same `<platform>-vX.Y.Z` tag prefix to trigger [`.github/workflows/release.yml`](.github/workflows/release.yml):

| Platform | Package | Registry | Release Tag | Version Source |
| --- | --- | --- | --- | --- |
| **Flutter** | `golden_scene` | pub.dev | `flutter-vX.Y.Z` | `packages/flutter/pubspec.yaml` |
| **Swift** | `GoldenScene` | SwiftPM (Git tags) | `swift-vX.Y.Z` *(see note below)* | `packages/swift/Sources/GoldenScene/GoldenScene.swift` |
| **TypeScript** | `golden-scene` | npm | `typescript-vX.Y.Z` | `packages/typescript/package.json` |
| **Kotlin** | `org.opengolden:golden-scene` | Maven Central | `kotlin-vX.Y.Z` | `packages/kotlin/build.gradle.kts` |
| **Python** | `golden-scene` | PyPI | `python-vX.Y.Z` | `packages/python/pyproject.toml` |
| **.NET** | `GoldenScene` | NuGet | `dotnet-vX.Y.Z` | `packages/dotnet/src/GoldenScene/GoldenScene.csproj` |
| **Rust** | `golden-scene` | crates.io | `rust-vX.Y.Z` | `packages/rust/Cargo.toml` |

## SwiftPM Companion Tag (`swift-vX.Y.Z` → `X.Y.Z`)

Swift Package Manager ignores prefixed Git tags like `swift-v0.0.1` and only resolves **unprefixed SemVer tags** (`X.Y.Z` or `vX.Y.Z`) at the repository root.

To keep human release tags consistent across all seven platforms without maintaining a separate Swift mirror repository, the release workflow bridges this automatically:

1. **You always push `swift-vX.Y.Z`** (just like `flutter-vX.Y.Z`, `typescript-vX.Y.Z`, etc.).
2. **CI validates and tests Swift** (`swift test` on `macos-latest`) and checks that `GoldenScene.version` matches `X.Y.Z`.
3. **CI creates a companion bare `X.Y.Z` tag** (for example, `0.0.1` for `swift-v0.0.1`) pointing to the exact same commit so SwiftPM consumers can resolve `.package(url: "https://github.com/matthew-carroll/golden_scene", from: "0.0.1")`.

> **Important:** Bare `X.Y.Z` tags in this repository exist **exclusively** as SwiftPM companion tags managed by the release workflow. They do **not** represent monorepo-wide versions, and you should never create or push bare `X.Y.Z` tags manually.

## Releasing a Single Package

1. Bump the target package's version and update its `CHANGELOG.md`:
   ```bash
   python3 tools/bump_version.py --package flutter 0.1.0
   ```
   *(If the package exports a hardcoded version constant in source/tests, update it as well.)*
2. Verify all manifests have valid SemVer versions:
   ```bash
   python3 tools/bump_version.py --check
   ```
3. Commit and push to `main`, wait for CI to pass, then tag and push:
   ```bash
   git tag flutter-v0.1.0
   git push origin flutter-v0.1.0
   ```
4. The Release workflow validates that the package manifest matches the tag, tests and publishes only that package, and creates a GitHub Release for the tag.

## Releasing All Packages (Manual Dispatch)

To publish every package at its current manifest version in one run (for example, initial `0.0.1` registry registration):

1. Open **Actions → Release → Run workflow** on GitHub.
2. Choose `package: all` (or a single platform) and optionally specify a `ref` (defaults to the selected branch).
3. Each publish job reads its own package's version independently, skips any version already published on its registry, and for Swift creates the companion bare `X.Y.Z` tag if it does not exist yet.

## Registry Setup & Credentials

All publishing jobs run inside the GitHub Actions `release` environment:

- **pub.dev (Flutter):** OIDC Trusted Publishing (initial `0.0.1` upload may require one manual `flutter pub publish` before enabling OIDC on pub.dev).
- **PyPI (Python):** OIDC Trusted Publishing (`pypa/gh-action-pypi-publish`; supports Pending Publishers before first upload).
- **npm (TypeScript):** OIDC Trusted Publishing (initial `0.0.1` upload may require one manual `npm publish --access public` before enabling Trusted Publishing on npm).
- **crates.io (Rust):** OIDC Trusted Publishing via `rust-lang/crates-io-auth-action` (initial `0.0.1` upload may require one manual `cargo publish` before configuring Trusted Publishing on crates.io).
- **NuGet (.NET):** OIDC Trusted Publishing via `NuGet/login` (`user: superdeclarative`).
- **Maven Central (Kotlin):** Repository/environment secrets `MAVEN_CENTRAL_USERNAME`, `MAVEN_CENTRAL_PASSWORD`, `MAVEN_SIGNING_KEY`, `MAVEN_SIGNING_PASSWORD`.
- **SwiftPM (Swift):** Uses `GITHUB_TOKEN` (`contents: write`) to push the companion `X.Y.Z` tag.
