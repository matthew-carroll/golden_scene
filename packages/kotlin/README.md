<div align="center">
  <h1>GoldenScene for Kotlin</h1>

  <p>Multi-screenshot golden scenes and failure triage on top of Paparazzi, Roborazzi, and Compose Desktop.</p>

  <p>
    <a href="ARCHITECTURE.md">Kotlin Architecture</a> ·
    <a href="https://github.com/matthew-carroll/golden_scene/blob/main/ARCHITECTURE.md">Core Architecture</a>
  </p>
</div>

> **Status:** Early placeholder release (`0.0.1`) reserving `org.opengolden:golden-scene` on Maven Central.

## Why GoldenScene for Kotlin?

Android and Compose Multiplatform already have strong host-side screenshot renderers: **Paparazzi** (fast JVM LayoutLib), **Roborazzi** (interactive Robolectric + CMP Android/Desktop/iOS), and **Compose Desktop Skiko**. Building a fourth Android renderer would be an unmaintainable trap across AGP upgrades.

What none of those renderers provide is a **Golden Scene** workflow: multi-state scenes in a single PNG with independent per-item diffing, single-file 2×2 failure scenes, and OpenGolden metadata distinguishing `simulatedPlatform` from `hostOs`.

**GoldenScene for Kotlin** sits cleanly above your existing renderer via pluggable capture adapters:

- **Keep your renderer.** Plug in Paparazzi, Roborazzi, or Compose Desktop (Skiko) without rewriting your test suite.
- **Compose scene DSL.** Group light/dark themes, locales, font scales, device widths, or interaction timelines into one PNG.
- **Single-file 2×2 failure scenes** with exact per-item bounds and severity-weighted diffs.
- **OpenGolden metadata** powered by `org.opengolden:open-golden`.

## Maven Artifacts (`org.opengolden`)

| Artifact | Responsibility |
| --- | --- |
| `golden-scene` | Primary artifact (currently `0.0.1` placeholder): pure JVM/KMP scene engine, layouts, compositing, pixel & severity diffing, 2×2 `FailureScene`, extraction, and `open-golden` metadata I/O. |
| `golden-scene-compose` *(planned)* | Compose scene DSL (`singleShot`, `gallery`, `timeline`) and the pluggable `SceneCapturer` SPI. |
| `golden-scene-paparazzi` *(planned)* | Capture adapter integrating Paparazzi (JVM LayoutLib / KMP Android targets). |
| `golden-scene-roborazzi` *(planned)* | Capture adapter integrating Roborazzi (interactive Robolectric & Compose Multiplatform). |
| `golden-scene-skiko` *(planned)* | Capture adapter for Compose Desktop headless Skia rendering. |

## Conceptual API Preview

```kotlin
// Blueprint illustration — API subject to refinement during Phase 1.
@Test
fun loginScreenGallery() {
    goldenScene.gallery("Login Screen") {
        layout = SceneLayout.Row(spacing = 32)

        item("light_default", environment = Environment(colorScheme = "light")) {
            AppTheme(darkTheme = false) { LoginScreen() }
        }
        item("dark_default", environment = Environment(colorScheme = "dark")) {
            AppTheme(darkTheme = true) { LoginScreen() }
        }
        item("large_font", environment = Environment(extensions = mapOf("fontScale" to 1.5))) {
            AppTheme(fontScale = 1.5f) { LoginScreen() }
        }
    }.matchGolden("login_screen_gallery.png")
}
```

See [ARCHITECTURE.md](ARCHITECTURE.md) for the planned Gradle multi-module layout, `SceneCapturer` SPI, and adapter integration details.
