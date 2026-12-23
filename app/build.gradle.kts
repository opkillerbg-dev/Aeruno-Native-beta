import org.jetbrains.kotlin.gradle.dsl.JvmTarget

plugins {
    alias(libs.plugins.android.application)
    alias(libs.plugins.kotlin.android)
    alias(libs.plugins.kotlin.compose)
}

android {
    namespace = "com.aeruno.nativeprototype"
    compileSdk = 36

    defaultConfig {
        // Temporary prototype id. NOT a release identity (see AGENTS.md section 3).
        applicationId = "com.aeruno.nativeprototype"
        minSdk = 31
        targetSdk = 36
        // CI passes the run number so every build has a higher versionCode.
        versionCode = (findProperty("buildNumber") as String?)?.toIntOrNull() ?: 1
        versionName = "0.1.0-n03"
        // SG-PRE-03 / IDN-09: AT_ALLOWED stays false outside release builds.
        buildConfigField("boolean", "AT_ALLOWED", "false")
    }

    compileOptions {
        sourceCompatibility = JavaVersion.VERSION_17
        targetCompatibility = JavaVersion.VERSION_17
    }

    buildFeatures {
        compose = true
        buildConfig = true
    }
    buildTypes {
        getByName("debug") {
            buildConfigField("boolean", "AT_ALLOWED", "false")
        }
        create("spike") {
            initWith(getByName("debug"))
            applicationIdSuffix = ".spike"
            versionNameSuffix = "-spike"
            isDebuggable = true
            buildConfigField("boolean", "AT_ALLOWED", "false")
        }
        getByName("release") {
            // Temporary validation identity only. OD-01 and production signing remain OPEN.
            // IDN-09: AT_ALLOWED is true only in release; IdentityGuard (P4.8) will also require a matching production cert.
            applicationIdSuffix = ".releaseplaceholder"
            versionNameSuffix = "-release-placeholder"
            isMinifyEnabled = false
            buildConfigField("boolean", "AT_ALLOWED", "true")
        }
    }
    // Release remains unsigned. No production identity or signing key is configured.
}

kotlin {
    compilerOptions {
        jvmTarget.set(JvmTarget.JVM_17)
    }
}

dependencies {
    implementation(platform(libs.androidx.compose.bom))
    implementation(libs.androidx.compose.ui)
    implementation(libs.androidx.compose.foundation)
    implementation(libs.androidx.compose.material3)
    implementation(libs.androidx.activity.compose)
    implementation(libs.haze) // N03: backdrop blur, used only inside ui/glass/GlassSurface.kt
    compileOnly(libs.healthConnectClient) // P0.2: compile compatibility check only; not packaged in the APK

    add("spikeImplementation", libs.healthConnectClient)
    add("spikeImplementation", libs.coroutinesAndroid)

    testImplementation(libs.junit)
    testImplementation(libs.coroutinesTest)
}
