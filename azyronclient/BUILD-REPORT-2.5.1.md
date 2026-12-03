# AZYRON CLIENT V2.5.1 — build report

## Result

**Latest fully successful verification:** GitHub Actions run [47129898002](https://github.com/blazemc125/AzyronClient/actions/runs/47129898002), commit `533d0bede3e5b76a15ab4b3a0ce4910286dd7e41`. It passed core self-tests, the metadata-only 26.x probe, all 12 real Fabric/Loom builds and per-version packages (Minecraft 1.21 plus 1.21.1–1.21.11), JAR-only artifact uploads, and validation of all direct-download JARs. It used GitHub-hosted Temurin Java 21, Gradle wrapper 8.14.5 and Fabric Loom 1.13.6. The workflow validated archive integrity, mod version, Minecraft dependency and generated target-version metadata before publishing files. No Java compilation errors remained in this successful run.

The CI build produced names in this form:

- `azyronclient-2.5.1+mc<version>.jar`
- `azyron-client-2.5.1+mc<version>.mrpack`
- `azyron-client-2.5.1+mc<version>.mrpack.compatibility.json`

Each run artifact is a ZIP containing those files. These are direct ZIP download endpoints for the per-version artifacts from run 47118893855 (GitHub access may be required):

| Minecraft | Artifact ZIP |
|---|---|
| 1.21 | [Download](https://api.github.com/repos/blazemc125/AzyronClient/actions/artifacts/15726584201/zip) |
| 1.21.1 | [Download](https://api.github.com/repos/blazemc125/AzyronClient/actions/artifacts/15726883644/zip) |
| 1.21.2 | [Download](https://api.github.com/repos/blazemc125/AzyronClient/actions/artifacts/15727148581/zip) |
| 1.21.3 | [Download](https://api.github.com/repos/blazemc125/AzyronClient/actions/artifacts/15729470183/zip) |
| 1.21.4 | [Download](https://api.github.com/repos/blazemc125/AzyronClient/actions/artifacts/15728995204/zip) |
| 1.21.5 | [Download](https://api.github.com/repos/blazemc125/AzyronClient/actions/artifacts/15729140322/zip) |
| 1.21.6 | [Download](https://api.github.com/repos/blazemc125/AzyronClient/actions/artifacts/15726949505/zip) |
| 1.21.7 | [Download](https://api.github.com/repos/blazemc125/AzyronClient/actions/artifacts/15727049030/zip) |
| 1.21.8 | [Download](https://api.github.com/repos/blazemc125/AzyronClient/actions/artifacts/15725999958/zip) |
| 1.21.9 | [Download](https://api.github.com/repos/blazemc125/AzyronClient/actions/artifacts/15726494794/zip) |
| 1.21.10 | [Download](https://api.github.com/repos/blazemc125/AzyronClient/actions/artifacts/15730250078/zip) |
| 1.21.11 | [Download](https://api.github.com/repos/blazemc125/AzyronClient/actions/artifacts/15728555022/zip) |

### Direct JAR downloads

These links return the actual `.jar` file (not a ZIP). The files are committed under `azyronclient/downloads/v2.5.1/` on the active branch and were validated in run 47129898002. Install only the matching version in that instance's `mods/` folder.

| Minecraft | Direct JAR |
|---|---|
| 1.21 | [Download JAR](https://raw.githubusercontent.com/blazemc125/AzyronClient/arena/c6abecde-azyronclient/azyronclient/downloads/v2.5.1/azyronclient-2.5.1+mc1.21.jar) |
| 1.21.1 | [Download JAR](https://raw.githubusercontent.com/blazemc125/AzyronClient/arena/c6abecde-azyronclient/azyronclient/downloads/v2.5.1/azyronclient-2.5.1+mc1.21.1.jar) |
| 1.21.2 | [Download JAR](https://raw.githubusercontent.com/blazemc125/AzyronClient/arena/c6abecde-azyronclient/azyronclient/downloads/v2.5.1/azyronclient-2.5.1+mc1.21.2.jar) |
| 1.21.3 | [Download JAR](https://raw.githubusercontent.com/blazemc125/AzyronClient/arena/c6abecde-azyronclient/azyronclient/downloads/v2.5.1/azyronclient-2.5.1+mc1.21.3.jar) |
| 1.21.4 | [Download JAR](https://raw.githubusercontent.com/blazemc125/AzyronClient/arena/c6abecde-azyronclient/azyronclient/downloads/v2.5.1/azyronclient-2.5.1+mc1.21.4.jar) |
| 1.21.5 | [Download JAR](https://raw.githubusercontent.com/blazemc125/AzyronClient/arena/c6abecde-azyronclient/azyronclient/downloads/v2.5.1/azyronclient-2.5.1+mc1.21.5.jar) |
| 1.21.6 | [Download JAR](https://raw.githubusercontent.com/blazemc125/AzyronClient/arena/c6abecde-azyronclient/azyronclient/downloads/v2.5.1/azyronclient-2.5.1+mc1.21.6.jar) |
| 1.21.7 | [Download JAR](https://raw.githubusercontent.com/blazemc125/AzyronClient/arena/c6abecde-azyronclient/azyronclient/downloads/v2.5.1/azyronclient-2.5.1+mc1.21.7.jar) |
| 1.21.8 | [Download JAR](https://raw.githubusercontent.com/blazemc125/AzyronClient/arena/c6abecde-azyronclient/azyronclient/downloads/v2.5.1/azyronclient-2.5.1+mc1.21.8.jar) |
| 1.21.9 | [Download JAR](https://raw.githubusercontent.com/blazemc125/AzyronClient/arena/c6abecde-azyronclient/azyronclient/downloads/v2.5.1/azyronclient-2.5.1+mc1.21.9.jar) |
| 1.21.10 | [Download JAR](https://raw.githubusercontent.com/blazemc125/AzyronClient/arena/c6abecde-azyronclient/azyronclient/downloads/v2.5.1/azyronclient-2.5.1+mc1.21.10.jar) |
| 1.21.11 | [Download JAR](https://raw.githubusercontent.com/blazemc125/AzyronClient/arena/c6abecde-azyronclient/azyronclient/downloads/v2.5.1/azyronclient-2.5.1+mc1.21.11.jar) |

The separate Actions artifacts remain ZIP downloads and expire according to GitHub retention. No GitHub Release was created or modified; release assets still require explicit approval.

## Build failures found and fixes

1. **First Loom run:** `:sourcesJar` failed Gradle task validation because it consumed `generateAzyronBuildInfo`'s generated resource directory without a declared dependency. Added `sourcesJar.dependsOn(generateAzyronBuildInfo)` after the `java { withSourcesJar() }` block creates that task.
2. **Follow-up:** placing the task reference before the Java plugin created the task produced `Task with name 'sourcesJar' not found`. Moved the dependency wiring after `withSourcesJar()`; subsequent real `compileJava`, `jar`, `sourcesJar`, and `remapJar` steps succeeded.
3. **Modpack resolution:** the Modrinth response's `project_id` is a UUID, not its slug; comparing them excluded every result. Removed that invalid comparison and added a direct exact-game-version + Fabric-loader metadata check. Made performance optimizer mods optional while keeping Fabric API required.
4. **Transient external throttling:** one intermediate matrix attempt failed only for MC 1.21.8 when Maven Central returned HTTP 429 for `io.netty:netty-parent:4.1.118.Final`. Another attempt (47128565502) exhausted retries after Maven Central returned HTTP 429 on a HEAD request for `com/google/code/gson/gson-parent/2.10.1/gson-parent-2.10.1.jar` while resolving `org.slf4j:slf4j-api:2.0.9`. This was repository throttling, not a source/compiler error. The workflow caps matrix concurrency at three and retries explicit HTTP 429 failures; fresh complete run 47129898002 passed all 12 targets and the direct-JAR validation.

## What was not tested

- No local JDK compiler was available in the sandbox. A Java 21 runtime was installed for diagnostics, while the authoritative JDK 21 / Gradle build ran on GitHub-hosted CI.
- No Minecraft client launch, crash/mixin inspection, gameplay session, Android/PojavLauncher test, or 2GB/3GB device test was performed.
- The CI self-test covers dependency-free core logic; it does not validate screen rendering or runtime behavior.
- No FPS/RAM/CPU benchmark was measured. Performance UI readings are runtime telemetry only.
- Minecraft 26.2/26.3 are not supported. The official metadata probe found release entries and Fabric Loader/API metadata, but no Yarn mappings for either target and no AZYRON build/runtime test.
