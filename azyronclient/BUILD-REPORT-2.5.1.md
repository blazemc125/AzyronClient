# AZYRON CLIENT V2.5.1 — build report

## Result

**Successful real Fabric/Loom build and per-version package:** GitHub Actions run [47117706091](https://github.com/blazemc125/AzyronClient/actions/runs/47117706091), commit `e3c137406c31c470c5f55a0bc1af87e13a6760a9`. The workflow used GitHub-hosted Temurin Java 21 and Gradle wrapper 8.14.5 with Fabric Loom 1.13.6. Core self-tests passed and all 12 matrix targets (Minecraft 1.21 plus 1.21.1–1.21.11) completed the Gradle build, target-specific modpack packaging, and artifact upload. No Java compilation errors remained in the successful run.

The CI build produced names in this form:

- `azyronclient-2.5.1+mc<version>.jar`
- `azyron-client-2.5.1+mc<version>.mrpack`
- `azyron-client-2.5.1+mc<version>.mrpack.compatibility.json`

Each run artifact is a ZIP containing those files. These are direct ZIP download endpoints for the per-version artifacts from run 47117706091 (GitHub access may be required):

| Minecraft | Artifact ZIP |
|---|---|
| 1.21 | [Download](https://api.github.com/repos/blazemc125/AzyronClient/actions/artifacts/15726444249/zip) |
| 1.21.1 | [Download](https://api.github.com/repos/blazemc125/AzyronClient/actions/artifacts/15726432659/zip) |
| 1.21.2 | [Download](https://api.github.com/repos/blazemc125/AzyronClient/actions/artifacts/15725848137/zip) |
| 1.21.3 | [Download](https://api.github.com/repos/blazemc125/AzyronClient/actions/artifacts/15725153208/zip) |
| 1.21.4 | [Download](https://api.github.com/repos/blazemc125/AzyronClient/actions/artifacts/15726777898/zip) |
| 1.21.5 | [Download](https://api.github.com/repos/blazemc125/AzyronClient/actions/artifacts/15726837891/zip) |
| 1.21.6 | [Download](https://api.github.com/repos/blazemc125/AzyronClient/actions/artifacts/15727345055/zip) |
| 1.21.7 | [Download](https://api.github.com/repos/blazemc125/AzyronClient/actions/artifacts/15727054774/zip) |
| 1.21.8 | [Download](https://api.github.com/repos/blazemc125/AzyronClient/actions/artifacts/15726214901/zip) |
| 1.21.9 | [Download](https://api.github.com/repos/blazemc125/AzyronClient/actions/artifacts/15726448298/zip) |
| 1.21.10 | [Download](https://api.github.com/repos/blazemc125/AzyronClient/actions/artifacts/15727400372/zip) |
| 1.21.11 | [Download](https://api.github.com/repos/blazemc125/AzyronClient/actions/artifacts/15726683687/zip) |

Extract the `.jar` from the ZIP and install only the matching Minecraft version in that instance's `mods/` folder. Artifacts expire according to GitHub Actions retention. The sandbox cannot fetch the ZIP payload because artifact hosting redirects to a storage host outside its network allowlist, so the raw JAR is not copied into this workspace. No release was created.

## Build failures found and fixes

1. **First Loom run:** `:sourcesJar` failed Gradle task validation because it consumed `generateAzyronBuildInfo`'s generated resource directory without a declared dependency. Added `sourcesJar.dependsOn(generateAzyronBuildInfo)` after the `java { withSourcesJar() }` block creates that task.
2. **Follow-up:** placing the task reference before the Java plugin created the task produced `Task with name 'sourcesJar' not found`. Moved the dependency wiring after `withSourcesJar()`; subsequent real `compileJava`, `jar`, `sourcesJar`, and `remapJar` steps succeeded.
3. **Modpack resolution:** the Modrinth response's `project_id` is a UUID, not its slug; comparing them excluded every result. Removed that invalid comparison and added a direct exact-game-version + Fabric-loader metadata check. Made performance optimizer mods optional while keeping Fabric API required.
4. **Transient external throttling:** an intermediate matrix attempt failed only for MC 1.21.8 when Maven Central returned HTTP 429 for `io.netty:netty-parent:4.1.118.Final`. The workflow now limits matrix concurrency to three and retries builds when the log explicitly reports HTTP 429; final run 47117706091 completed all 12 targets successfully.

## What was not tested

- No local JDK compiler was available in the sandbox. A Java 21 runtime was installed for diagnostics, while the authoritative JDK 21 / Gradle build ran on GitHub-hosted CI.
- No Minecraft client launch, crash/mixin inspection, gameplay session, Android/PojavLauncher test, or 2GB/3GB device test was performed.
- The CI self-test covers dependency-free core logic; it does not validate screen rendering or runtime behavior.
- No FPS/RAM/CPU benchmark was measured. Performance UI readings are runtime telemetry only.
- Minecraft 26.2/26.3 are not supported. The official metadata probe found release entries and Fabric Loader/API metadata, but no Yarn mappings for either target and no AZYRON build/runtime test.
