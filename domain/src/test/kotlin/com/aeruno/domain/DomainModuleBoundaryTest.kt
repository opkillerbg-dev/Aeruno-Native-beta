package com.aeruno.domain

import org.junit.Assert.assertEquals
import org.junit.Test

class DomainModuleBoundaryTest {
    @Test
    fun moduleHasAStableJvmIdentity() {
        assertEquals("com.aeruno.domain.DomainModuleMarker", DomainModuleMarker::class.qualifiedName)
    }
}
