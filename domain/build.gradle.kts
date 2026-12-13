plugins {
    alias(libs.plugins.kotlin.jvm)
}

kotlin {
    jvmToolchain(17)
}

dependencies {
    testImplementation(libs.junit)
    testImplementation(libs.coroutinesTest)
}

val verifyNoAndroidImports by tasks.registering {
    group = "verification"
    description = "Reject Android and AndroidX imports in the pure Kotlin domain module."
    val sources = fileTree("src") { include("**/*.kt") }
    inputs.files(sources)
    doLast {
        val importPattern = Regex("""^\s*import\s+(android|androidx)\.""")
        val violations = sources.files.flatMap { source ->
            source.readLines().mapIndexedNotNull { index, line ->
                if (importPattern.containsMatchIn(line)) "${source}:${index + 1}: $line" else null
            }
        }
        if (violations.isNotEmpty()) {
            throw GradleException("Android imports are forbidden in :domain:\n" + violations.joinToString("\n"))
        }
    }
}

tasks.withType<org.gradle.api.tasks.testing.Test>().configureEach {
    useJUnit()
    dependsOn(verifyNoAndroidImports)
}
