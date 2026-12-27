# Kotlin Architecture Blueprint (`packages/kotlin`)

Kotlin is Priority #3 in Tier 1. Rather than competing with Paparazzi, Roborazzi, or Compose Desktop Skia, GoldenScene acts as a **scene, diffing, failure-triage, and OpenGolden metadata layer** with thin pluggable capture adapters.

## Planned Gradle Multi-Module Layout

```text
packages/kotlin/
├── settings.gradle.kts                # Multi-module root (added in Phase 1)
├── build.gradle.kts
├── golden-scene-core/                 # Pure JVM (KMP-ready) scene engine + OpenGolden I/O
├── golden-scene-compose/              # Compose scene DSL + SceneCapturer SPI
├── golden-scene-paparazzi/            # Paparazzi capture adapter
├── golden-scene-roborazzi/            # Roborazzi capture adapter (Android + CMP)
└── golden-scene-skiko/                # Compose Desktop headless Skiko adapter
```

### Dependencies
- **`golden-scene-core`:** Depends on `org.opengolden:open-golden` and standard JDK imaging (`java.awt.image.BufferedImage`, `javax.imageio.ImageIO`, `java.awt.Graphics2D`) on JVM. Zero Android SDK, Compose, or test-runner dependencies.
- **`golden-scene-compose`:** Depends on `golden-scene-core` and Compose runtime/UI abstractions; defines the `SceneCapturer` SPI implemented by renderer adapters.
- **Renderer adapters (`paparazzi`, `roborazzi`, `skiko`):** Each lives in its own module so projects only pull in the renderer they already use—avoiding AGP / Robolectric / LayoutLib version conflicts.

## Pluggable `SceneCapturer` SPI

Every adapter implements a minimal capture contract:

- **Static capture (Paparazzi, static Roborazzi, Skiko):** Renders a `@Composable` with a given device/theme/fontScale configuration and returns an RGBA `SceneImage` (width, height, pixel array) plus discovered `Environment` metadata.
- **Interactive timeline capture (Roborazzi, Skiko):** Extends the SPI with an action/clock hook (`performAction`, `advanceTimeBy`) so `Timeline` scenes can step through user interactions and animations.

### Adapter Notes

1. **`golden-scene-paparazzi`:**
   - Captures individual `BufferedImage` frames via Paparazzi's offscreen rendering pipeline without writing intermediate PNGs to disk.
   - Feeds frames into `golden-scene-core` to composite one OpenGolden scene PNG and perform per-item diffing.
   - Supports static `SingleShot` and `Gallery` scenes (and KMP Android library targets via Paparazzi 2.x).
2. **`golden-scene-roborazzi`:**
   - Captures Compose nodes/windows via Robolectric Graphics Mode (RNG) on Android and Skia on CMP Desktop.
   - Supports interactive `Timeline` scenes (typing, clicking, scrolling) in addition to `SingleShot` and `Gallery`.
   - Plays cleanly with `ComposablePreviewScanner` so `@Preview` functions can be batched into `Gallery` scenes.
3. **`golden-scene-skiko`:**
   - Uses Compose Multiplatform Desktop's headless `ImageComposeScene` (Skia) directly on JVM—fast, deterministic, and independent of Android SDK/AGP.

## OpenGolden Metadata Mapping

Automatically populated by the active adapter:
- `generator`: `{ name: "golden-scene-kotlin", version: "<semver>", framework: "compose-paparazzi" | "compose-roborazzi" | "compose-skiko" }`
- `environment.hostOs`: `"macos"` / `"linux"` / `"windows"` (from `os.name`)
- `environment.simulatedPlatform`: `"android"` / `"desktop"` / `"ios"`
- `environment.devicePixelRatio`: active density (`density`)
- `environment.colorScheme`: `"light"` / `"dark"`
- `environment.locale`: active configuration locale
- `extensions`: Android API level (Paparazzi/Roborazzi), device config name, `fontScale`, renderer version

## Test Runner Ergonomics

- **JUnit 4 & JUnit 5** rules/extensions for golden directory resolution and failure artifact output (`build/golden-scene/failures/`).
- **Update mode:** Gradle property (`-PgoldenScene.update=true`) or environment variable (`GOLDEN_SCENE_UPDATE=1`), aligned with existing record/verify mental models (`recordPaparazzi` / `recordRoborazzi`).

## Open Design Questions

1. **JVM-first vs. Kotlin Multiplatform `golden-scene-core`:** Start `golden-scene-core` as pure JVM (using `BufferedImage` / `Graphics2D`) to ship fast for Android + Desktop, then extract `commonMain` pixel math if native iOS CMP execution is needed later?
2. **Paparazzi 1.x vs. 2.x compatibility:** Confirm whether `golden-scene-paparazzi` targets Paparazzi 2.x directly or supports 1.3.x as well.
3. **Preview scanner integration:** Offer an optional helper module or built-in bridge for `ComposablePreviewScanner` in Phase 1 vs. Phase 2.
