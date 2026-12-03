# AZYRON CLIENT V2.5.1 — compatibility report

## Verified builds

GitHub Actions run [47129898002](https://github.com/blazemc125/AzyronClient/actions/runs/47129898002) completed successfully at commit `533d0bede3e5b76a15ab4b3a0ce4910286dd7e41`. It ran Temurin Java 21, the repository's Gradle 8.14.5 wrapper and Loom 1.13.6, refreshed per-target Fabric pins, compiled and packaged all 12 targets, uploaded JAR-only and modpack artifacts, validated the published direct JAR files, ran core self-tests, and probed official metadata for 26.2/26.3.

| Minecraft | Profile | Loom build/package | Notes |
|---|---|---:|---|
| 1.21 | legacy | PASS | Retained existing target |
| 1.21.1 | legacy | PASS | Retained existing target |
| 1.21.2 | legacy | PASS | Retained existing target |
| 1.21.3 | legacy | PASS | Retained existing target |
| 1.21.4 | legacy | PASS | Retained existing target |
| 1.21.5 | legacy | PASS | Retained existing target |
| 1.21.6 | legacy | PASS | Retained existing target |
| 1.21.7 | legacy | PASS | Retained existing target |
| 1.21.8 | legacy | PASS | Retained existing target |
| 1.21.9 | modern | PASS | Retained existing target |
| 1.21.10 | modern | PASS | Retained existing target |
| 1.21.11 | modern | PASS | Retained existing target |

Build success means the real Loom compile, JAR task, sources JAR task, remap task, and package upload steps completed. It is not a Minecraft client launch or device-compatibility test. An intervening run (47128565502) had a transient MC 1.21 dependency-resolution failure: Gradle could not HEAD `https://repo.maven.apache.org/maven2/com/google/code/gson/gson-parent/2.10.1/gson-parent-2.10.1.jar` and received HTTP 429 Too Many Requests while resolving `org.slf4j:slf4j-api:2.0.9`. The retry budget was exhausted; no source/compiler failure was reported. A fresh complete rerun, 47129898002, passed all 12 targets. CI limits matrix concurrency to three and retries explicit 429 failures.

## Minecraft 26.2 and 26.3 — explicitly not supported

A CI metadata-only probe checked Mojang's official version manifest and Fabric metadata. It found both 26.2 and 26.3 listed as official releases. Fabric metadata had loader entries and exact-suffix Fabric API metadata entries (counts: 255 loader rows for each target; 35 Fabric API rows for 26.2 and 44 for 26.3), but **zero Yarn mapping versions** for either target. Those metadata counts are availability signals only, not a compatibility guarantee. No 26.2/26.3 Gradle target was added, and no AZYRON source build or runtime test passed for either version. Therefore **AZYRON CLIENT V2.5.1 does not support Minecraft 26.2 or 26.3**.

The full metadata probe JSON is available in the CI artifact [azyron-mc26-metadata-probe](https://api.github.com/repos/blazemc125/AzyronClient/actions/artifacts/15727835462/zip). The current source is Yarn-mapped and uses 1.21-era Minecraft/Fabric APIs. Fabric Loader or Fabric API metadata by itself cannot establish source compatibility. A port needs mappings, source/API migration, a successful target-specific Loom build, packaging checks, and runtime testing before support can be claimed.

## Dependency resolution and package rules

The CI matrix refreshes Yarn, Fabric Loader and Fabric API pins from Fabric metadata for each target, then builds with those selected dependencies. `make_mrpack.py` queries Modrinth for Fabric files, verifies each version metadata includes the exact requested Minecraft version and Fabric loader, verifies SHA-1 when supplied, and records the resolved file/version/hash status in a target-specific `*.mrpack.compatibility.json`. Fabric API is required; performance/culling mods are optional and are omitted when there is no exact-target client file. Metadata matching does not certify runtime interoperability among optimizer mods.

## User-facing artifact model

The same AZYRON project and feature set produces one target-specific JAR and `.mrpack` per Minecraft version. These are **not** interchangeable universal JARs; install only the JAR matching the instance's game version. Direct raw `.jar` downloads for all 12 verified targets are listed in the README and [build report](BUILD-REPORT-2.5.1.md), under `azyronclient/downloads/v2.5.1/`; the CI publisher checks archive integrity and embedded target metadata before committing them. Separate GitHub Actions artifacts remain ZIPs containing the JAR, `.mrpack`, and compatibility report. No GitHub release has been created or modified.
