<div align="center">
  <h1>GoldenScene for Flutter</h1>

  <p>Multi-screenshot golden scenes and failure triage for Flutter widget tests.</p>

  <p>
    <a href="ARCHITECTURE.md">Flutter Architecture</a> ·
    <a href="https://github.com/matthew-carroll/golden_scene/blob/main/ARCHITECTURE.md">Core Architecture</a>
  </p>
</div>

> **Status:** Early placeholder release (`0.0.1`) reserving the `golden_scene` package on pub.dev.

## Why GoldenScene for Flutter?

Flutter's built-in `matchesGoldenFile()` checks one PNG at a time. Testing a widget across light mode, dark mode, multiple screen sizes, locales, and interaction states quickly produces dozens of separate PNG files, and failure diffs scatter across multiple files with no embedded environment context.

**GoldenScene for Flutter** (`golden_scene` on pub.dev) builds on Flutter's headless widget-test renderer and the [`open_golden`](https://pub.dev/packages/open_golden) protocol:

- **Multiple goldens in one PNG** via `SingleShot`, `Gallery`, and `Timeline` builders.
- **Native widget capture** using Flutter's `WidgetTester`, `RepaintBoundary`, and pixel-aligned rendering surfaces.
- **Single-file 2×2 failure scenes** combining golden, candidate, absolute pixel diff, and severity-weighted diff with structured OpenGolden metadata.
- **Standard `flutter test` workflow** respecting `--update-goldens` and recording `hostOs`, `simulatedPlatform`, `devicePixelRatio`, `colorScheme`, and `locale` automatically.

## Planned pub.dev Package

| Package | Responsibility |
| --- | --- |
| `golden_scene` | Flutter golden scene toolkit combining a UI-agnostic Dart scene/diff/compositing core with Flutter widget-test capture, layouts, failure scenes, CLI extraction, and `open_golden` metadata I/O. |

## Conceptual API Preview

```dart
// Blueprint illustration — API subject to refinement during Phase 1.
testWidgets('login screen gallery', (tester) async {
  await Gallery('Login Screen')
      .layout(RowSceneLayout(spacing: 32))
      .item('light_default', brightness: Brightness.light, builder: (_) => const LoginScreen())
      .item('dark_default', brightness: Brightness.dark, builder: (_) => const LoginScreen())
      .item('large_text', textScaleFactor: 1.5, builder: (_) => const LoginScreen())
      .matchGolden(tester, 'login_screen_gallery.png');
});
```

See [ARCHITECTURE.md](ARCHITECTURE.md) for the planned package layout, rendering strategy, font loading, and OpenGolden metadata mapping.
