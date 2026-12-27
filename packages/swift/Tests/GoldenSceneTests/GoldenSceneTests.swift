import Testing
@testable import GoldenScene

@Test
func exportsPackageVersion() {
    #expect(GoldenScene.version == "0.0.1")
}
