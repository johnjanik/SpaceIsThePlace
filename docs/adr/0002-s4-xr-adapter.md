# ADR 0002 · S4 kickoff: XR session and input adapter

**Date:** 20 December 2026 · **Status:** accepted (first S4 increment) · [Work plan S4](../WORK_PLAN.md) · [ADR 0001](0001-s0-iwsdk-compatibility.md) · [Design freeze](../DESIGN_FREEZE.md)

## Scope of this increment

The desktop app is untouched (the S2 suite stays green); XR capability is additive, per the work plan. Implemented in `packages/atlas-web`:

- **Session lifecycle.** IWSDK offers the session; on `sessionstart` the controllers and the spatial panel appear, on `sessionend` they vanish and the desk model reframes. The frame loop moved off `requestAnimationFrame` onto a renderer-driven ticker (an `onBeforeRender` hook object), because window rAF does not fire inside immersive sessions; wheel tweens, tile lerps and XR input polling all ride the same tick in both modes.
- **Controller input, mapped to the frozen semantic commands.** Trigger select raycasts from the controller's target ray into the active view's pickables, the same dispatch the mouse uses (the pick path was refactored to be shared). Squeeze-and-drag repositions the active desk model; both grips scale it; both are clamped (scale 0.35 to 3, position boxed), satisfying the safe bounded resize/reposition requirement. Right thumbstick turns the lens wheel in the wheel view; the A button recenters. No locomotion, by design.
- **Spatial inspector panel.** A world-fixed canvas panel billboards toward the viewer and mirrors the HTML inspector on every selection, so records read in-headset without the DOM sidebar.

## Verified in the emulator (IWER via the opt-in dev plugin, Linux container)

`immersive-vr` reported supported; the injected Enter XR control starts a presenting session headlessly; a pointer click during the session does not fault; `session.end()` recovers to the flat app with state intact; zero page errors; the 14-check flat suite unaffected.

## Not verified here (planned)

Real Quest Browser (passthrough `immersive-ar` session mode via `WorldOptions.xr`, comfort, haptics, hand tracking), controller interactions under real tracking, the macOS dev-plugin diagnosis (ADR 0001 addendum 2), spatial UIKit panels replacing the canvas panel, and performance against the 72 Hz budget. Note: the dev plugin's emulator UI attempts a cdn.jsdelivr.net fetch that this container blocks; the emulator functions regardless.

## Decision

The adapter pattern stands: all XR input funnels into the same four semantic commands and the same pick dispatch as desktop, with no mathematics in the XR layer. Next S4 steps: programmatic controller tests through IWER's API, passthrough session mode behind a capability check, and spatial panels.

---

## Addendum 1 (20 December 2026): passthrough capability selection and the programmatic XR suite

**Session mode.** Boot now probes `navigator.xr.isSessionSupported('immersive-ar')` before `World.create` and passes `xr: { sessionMode }` accordingly: passthrough (`SessionMode.ImmersiveAR`) where the device reports it (Quest 3 class), `ImmersiveVR` otherwise; the flat desktop path is unchanged (the probe simply fails closed). The scene sets no background and IWSDK's dome/environment features stay off, so passthrough has nothing to occlude it; confirming real-world blending remains a real-device acceptance item.

**Programmatic XR suite (`npm run test:xr`, committed as `test/xr-emulated.mjs`).** The app gained a hash-gated harness: opened with `#xrtest`, `main.ts` lazy-imports `iwer` (now a direct devDependency; the chunk never loads otherwise), installs an emulated Quest 3 with `forceInstall: true` (headless Chromium ships a stub `navigator.xr` that would otherwise make `installRuntime` skip), and exposes `window.XRTEST.device`. New `ATLAS_APP` hooks: `xrMode`, `launchXR()` (routes through IWSDK's `world.launchXR`), `tilePos(id)`. The suite serves `dist/` itself (port 8098) and asserts nine checks: harness installed; capability selection picked `immersive-ar` under the Quest 3 profile; `launchXR` presents; a trigger press on a controller parked 0.18 m in front of record A05 (default −Z aim) selects exactly A05 through the shared pick dispatch; a squeeze-drag of 0.3 m moves the model 0.3 m (tile world positions follow); the right stick advances the lens wheel θ; `session.end()` recovers with state intact; zero page errors. All nine passed in-container, alongside the unchanged 14-check flat suite. XR interactions are now CI-testable without the dev plugin.

**Quest over the LAN.** The user confirmed the app loads in the Quest Browser over plain-http LAN, which is the flat path only: WebXR needs a secure context off-localhost. The README now documents the headset path: `ATLAS_IWSDK_PLUGIN=1 npm run dev:lan` (or `vite preview --host` on a build) for the plugin's self-signed HTTPS, accepted once in the headset; IWER never injects there (localhost activation + Oculus-browser exclusion), so the real runtime serves the session.

**Still open.** Real-device acceptance (passthrough blending, comfort, haptics, hand tracking, 72 Hz), spatial UIKit panels, macOS dev-plugin diagnosis.
