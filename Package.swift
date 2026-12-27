// swift-tools-version: 6.0
import PackageDescription

let package = Package(
    name: "GoldenScene",
    platforms: [
        .macOS(.v14),
        .iOS(.v17),
        .tvOS(.v17),
        .watchOS(.v10),
    ],
    products: [
        .library(
            name: "GoldenScene",
            targets: ["GoldenScene"]
        ),
    ],
    targets: [
        .target(
            name: "GoldenScene",
            path: "packages/swift/Sources/GoldenScene"
        ),
        .testTarget(
            name: "GoldenSceneTests",
            dependencies: ["GoldenScene"],
            path: "packages/swift/Tests/GoldenSceneTests"
        ),
    ]
)
