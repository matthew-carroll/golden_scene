//! Cross-platform golden test scene renderer for Rust, built on OpenGolden.

/// Current version of the `golden-scene` crate.
pub const VERSION: &str = env!("CARGO_PKG_VERSION");

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn exports_package_version() {
        assert_eq!(VERSION, "0.0.1");
    }
}
