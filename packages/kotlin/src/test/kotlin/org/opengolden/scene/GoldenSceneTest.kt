package org.opengolden.scene

import kotlin.test.Test
import kotlin.test.assertEquals

class GoldenSceneTest {
    @Test
    fun exportsPackageVersion() {
        assertEquals("0.0.1", GoldenScene.VERSION)
    }
}
