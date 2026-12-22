> **Current evidence note (15 Dec 2026):** Build debug APK run #57 on main commit `30ad7db159ef05b13cf45f2e241e582d863ba02e` passed all four configured jobs. Logs show 16 CI/security/isolation tests, 18 updater adversarial tests, five plan count-generator tests, app/domain Gradle test tasks, debug/spike/release-placeholder/writer APK builds, APK isolation checks and the static Legacy census. This is CI evidence only; it is not a phone, production signing, feature, backup, migration or performance test. The separate Environment reviewer-gated job remains waiting.

# Pinned versions (N01)

Looked up on 2026-11-19 in the official Android and Gradle release pages. **Compiled together successfully** in GitHub Actions run "Build debug APK #4" (2026-11-19, commit 93a3528): `assembleDebug` succeeded, and the APK installed and opened on the owner's Android 16 phone. If a build fails because of a version, change it here and in `gradle/libs.versions.toml`, and log why.

| Tool | Version | Why this one |
|---|---|---|
| Android Gradle Plugin (AGP) | 8.13.2 | Newest 8.x. Official notes: needs Gradle 8.13 and JDK 17, supports Android API 36. Chosen over AGP 9.x because 9.x changes how Kotlin and the build files work; a smaller jump is safer for a first build that nobody can test locally. |
| Gradle | 8.13 | The minimum and default version for AGP 8.13 (official table). |
| JDK | 17 (Temurin) | Required by AGP 8.13. |
| Kotlin and Compose compiler plugin | 2.3.0 | Google's own doc pairs AGP 8.13.2 with Gradle 8.13 and Kotlin 2.3.0. AGP 8.13.2 notes say its code shrinker supports Kotlin 2.3. The Compose compiler plugin must match Kotlin. |
| Compose BOM | 2026.05.00 | The Android compose-samples repo uses this BOM with `compileSdk 36` and activity-compose 1.13.0. Newer Compose releases exist, but release notes show recent versions moving toward `compileSdk 37`, so they were avoided for this first build. |
| activity-compose | 1.13.0 | Latest stable on the AndroidX page; same version as that samples repo. |
| compileSdk / targetSdk | 36 | Android 16, which is the owner's phone. AGP 8.13 supports up to 36. |
| minSdk | 31 | Owner-approved (AGENTS.md section 6). |

GitHub Actions used: `actions/checkout@v4`, `actions/setup-java@v4`, `gradle/actions/setup-gradle@v4` (installs Gradle 8.13), `actions/upload-artifact@v4`. The first two and the last were used by the owner's older project's build and ran fine (with deprecation warnings). `setup-gradle@v4` worked in run #4. Update them together in a later card.

M0 P0.2 result: the active Gradle Wrapper is 8.13, pinned in `gradle/wrapper/gradle-wrapper.properties` with distribution SHA-256 `20f1b1176237254a6fc204d8434196fa11a4cfb387567519c61556e8710aed78`. AGP 8.13.2, Kotlin 2.3.0 and Compose BOM 2026.05.00 are retained. The earlier Gradle 9.5.0 trial was superseded; it is not the active toolchain. The JUnit/coroutines test baseline is present and the app/domain test tasks pass in Build debug APK #57. Production signing remains gated separately.

App runtime dependencies: Compose UI, Compose Foundation, Material 3 (only as a base for the custom theme), activity-compose and Haze. P0.2 adds `androidx.health.connect:connect-client:1.1.0` as `compileOnly` (not packaged at runtime), and JUnit 4.13.2 plus `kotlinx-coroutines-test` 1.11.0 for unit tests.

## Haze (added in N03)
| Library | Version | Why this one |
|---|---|---|
| `dev.chrisbanes.haze:haze` | 1.7.2 | Last stable 1.x release (2026-02-10; 1.7.0 notes call it the last of the 1.x line). Built against Kotlin 2.2.20 and Jetpack Compose 1.9.x; this project uses Kotlin 2.3.0 and BOM 2026.05.00, and a newer compiler reads older library metadata. Android 12+ uses the platform blur (the project's minSdk is 31). |

Checked 2026-11-20 on the official Haze changelog (chrisbanes.github.io/haze). **Not chosen:** Haze 2.0.x and 2.1.0 (2.1.0 released 2026-11-02): per the changelog they are built with Kotlin 2.4.x and Jetpack Compose 1.12.x, newer than this project's Kotlin 2.3.0 and BOM 2026.05.00, and Haze 2 moved blur to a separate `haze-blur` artifact with a different API. Upgrading is a later decision. **Compatibility with this project is not proven until a CI run is green.** If the build fails because of Haze, stop and report (no fake blur).


## M0 P0.2 — test stack and toolchain result (13 December 2026; evidence updated 15 December)

- **Active Gradle Wrapper:** 8.13, pinned by `gradle/wrapper/gradle-wrapper.properties` with distribution SHA-256 `20f1b1176237254a6fc204d8434196fa11a4cfb387567519c61556e8710aed78`.
- **AGP/Kotlin/Compose:** AGP 8.13.2, Kotlin 2.3.0, Compose BOM 2026.05.00, JDK 17 and compile/target SDK 36. The earlier Gradle 9.5.0 trial is historical and superseded; do not restore it from old notes.
- **Why 8.13 and not 9.5.0 (reason not confirmed):** commit `409a086` says only "P0.2 compatibility correction"; no written reason was found. Known facts: Android's table for AGP 8.13 lists Gradle 8.13 as the minimum and default (no maximum seen); the 9.5.0 trial failed once (Build #39, a plugin download error, cause not confirmed) and passed twice (#40, #41). Decision 2026-12-22, delegated by the owner to Account 1: keep 8.13. Record: `docs/log/2026-12-22_P0.2-gradle-toolchain-record.md`.
- **Health Connect:** `androidx.health.connect:connect-client:1.1.0`, pinned as `compileOnly`; it is not packaged in the main APK and no Health Connect permission is declared by the main app at M0.
- **Tests:** JUnit 4.13.2 and `kotlinx-coroutines-test` 1.11.0. Turbine, Robolectric and Konsist were not added because there are no Flow or Android-resource test contracts requiring them yet.
- **CI evidence:** Build debug APK #57 on main commit `30ad7db159ef05b13cf45f2e241e582d863ba02e` completed `:app:testDebugUnitTest` and `:domain:test` successfully. This proves the configured CI test tasks, not runtime integration or phone behaviour.
