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

## Meta Quest over the LAN

The headset needs HTTPS: the Quest Browser renders the flat app over plain `http://<ip>:8082`, but WebXR only exists in a secure context, so no Enter XR is offered there. Serve with the dev plugin's HTTPS instead (Linux/Fedora box; the plugin is refused on FreeBSD):

    ATLAS_IWSDK_PLUGIN=1 npm run dev:lan

or, faster on the headset, serve the production build:

    npm run build
    ATLAS_IWSDK_PLUGIN=1 npx vite preview --port 8082 --host

Then browse `https://<server-ip>:8082` in the Quest Browser and accept the self-signed-certificate warning once (Advanced → proceed). The IWER emulator never injects on the headset (its activation is localhost-only and it excludes the Oculus browser), so the session is the real runtime. The app requests passthrough (`immersive-ar`) when the device reports support and falls back to `immersive-vr` otherwise.

## Integration suite

Install the browser once with `npx playwright install chromium`. After `npm run build`: `npm run test:integration` (Chromium). For the WebKit pass on macOS: `npx playwright install webkit`, then `node test/integration.mjs --browser=webkit`. The suite serves `dist/` itself, checks the frozen validation counts, all four views against the accepted contract, search, and a bundle budget guard on the eager chunk.

## Following a crossing

Select E01, press **Follow analytification to E02**, switch between **real 2** and **complex 1**, then **Return to E01**. The same walk works from the keyboard (`[` and `]` change the lens, `b` returns), with browser Back and Forward, and in the headset (trigger on the blue arc, right stick for the lens, B to return). A link opens it directly:

    http://localhost:8082/#anchor=E01&focus=E02&crossing=analytify&lane=complex

Three more paths leave E01. **E03** is an integral model: a chosen one, whose generic fiber is E01 again. **E05** and **E06** are cohomology spaces, drawn as plates beside the floors because a vector space has no floor. Under *Choices you supply*, set aside ℚ ⊂ ℂ or the model over ℤ to see what depended on it. *Every dimension near E01* opens the full table. In the Wheel view the card lists what the three visible principles ask of the selected record.

Crossings are proposals read from `docs/review/applications/`, comparisons from `docs/review/comparisons/`. Untick *Proposed crossings and comparisons* under *Evidence shown* to use the viewer without them.

## Comparing two curves

On the E01 card press **Two curves, one shadow?** The curves y² = x³ − x and y² = x³ − 4x stay on the left. Pick an observation with the buttons, on the stage, with `[` and `]`, or with the right stick in the headset. They agree at 3, separate at 5 and agree again at 3. A link opens one directly:

    http://localhost:8082/#anchor=E01&compare=twist&observe=trace-5

**Walk it as a route** shows the same six observations as a path. The curves are two rails that never meet, and the values lie between them: one card where they agree, two where they differ, a broken line where there is none. `←` and `→` move along it, and each stop says what stayed, what was forgotten and what would lead back. You can also pick it from the menu in the Route view. The prime route stays the default there. Add `view=route` to the link to open it directly.

Every value names the claim that states it. The claims are proposals until a person accepts them.

## What kind of object is E

On the E01 card press **What kind of object is E?**. The scaffold makes room for a picture with three kinds of arrow. A dotted line says that something belongs to a class. A thin arrow with a hook says that one class lies inside another. The double arrow forgets the origin O, and it is the only step that changes the object. The switch **O is marked / O is forgotten** sits at the top of the card and on the stage. Without the mark the worked curve y² = x³ − x has eight automorphisms over ℚ, with the mark two. The classes of the bare curve grow around it: genus one, smooth projective curves, finite type, schemes. Two steps show overlaps. Nobody knows whether the second one is empty, so it has a question mark. **order** draws the same classes as a diagram without repeated lines. Sizes and distances mean nothing.

    http://localhost:8082/#anchor=E01&compare=inclusions&observe=forget

## What a point of the classifier means

Select E04 and press **What does a point of the classifier mean?**, or follow the light red line between E04 and E01. That line is for the reader. The map behind it runs from Spec ℚ to E04. The first step explains the line. The next five build a square from this map: the family U that E04 carries, the map f_E that belongs to E, the pullback P, the comparison α that keeps the origin, and the square that gives E back. Four steps look closer, at the three marks of the origin, at the j-line, at one example in numbers and at a larger field. The last five change one thing each, and the picture shows which step breaks and why. Equal j is one of them, and it closes no square. **Walk it as a route** shows the five steps with everything that goes in and comes out.

    http://localhost:8082/#anchor=E04&compare=classifier&observe=tether
    http://localhost:8082/#anchor=E04&focus=E01&compare=classifier&observe=square

## Following E through the Langlands chart

On the E01 card press **E in the Langlands chart**. The global chart opens with two routes from h¹(E) to L(E,s): a solid one through E06 and the newform, a dashed one directly. The buttons, `[` and `]`, the stage and the right stick all step through it. **factor at 5** works out the Euler factor of both curves from the comparison above and sets the coefficient of the newform beside it. That comparison links back here. **empty** explains why nothing stands in the dynamical world. **Walk it as a route** shows the same nine steps in the Route view, where the prime route stays the default.

    http://localhost:8082/#anchor=E01&compare=langlands&observe=factor-5

`npm run test:walkthrough`, `test:branches`, `test:twist`, `test:circuit`, `test:inclusions` and `test:square` run these with a real pointer and keyboard (add `-- --browser=webkit` on macOS). Each one serves `dist/` on a port of its own, so they can run at the same time. A suite stops with an error when another server already answers on its port, because that server may show another build. These six read the claims as if nobody had signed them, so a signature changes no expectation. `npm run test:signed` reads every claim that is not blocked as signed and counts accepted claims only. `npm run capture -- --set=walkthrough`, `branches`, `twist`, `circuit`, `inclusions` or `square` writes the pictures and their numbers to `captures/`.

## XR suite

After `npm run build`: `npm run test:xr`. Opening the app with `#xrtest` makes it install [IWER](https://github.com/meta-quest/immersive-web-emulation-runtime)'s emulated Quest 3 (lazy-loaded; never part of the ordinary path) before the session-mode capability check, exposed as `window.XRTEST.device`. The suite enters the immersive session through `ATLAS_APP.launchXR()` and drives the controllers programmatically: trigger select on an aimed record, squeeze-drag reposition, right-stick lens wheel, clean exit. It also asserts that capability selection picks `immersive-ar` on the Quest 3 profile.
