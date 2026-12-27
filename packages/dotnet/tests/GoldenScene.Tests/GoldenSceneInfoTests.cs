using Xunit;

namespace GoldenScene.Tests;

public sealed class GoldenSceneInfoTests
{
    [Fact]
    public void ExportsPackageVersion()
    {
        Assert.Equal("0.0.1", GoldenSceneInfo.Version);
    }
}
