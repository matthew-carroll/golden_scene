<div align="center">
  <h1>GoldenScene for Rust</h1>

  <p>Cross-platform golden test scene renderer for Rust, built on OpenGolden.</p>

  <p>
    <a href="https://github.com/matthew-carroll/golden_scene/blob/main/ARCHITECTURE.md">Core Architecture</a>
  </p>
</div>

> **Status:** Early placeholder release (`0.0.1`) reserving the `golden-scene` crate on crates.io.

## Planned Scope

`golden-scene` for Rust will provide a framework-agnostic scene and diff crate operating on raw RGBA buffers / `image::DynamicImage` (`SingleShot`, `Gallery`, `Timeline`, 2×2 `FailureScene`, per-item diffing, and extraction) paired with OpenGolden metadata.

See [ARCHITECTURE.md](https://github.com/matthew-carroll/golden_scene/blob/main/ARCHITECTURE.md) for cross-platform design principles and package details.

## License

Dual-licensed under either the MIT License or the Apache License, Version 2.0, at your option.
