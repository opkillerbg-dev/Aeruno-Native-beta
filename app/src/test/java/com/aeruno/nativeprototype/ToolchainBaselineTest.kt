package com.aeruno.nativeprototype

import org.junit.Assert.assertEquals
import org.junit.Test

class ToolchainBaselineTest {
    @Test
    fun junitRunsInTheAndroidLocalUnitTestTask() {
        assertEquals(4, 2 + 2)
    }
}
