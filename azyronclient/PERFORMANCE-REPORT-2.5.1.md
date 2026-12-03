# AZYRON CLIENT V2.5.1 — performance report

## Changes in source

- Added LOW_END defaults: Fast graphics, 2 render chunks, 2 simulation chunks, 60 FPS cap, minimal particles, 50% entity distance, zero mipmaps, zero biome blend, smooth lighting off, clouds off, entity shadows off and VSync off.
- Added POTATO with a 30 FPS cap and the same conservative distances/effects.
- New configs use LOW_END, AZYRON menu animations off, reduced aura intensity and low-particle mode. Existing config files are not overwritten with defaults.
- Added an AZYRON PERFORMANCE CENTER with FPS, Java heap used/maximum and process CPU (when supported) readouts. The physical-memory based launcher allocation recommendation is explicitly advisory; the client never changes JVM memory arguments.
- Custom screen background gradient/vignette work was reduced. Glow and star effects are disabled unless the user enables AZYRON animations.
- No continuous worker threads were added. The existing client tick handlers remain isolated so a feature failure is logged without terminating the game tick.

## Measurements and device testing

**No measured benchmark results are available for this update.** No 2GB/3GB phone, desktop gameplay session, or low-memory stress environment was accessible during this change. FPS, heap and CPU readings in the UI are live telemetry only; they are not evidence of a before/after improvement. The advertised 30/60 FPS values are profile caps, not achieved-FPS promises.

## Remaining test work

- Capture repeatable before/after FPS, frametime, process RAM and CPU readings on the same hardware/world/settings.
- Test 2GB and 3GB RAM devices (including PojavLauncher where used); validate JVM heap recommendations against real Android memory pressure.
- Test long play, world entry/exit, reconnect, cosmetics, HUD, screenshots, mod manager and config persistence.
- Confirm that Sodium, Lithium, FerriteCore, Entity Culling, More Culling, ImmediatelyFast and ModernFix resolve and launch together for every target where the per-version compatibility sidecar includes them.
- Inspect crash logs and mixin application on each actual runtime. CI compilation alone does not prove these runtime behaviors.
