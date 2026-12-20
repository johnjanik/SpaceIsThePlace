# @atlas/web

The S2 web MVP: the dimension scaffold in true 3D on [@atlas/core](../atlas-core) and the pinned IWSDK stack ([ADR 0001](../../docs/adr/0001-s0-iwsdk-compatibility.md)).

## Run

    cd packages/atlas-web
    npm install
    npm run dev

`npm run dev` first installs and builds `../atlas-core` (a `file:` dependency; npm does not install a linked package's devDependencies, so the script does), then starts Vite on port 8082.

- Default on every platform: the flat 3D path at **http**://localhost:8082.
- XR work: `ATLAS_IWSDK_PLUGIN=1 npm run dev` enables the IWSDK dev plugin (HTTPS at **https**://localhost:8082, accept the self-signed certificate; IWER Quest emulator on localhost). Known limits per the ADR 0001 addenda: refused on FreeBSD by its embedded playwright-core; on macOS the plugin path currently blanks the app in dev (root cause pending, revisit at S4).

`npm run build` produces `dist/`; data from `data/` is bundled at build time, so the output is self-contained.

Planned housekeeping: consolidate the packages under npm workspaces so one root install covers everything.
