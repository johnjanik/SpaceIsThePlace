# @atlas/web

The S2 web MVP: the dimension scaffold in true 3D on [@atlas/core](../atlas-core) and the pinned IWSDK stack ([ADR 0001](../../docs/adr/0001-s0-iwsdk-compatibility.md)).

## Run

    cd packages/atlas-web
    npm install
    npm run dev

`npm run dev` first installs and builds `../atlas-core` (a `file:` dependency; npm does not install a linked package's devDependencies, so the script does), then starts Vite on port 8082.

- Default on every platform: the flat 3D path at **http**://localhost:8082.
- LAN serving: `npm run dev:lan` binds 0.0.0.0; browse `http://<server-ip>:8082` from another machine (firewall must allow TCP 8082; use the IP, since Vite blocks unknown hostnames by default; plain http off-localhost is fine for the flat app but not a secure context for WebXR).
- XR work: `ATLAS_IWSDK_PLUGIN=1 npm run dev` enables the IWSDK dev plugin (HTTPS at **https**://localhost:8082, accept the self-signed certificate; IWER Quest emulator on localhost). Known limits per the ADR 0001 addenda: refused on FreeBSD by its embedded playwright-core; on macOS the plugin path currently blanks the app in dev (root cause pending, revisit at S4).

`npm run build` produces `dist/`; data from `data/` is bundled at build time, so the output is self-contained.

Planned housekeeping: consolidate the packages under npm workspaces so one root install covers everything.

## Integration suite

After `npm run build`: `npm run test:integration` (Chromium). For the WebKit pass on macOS: `npx playwright install webkit`, then `node test/integration.mjs --browser=webkit`. The suite serves `dist/` itself, checks the frozen validation counts, all four views against the accepted contract, search, and a bundle budget guard on the eager chunk.
