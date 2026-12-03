# AZYRON CLIENT V2.5.1

**AZYRON CLIENT** by **JIGNESH GAMING** — original AZYRON identity, one codebase, one feature set.

## What changed in 2.5.1

- Added the AZYRON PERFORMANCE CENTER, reachable from the in-game AZYRON Mods Menu (Right Shift → **Perf. Center**).
- Added Low-End Device Mode, a Potato profile, one-click low-end boost, settings restore, and FPS / Java heap / process CPU monitors where the runtime exposes them.
- Low-end defaults use Fast graphics, 2-chunk render and simulation distances, minimal particles, 50% entity distance, zero mipmaps and biome blend, smooth lighting/clouds/entity shadows off, VSync off, and a 60 FPS cap. Potato mode caps at 30 FPS.
- Made AZYRON menu animations opt-in by default and reduced background gradient/vignette work. The vanilla Minecraft title screen and its original buttons/layout are left intact; AZYRON screens remain separately accessible.
- Added target-specific Modrinth compatibility sidecars to versioned modpacks. ImmediatelyFast and ModernFix are bundled only if Modrinth reports a compatible Fabric file for that exact Minecraft version. Dynamic FPS is not bundled because AZYRON already provides an unfocused-FPS limiter.

## Minecraft version compatibility

The existing supported versions are Minecraft **1.21 through 1.21.11** (12 separate Loom builds). A CI probe confirmed Minecraft 26.2 and 26.3 are listed as official Mojang releases and Fabric Loader/API metadata exists, but it found **zero Yarn mapping versions** for either. AZYRON source migration and successful 26.x builds/runtime tests do not exist, so 26.2/26.3 are **not supported**.

A single Fabric JAR cannot currently cover all 12 supported game versions reliably because Minecraft and Fabric APIs/mappings differ. CI builds a version-matched JAR and `.mrpack` per supported Minecraft version from the same project/source. Do not place multiple version JARs in one `mods` folder.

## Install

Download the matching artifact ZIP for your Minecraft version from the [verified CI run](https://github.com/blazemc125/AzyronClient/actions/runs/47118893855) (release publishing is intentionally awaiting maintainer approval). Extract the JAR from the ZIP; this is a build artifact, not a GitHub release.

- `azyronclient-2.5.1+mc<version>.jar` → put in that instance's `mods/` folder.
- `azyron-client-2.5.1+mc<version>.mrpack` → import into a Modrinth-compatible launcher. Each package targets only its named Minecraft version and includes the actual compiled client JAR plus only compatible dependencies confirmed by Modrinth for that version.
- `*.mrpack.compatibility.json` → exact dependency compatibility/inclusion report for that package.

Install Fabric Loader for the same Minecraft version and Fabric API; the `.mrpack` includes compatible versions where available.

## Build

```sh
cd azyronclient
./gradlew build -Pmc_version=1.21.11
sh scripts/verify_local.sh
```

The CI workflow builds all 12 supported Minecraft versions (1.21 plus 1.21.1–1.21.11), runs core self-tests, builds target-version modpacks, and uploads per-version JAR/package/report artifacts. The [build report](BUILD-REPORT-2.5.1.md) records the latest successful matrix; the [compatibility report](COMPATIBILITY-REPORT-2.5.1.md) records the 26.x probe. A successful compile does not substitute for in-game or device testing.

## Honest verification limits

No FPS/RAM benchmarks or 2GB/3GB device tests are claimed. The FPS/heap/CPU values are live runtime readings, not benchmark results; CPU and physical-memory data may show unavailable on runtimes that don't expose the relevant management API. Minecraft client launches, long gameplay, mixin behavior, low-memory crash testing and Android/PojavLauncher device testing must still be performed on real installations. See [COMPATIBILITY-REPORT-2.5.1.md](COMPATIBILITY-REPORT-2.5.1.md), [PERFORMANCE-REPORT-2.5.1.md](PERFORMANCE-REPORT-2.5.1.md), and [RELEASE-NOTES-v2.5.1.md](RELEASE-NOTES-v2.5.1.md).
