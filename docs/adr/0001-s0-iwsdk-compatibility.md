# ADR 0001 · S0 compatibility spike: IWSDK 1.1.0 + Vite

**Date:** 20 December 2026 · **Status:** accepted · [Work plan 3.1](../WORK_PLAN.md) · [Design freeze](../DESIGN_FREEZE.md) · Spike code and lockfile: [spike/s0-iwsdk](../../spike/s0-iwsdk)

## Context

The work plan pins Meta Immersive Web SDK 1.1.0, Three.js 0.185 via Meta's super-three build, Vite with the IWSDK dev plugin, HTTPS on port 8081, and demands verification of the actual manifests against the pinned release before any build (Gate S0), with no silent change of requested pins.

## Verified facts (npm registry and installed packages, 2026-12-20)

- `@iwsdk/core@1.1.0` exists and installs; upstream latest is 1.2.0 with 1.3.0-rc on next. The 1.1.0 pin is honored unchanged.
- The renderer resolution is exactly as suspected: core depends on `"three": "npm:super-three@0.185.0"`, and the package README requires the **application manifest to repeat the alias and add an `overrides` block** so no dependency can introduce a second Three.js instance. The spike manifest does both; the lockfile resolves a single `three` at super-three 0.185.0.
- `@iwsdk/vite-plugin-dev@1.1.0` exists in lockstep with core; peer `vite ^7.0.0` (locked here at 7.3.8). It bundles `@vitejs/plugin-basic-ssl` (cached self-signed certificate, no OS trust changes) and the IWER device emulator (`@iwer/devui`; devices include metaQuest3; activation on localhost by default; `injectOnBuild` false, so production output is untouched).
- Container toolchain: Node 22.23.5, npm 10.9.9, TypeScript locked 5.9.3 under `strict` plus `noUncheckedIndexedAccess`.

## What ran

| Check | Result |
|---|---|
| `npm install` with pinned manifest | Clean; lockfile committed |
| `tsc --noEmit`, strict | Pass |
| `vite build` (production) | Pass; main chunk 6.61 MB (1.69 MB gzip) plus a 660 kB font chunk, see consequences |
| Ordinary-browser flat path: `dist/` served over plain HTTP into headless Chromium, no XR session | `World.create` resolves, scene renders (five pillars and orb verified by screenshot), zero page errors: the work plan's same-codebase ordinary-3D requirement holds |
| Dev server with emulator: `vite --port 8081`, self-signed HTTPS | Page loads, IWER runtime injected, IWSDK offers the Enter XR button, zero page errors |

## Not verified in this container (planned, per the work plan)

Real Quest Browser passthrough and comfort, iPad Safari touch acceptance, hand tracking, entering the emulated XR session headlessly, FreeBSD host compatibility.

## Decision

Gate S0 passes for the pinned combination `@iwsdk/core@1.1.0` + `three:npm:super-three@0.185.0` (with overrides) + `@iwsdk/vite-plugin-dev@1.1.0` + Vite 7 (locked 7.3.8). S1 proceeds: atlas-core as pure TypeScript against [schema 0.1.0](../../data/schema/SCHEMA.md) with no renderer imports, the prototype self-checks becoming its regression fixtures. The alias-plus-overrides manifest pattern is mandatory for every future package in the workspace.

## Addendum, 20 December 2026: FreeBSD finding

The owner's FreeBSD host confirmed the work plan's flagged risk: `@iwsdk/vite-plugin-dev` embeds playwright-core, whose registry throws `Unsupported platform: freebsd` at module load, killing `vite dev` at config time. Resolution: atlas-web loads the plugin conditionally (skipped on FreeBSD or with `ATLAS_NO_IWSDK_PLUGIN=1`, and any load error is caught), falling back to a flat dev server on plain http, which localhost still treats as a secure context. Both paths build and run; the emulator and development HTTPS require a platform playwright-core supports. A blocked esbuild postinstall under npm allowScripts policies is harmless: the binary arrives via the platform optional dependency.

## Addendum 2, 20 December 2026: macOS dev-plugin finding; plugin now opt-in

On the owner's macOS host, `vite dev` with the plugin served a page whose app module never evaluated (empty controls, no boot stamp) in two browsers, while `ATLAS_NO_IWSDK_PLUGIN=1` behaved perfectly; the same plugin-active dev setup works in the Linux container, and browser-console data from the Mac is still pending, so the root cause is unassigned. Decision: the plugin is now opt-in everywhere (`ATLAS_IWSDK_PLUGIN=1`, still refused on FreeBSD), flat http dev is the uniform default on all platforms, and the macOS plugin path is a named S4 work item to be diagnosed with console output and against plugin 1.2.0.

## Addendum 3, 20 December 2026: S2 bundle and browser status

Measured on the S2 app: the eager payload is the entry chunk at 5.6 MB (1.38 MB gzip) plus three at 1.10 MB (335 kB gzip); fonts (about 4 MB across seven families), the MSDF worker and Havok physics (2.1 MB wasm) load lazily and are never fetched by the current views. A manualChunks rule that groups @iwsdk/@pmndrs/uikit modules must not be used: it drags those lazy chunks into the eager bundle. The committed integration suite (packages/atlas-web/test/integration.mjs, Chromium and WebKit via a --browser flag, with an 8 MB eager-chunk budget guard) is the regression fence; deeper pruning of the entry chunk needs upstream feature-level splitting in @iwsdk/core and is deferred to S4 alongside device frame-budget measurements. WebKit and iPad passes run on the owner's macOS hardware (npx playwright install webkit), since this container has no WebKit build.

## Consequences and risks

- The default feature surface is heavy: the production bundle carries physics (Havok), UIKit and fonts the atlas does not yet use. S2 must code-split (`manualChunks`), enable only needed features in `World.create`, and re-measure against the frame budgets in the work plan. The 6.6 MB chunk is a finding, not a verdict.
- Upstream moves fast (1.2.0 released, 1.3.0 in rc). The pin stays until a dated amendment under the design freeze; revisit at S4 against real-device results.
- Cosmetic: `@drawcall/uikitml` ships sourcemaps pointing at missing sources, producing dev-server warnings only.
