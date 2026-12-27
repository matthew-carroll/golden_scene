<div align="center">
  <h1>GoldenScene for Python</h1>

  <p>Cross-platform golden test scene renderer for Python, built on OpenGolden.</p>

  <p>
    <a href="https://github.com/matthew-carroll/golden_scene/blob/main/ARCHITECTURE.md">Core Architecture</a>
  </p>
</div>

> **Status:** Early placeholder release (`0.0.1`) reserving the `golden-scene` package on PyPI.

## Planned Scope

`golden-scene` for Python will provide a Pillow-based scene engine (`SingleShot`, `Gallery`, `Timeline`, 2×2 `FailureScene`, per-item diffing, and extraction) paired with OpenGolden metadata, followed by a `pytest` plugin and optional helpers for Playwright Python and Matplotlib.

See [ARCHITECTURE.md](https://github.com/matthew-carroll/golden_scene/blob/main/ARCHITECTURE.md) for cross-platform design principles and package details.

## License

Dual-licensed under either the MIT License or the Apache License, Version 2.0, at your option.
