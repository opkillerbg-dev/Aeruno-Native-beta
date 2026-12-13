import org.jetbrains.kotlin.gradle.dsl.JvmTarget

plugins {
    alias(libs.plugins.android.application)
    alias(libs.plugins.kotlin.android)
    alias(libs.plugins.kotlin.compose)
}

android {
    namespace = "com.aeruno.nativeprototype.spikewriter"
    compileSdk = 36

    defaultConfig {
        // A disposable, separate identity for P0.5/D09 only. Never used for real data.
        applicationId = "com.aeruno.nativeprototype.spikewriter"
        minSdk = 31
        targetSdk = 36
        versionCode = (findProperty("buildNumber") as String?)?.toIntOrNull() ?: 1
        versionName = "0.1.0-p05-d09"
    }

    compileOptions {
        sourceCompatibility = JavaVersion.VERSION_17
        targetCompatibility = JavaVersion.VERSION_17
    }
    buildFeatures { compose = true }
}

kotlin {
    compilerOptions { jvmTarget.set(JvmTarget.JVM_17) }
}

dependencies {
    implementation(platform(libs.androidx.compose.bom))
    implementation(libs.androidx.compose.ui)
    implementation(libs.androidx.compose.foundation)
    implementation(libs.androidx.compose.material3)
    implementation(libs.androidx.activity.compose)
    implementation(libs.healthConnectClient)
    implementation(libs.coroutinesAndroid)
}
