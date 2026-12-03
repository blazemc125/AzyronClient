# AZYRON CLIENT V2.5.1 — compatibility report

## Build matrix

The existing build workflow retains every previously supported Minecraft Java version and adds no unverified game target.

| Minecraft | Source profile | Status | Notes |
|---|---|---|---|
| 1.21 | legacy | Retained; verify via this commit's CI | Existing target |
| 1.21.1 | legacy | Retained; verify via this commit's CI | Existing target |
| 1.21.2 | legacy | Retained; verify via this commit's CI | Existing target |
| 1.21.3 | legacy | Retained; verify via this commit's CI | Existing target |
| 1.21.4 | legacy | Retained; verify via this commit's CI | Existing target |
| 1.21.5 | legacy | Retained; verify via this commit's CI | Existing target |
| 1.21.6 | legacy | Retained; verify via this commit's CI | Existing target |
| 1.21.7 | legacy | Retained; verify via this commit's CI | Existing target |
| 1.21.8 | legacy | Retained; verify via this commit's CI | Existing target |
| 1.21.9 | modern | Retained; verify via this commit's CI | Existing target |
| 1.21.10 | modern | Retained; verify via this commit's CI | Existing target |
| 1.21.11 | modern | Retained; verify via this commit's CI | Existing target |
| 26.2 | — | **Not supported / not built** | No complete mapping, source migration or API compile verification for this client. Do not infer compatibility from Fabric API/Loader availability alone. |
| 26.3 | — | **Not supported / not built** | No complete mapping, source migration or API compile verification for this client. Do not infer compatibility from Fabric API/Loader availability alone. |

The exact Yarn, Fabric Loader and Fabric API versions for the 12 retained targets are in `gradle/versions/*.properties`; CI refreshes these pins per target before building. The workflow produces a Minecraft-specific JAR and `.mrpack` for each target. A shared source tree does not mean one binary is interchangeable across the 12 game versions.

## Performance-mod packaging

`make_mrpack.py` queries the Modrinth versions endpoint for Fabric and the exact target Minecraft version, verifies downloaded SHA-1 hashes when provided, and writes one `*.mrpack.compatibility.json` alongside each package. The report distinguishes included files, missing optional builds and resolver errors. Core mods which are marked required in the pack list cause packaging to fail if unavailable. ImmediatelyFast and ModernFix are optional candidates, not unconditional dependencies. Dynamic FPS is omitted from the pack to avoid duplicating AZYRON's built-in unfocused-FPS limit.

This is metadata-based compatibility resolution; it is not an in-game launch test and does not certify mixin interoperability.

## User-facing package constraints

The currently verified support line requires one JAR per Minecraft version. Fabric Loader does not automatically select an embedded nested JAR from a universal client archive. The workflow artifacts are version-targeted; do not install two AZYRON builds into one instance. The update does not create a wrapper or falsely label an archive as a universal JAR.
