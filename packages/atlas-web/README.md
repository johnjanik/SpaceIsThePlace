# @atlas/web

The S2 web MVP: the dimension scaffold in true 3D on [@atlas/core](../atlas-core) and the pinned IWSDK stack ([ADR 0001](../../docs/adr/0001-s0-iwsdk-compatibility.md)).

## Run

    cd packages/atlas-web
    npm install
    npm run dev

`npm run dev` first installs and builds `../atlas-core` (a `file:` dependency; npm does not install a linked package's devDependencies, so the script does), then starts Vite on port 8082.

- **macOS / Linux**: the IWSDK dev plugin is active: open **https**://localhost:8082 and accept the self-signed certificate; the IWER Quest emulator is injected on localhost.
- **FreeBSD**: the dev plugin is skipped automatically (its embedded playwright-core refuses the platform; see the ADR addendum): open **http**://localhost:8082 for the flat 3D path. Emulator and dev HTTPS need a supported platform; the production build is unaffected.
- `ATLAS_NO_IWSDK_PLUGIN=1 npm run dev` forces the flat path anywhere.

`npm run build` produces `dist/`; data from `data/` is bundled at build time, so the output is self-contained.

Planned housekeeping: consolidate the packages under npm workspaces so one root install covers everything.
