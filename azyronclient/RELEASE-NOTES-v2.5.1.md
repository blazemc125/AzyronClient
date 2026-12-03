# AZYRON CLIENT V2.5.1 — release notes

**Client:** AZYRON CLIENT · **Developer:** JIGNESH GAMING · **Build version:** 2.5.1

## Performance and UI

- New AZYRON PERFORMANCE CENTER gathers profile, FPS boost, render/simulation distance, particles, entity distance, animation, background FPS, and restore controls in one panel.
- Added LOW_END and POTATO profiles. LOW_END uses Fast graphics; 2/2 render/simulation chunks; minimal particles; 50% entity distance; zero mipmaps and biome blend; smooth lighting, clouds, entity shadows and VSync off; 60 FPS cap. POTATO uses the same conservative graphics and a 30 FPS cap.
- Default new configurations select LOW_END, disable AZYRON menu animation effects, enable low particle mode, and limit aura intensity. Existing user config is preserved and remains editable.
- Live FPS and Java heap readouts are included; process CPU and total physical-memory guidance are shown only when the runtime exposes those metrics. Memory guidance is advisory and never changes JVM allocation.
- Restored the vanilla Minecraft title screen by removing the title-screen replacement. AZYRON settings remain available through the Right Shift Mods Menu.
- Reduced default custom-screen background work and made decorative animation opt-in.

## Compatibility and packaging

- Preserves the existing 12 build targets: Minecraft 1.21, 1.21.1–1.21.11.
- Adds per-target modpack dependency sidecars. ImmediatelyFast and ModernFix are optional and included only when an exact-game-version Fabric file is published; internal Dynamic FPS is used instead of bundling a duplicate.
- Version-specific JARs and `.mrpack`s are produced from the same AZYRON CLIENT project and source. A single binary covering all 12 game releases is not claimed.
- Minecraft 26.2 and 26.3 are official Mojang releases and Fabric Loader/Fabric API metadata exists, but the CI metadata probe found no Yarn mappings for either target. No AZYRON 26.x build or runtime test has succeeded; they remain unsupported and are not advertised as compatible.

## Verification and publishing

- CI core self-tests and all 12 target builds passed in GitHub Actions run [47117706091](https://github.com/blazemc125/AzyronClient/actions/runs/47117706091).
- A successful build verifies compilation/package construction only. No Minecraft client launch, long-play session, low-memory stress run, Android device test or real FPS benchmark is claimed by this release.
- No GitHub release is created or existing release asset overwritten as part of this update. Release publication requires the maintainer's approval.
