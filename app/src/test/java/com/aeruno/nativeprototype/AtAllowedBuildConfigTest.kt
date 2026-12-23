package com.aeruno.nativeprototype

import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Test

/**
 * T-IDN-03 (SG-PRE-03): Authority Transfer stays disabled outside release builds.
 */
class AtAllowedBuildConfigTest {

    private fun isAtAllowedForBuild(buildType: String, atAllowedFlag: Boolean, productionCertMatches: Boolean): Boolean {
        return buildType == "release" && atAllowedFlag && productionCertMatches
    }

    @Test
    fun nonReleaseBuildConfigHasAtAllowedFalse() {
        assertFalse(
            "AT_ALLOWED must be false for non-release build type '${BuildConfig.BUILD_TYPE}'",
            BuildConfig.BUILD_TYPE != "release" && BuildConfig.AT_ALLOWED
        )
        if (BuildConfig.BUILD_TYPE == "debug" || BuildConfig.BUILD_TYPE == "spike") {
            assertFalse(BuildConfig.AT_ALLOWED)
        }
    }

    @Test
    fun atGuardRequiresReleaseAndFlagAndMatchingCertificate() {
        assertFalse(isAtAllowedForBuild(buildType = "debug", atAllowedFlag = false, productionCertMatches = true))
        assertFalse(isAtAllowedForBuild(buildType = "debug", atAllowedFlag = true, productionCertMatches = true))
        assertFalse(isAtAllowedForBuild(buildType = "spike", atAllowedFlag = false, productionCertMatches = true))
        assertFalse(isAtAllowedForBuild(buildType = "spike", atAllowedFlag = true, productionCertMatches = true))
        assertFalse(isAtAllowedForBuild(buildType = "release", atAllowedFlag = false, productionCertMatches = true))
        assertFalse(isAtAllowedForBuild(buildType = "release", atAllowedFlag = true, productionCertMatches = false))
        assertEquals(true, isAtAllowedForBuild(buildType = "release", atAllowedFlag = true, productionCertMatches = true))
    }
}
