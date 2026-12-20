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
