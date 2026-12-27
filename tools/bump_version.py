#!/usr/bin/env python3
"""Inspect, validate, or bump independent per-package versions for GoldenScene.

Each platform package is versioned independently.

Usage:
    python3 tools/bump_version.py --check
    python3 tools/bump_version.py --check --package flutter 0.0.1
    python3 tools/bump_version.py --get swift
    python3 tools/bump_version.py --package swift 0.1.0
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
SEMVER_RE = re.compile(r"^(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)$")

MANIFESTS: dict[str, Path] = {
    "flutter": REPO_ROOT / "packages" / "flutter" / "pubspec.yaml",
    "swift": (
        REPO_ROOT
        / "packages"
        / "swift"
        / "Sources"
        / "GoldenScene"
        / "GoldenScene.swift"
    ),
    "python": REPO_ROOT / "packages" / "python" / "pyproject.toml",
    "typescript": REPO_ROOT / "packages" / "typescript" / "package.json",
    "rust": REPO_ROOT / "packages" / "rust" / "Cargo.toml",
    "kotlin": REPO_ROOT / "packages" / "kotlin" / "build.gradle.kts",
    "dotnet": (
        REPO_ROOT / "packages" / "dotnet" / "src" / "GoldenScene" / "GoldenScene.csproj"
    ),
}

_YAML_VERSION_RE = re.compile(r"(^version:\s*)([^\s#]+)(\s*(?:#.*)?$)", re.MULTILINE)
_SWIFT_VERSION_RE = re.compile(
    r'(public\s+static\s+let\s+version\s*=\s*")([^"]+)(")', re.MULTILINE
)
_TOML_VERSION_RE = re.compile(r'(^version\s*=\s*")([^"]+)(")', re.MULTILINE)
_GRADLE_VERSION_RE = re.compile(r'(^version\s*=\s*")([^"]+)(")', re.MULTILINE)
_CSPROJ_VERSION_RE = re.compile(r"(<Version>)([^<]+)(</Version>)")

_REGEX_BY_PACKAGE: dict[str, re.Pattern[str]] = {
    "flutter": _YAML_VERSION_RE,
    "swift": _SWIFT_VERSION_RE,
    "python": _TOML_VERSION_RE,
    "rust": _TOML_VERSION_RE,
    "kotlin": _GRADLE_VERSION_RE,
    "dotnet": _CSPROJ_VERSION_RE,
}


def read_version(package: str) -> str:
    path = MANIFESTS[package]
    if not path.exists():
        raise FileNotFoundError(f"Manifest not found for '{package}': {path}")
    if package == "typescript":
        pkg = json.loads(path.read_text(encoding="utf-8"))
        val = pkg.get("version")
        if not isinstance(val, str):
            raise ValueError(f"Invalid version in {path}")
        return val
    pattern = _REGEX_BY_PACKAGE[package]
    text = path.read_text(encoding="utf-8")
    match = pattern.search(text)
    if match is None:
        raise ValueError(f"Could not find version field in {path}")
    return match.group(2)


def write_version(package: str, version: str) -> None:
    path = MANIFESTS[package]
    if not path.exists():
        raise FileNotFoundError(f"Manifest not found for '{package}': {path}")
    if package == "typescript":
        pkg = json.loads(path.read_text(encoding="utf-8"))
        pkg["version"] = version
        path.write_text(
            json.dumps(pkg, indent=2, ensure_ascii=False) + "\n",
            encoding="utf-8",
        )
        return
    pattern = _REGEX_BY_PACKAGE[package]
    text = path.read_text(encoding="utf-8")
    updated, count = pattern.subn(rf"\g<1>{version}\g<3>", text, count=1)
    if count != 1:
        raise ValueError(f"Could not update version field in {path}")
    path.write_text(updated, encoding="utf-8")


def discover_versions() -> dict[str, str]:
    return {pkg: read_version(pkg) for pkg, path in MANIFESTS.items() if path.exists()}


def _parse_semver(raw: str) -> str | None:
    candidate = raw[1:] if raw.startswith("v") else raw
    if not SEMVER_RE.match(candidate):
        return None
    return candidate


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description=(
            "Inspect, validate, or bump independent GoldenScene package versions."
        )
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help=(
            "Validate manifest version format "
            "(or verify a specific package matches the given version)."
        ),
    )
    parser.add_argument(
        "--get",
        metavar="PACKAGE",
        choices=sorted(MANIFESTS),
        help="Print the current version for a single package.",
    )
    parser.add_argument(
        "--package",
        choices=sorted(MANIFESTS),
        help="Target package to check or bump.",
    )
    parser.add_argument(
        "version",
        nargs="?",
        help="Target 3-part SemVer version (e.g. 0.1.0; leading 'v' is stripped).",
    )
    args = parser.parse_args(argv)

    if args.get is not None:
        ver = read_version(args.get)
        if not SEMVER_RE.match(ver):
            print(
                f"ERROR: Invalid SemVer version '{ver}' in {args.get} manifest.",
                file=sys.stderr,
            )
            return 1
        print(ver)
        return 0

    target: str | None = None
    if args.version is not None:
        target = _parse_semver(args.version)
        if target is None:
            print(
                f"ERROR: Invalid SemVer version '{args.version}'. "
                "Expected MAJOR.MINOR.PATCH.",
                file=sys.stderr,
            )
            return 2

    if args.check:
        if args.package is not None:
            actual = read_version(args.package)
            if not SEMVER_RE.match(actual):
                print(
                    f"ERROR: Invalid SemVer version '{actual}' "
                    f"in {args.package} manifest.",
                    file=sys.stderr,
                )
                return 1
            print(f"  {args.package:12s} {actual}")
            if target is not None and actual != target:
                print(
                    f"ERROR: {args.package} manifest version is {actual}, "
                    f"expected {target}.",
                    file=sys.stderr,
                )
                return 1
            return 0

        if target is not None:
            parser.error(
                "Use --package <name> when checking against a specific version."
            )

        versions = discover_versions()
        if not versions:
            print("No package manifests found.")
            return 0
        invalid = []
        for pkg, ver in sorted(versions.items()):
            print(f"  {pkg:12s} {ver}")
            if not SEMVER_RE.match(ver):
                invalid.append((pkg, ver))
        if invalid:
            for pkg, ver in invalid:
                print(
                    f"ERROR: Invalid SemVer version '{ver}' in {pkg} manifest.",
                    file=sys.stderr,
                )
            return 1
        print(f"All {len(versions)} package manifests have valid SemVer versions.")
        return 0

    if args.package is None or target is None:
        parser.error("Provide --package <name> <version>, --get <name>, or --check.")

    write_version(args.package, target)
    print(f"Updated {args.package} manifest to {target}.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
