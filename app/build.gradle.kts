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
    }

    compileOptions {
        sourceCompatibility = JavaVersion.VERSION_17
        targetCompatibility = JavaVersion.VERSION_17
    }

    buildFeatures {
        compose = true
    }
    buildTypes {
        create("spike") {
            initWith(getByName("debug"))
            applicationIdSuffix = ".spike"
            versionNameSuffix = "-spike"
            isDebuggable = true
        }
        getByName("release") {
            // Temporary validation identity only. OD-01 and production signing remain OPEN.
            applicationIdSuffix = ".release-placeholder"
            versionNameSuffix = "-release-placeholder"
            isMinifyEnabled = false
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
