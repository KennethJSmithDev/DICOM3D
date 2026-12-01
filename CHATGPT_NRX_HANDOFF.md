# DICOM3D — Inline ChatGPT / Codex viewer prototype

**State:** separate prototype branch; mobile handoff initialized; implementation and host qualification NOT RUN.
**Baseline:** main `caec07409cecc937fc3fd108a7b4d589286b363e`.
**Branch:** `prototype/chatgpt-nrx`.
**Doctrine:** [EGEHAR mobile protocol](https://github.com/KennethJSmithDev/EGEHAR/blob/e9a0ff08475d92507c2698f03bfc4a5049fbf7a0/docs/MOBILE_HANDOFF_PROTOCOL.md), ACM.

## Objective

Expose DICOM3D as an interactive, Fab-style 3D viewer rendered directly inside a ChatGPT conversation through an MCP Apps UI resource, eventually callable as @DICOM3D. Use existing DICOM3D renderer and semantic contracts, preferentially NRX WebGPU when qualified, existing WebGL2 fallback otherwise. The result must be interactive inline, not a static image, video, external website link, or full application screenshot. Fullscreen is an optional expansion, not the primary acceptance gate. Codex host compatibility is separate and must be tested, not assumed.

## Ownership and authority

This branch is independent of the active experimental DICOMWeb/I001 campaign and v0.8.0 publication. Do not edit their branches, receipts, runtime, release artifacts or controllers. Preserve all accepted product foundations. Keep prototype-specific changes isolated; no default-branch merge, remote CI dispatch, public deployment, marketplace submission, paid provisioning, real patient data, secrets, or connector health-record transfer without separate authorization. This repository is public; commit public-safe code and evidence only. No external service creation is authorized by this handoff. Health-aware educational composition is a later policy/authority boundary, not permission to send medical data to the widget.

## Known / inferred / unverified

- KNOWN: main contains the React/Three/R3F product and NRX atlas renderer, existing browser fallback, public licensed reference anatomy, semantic selection and contextual learning. Read their exact source and accepted receipts.
- KNOWN: OpenAI documents MCP Apps inline UI resources, tool-to-resource association, structured input/results, interaction bridge, resource CSP and optional fullscreen. See [UI guide](https://developers.openai.com/plugins/build/chatgpt-ui), [quickstart](https://developers.openai.com/plugins/build/app-quickstart), [UI guidelines](https://developers.openai.com/plugins/concepts/ui-guidelines).
- INFERRED: a thin host adapter may reuse the existing renderer, asset resolver and selection path without copying the workstation or renderer.
- UNVERIFIED: actual ChatGPT/Codex host WebGPU, WebGL2, Wasm feature and worker support, CSP, asset transport, memory, mobile/touch interaction, widget persistence/lifecycle, connector onboarding and submission eligibility. Standalone browser success cannot qualify embedded host behavior.

## First boundary: source inventory and minimum inline witness

Read current branch identity, this handoff, README, and only relevant sources:
- `prototypes/alpha/three-prototype/src/main.jsx`
- `prototypes/alpha/three-prototype/src/nrx-atlas/NrxAtlasFrame.jsx`
- `prototypes/alpha/three-prototype/src/nrx-atlas/atlas-gpu.mjs`
- `prototypes/alpha/three-prototype/src/nrx-atlas/atlas-draw-list.mjs`
- `prototypes/alpha/three-prototype/src/renderer-factory.js`
- `prototypes/alpha/three-prototype/src/atlas.js`
- `research/nrx/HANDOFF.md` and relevant accepted receipts.

Follow the actual scene, asset, selection and renderer ownership path. Identify the smallest component and asset subset that preserves source identity and attribution. Inspect current MCP Apps contract; prefer its standard bridge, feature detection and explicit CSP. Do not fork the renderer or embed the entire workstation by default. Do not fetch all anatomy payloads for one structure. Keep graphics state local; return compact stable semantic IDs and source references, not geometry or pixel arrays, to the conversation. Propose one minimal read-only tool (e.g. explore_anatomy) with a UI resource and bounded structured input. Name and implementation remain candidates until source review.

## Acceptance sequence (stop at the first unavailable prerequisite)

1. Source-backed reuse map and exact minimal integration socket.
2. Build/validate minimal UI resource and bridge in a local/disposable test host if available and authorized; label any mock-host evidence explicitly.
3. Actual ChatGPT inline witness with one approved source-backed anatomy region, attribution, rotation/zoom and selection. A static card, external link, local browser or mock host does not pass this gate.
4. Independently test NRX/WebGPU adapter/device creation, actual rendered frames, correct picking and resource disposal. If unavailable, test the existing WebGL2 fallback separately and report the actual renderer. Do not label fallback as NRX.
5. Host semantic round-trip: tool input selects a source identity; user selection returns compact identity and provenance to the conversation. Test stale/invalid selections, mount/unmount and cancellation.
6. Record asset transfer, initial frame latency, frame cadence, active memory where observable and teardown. Bound experiments; report unobservable metrics explicitly.
7. Later, qualify mobile/touch, fullscreen, persisted compact state, and separately Codex. Add approved public imaging or longitudinal synthetic examples only after the core inline boundary passes.

No clinical/diagnostic claim, arbitrary imaging importer, PHI processing, live PACS integration or patient portal replacement in this prototype. Keep the wider DICOM3D roadmap intact.

## Latest receipt — chatgpt-nrx-mobile-01

**Result:** branch initialization and handoff only. Main source identity and renderer path inventory observed via GitHub. All three existing workflow definitions inspected: manual dispatch only. No runtime, build, host or deployment tests performed. No new dependency or implementation selected.

**Next exact action:** mobile Chat reviewer follows this file, verifies branch head and source paths, then records the source-backed reuse map and smallest MCP UI adapter contract. If host testing or executable work is unavailable, record BLOCKED/NOT RUN and the exact next prerequisite rather than launching another controller or inventing success.

**Writeback:** append concise public-safe receipts to this file after meaningful work, with source refs, KNOWN/INFERRED/UNVERIFIED, ownership, change, commands/tests/metrics, limitations and next exact action. Recheck branch head/blob before any write; preserve concurrent changes. No force push. Keep local evidence ownership explicit.

## Latest receipt — chatgpt-nrx-mobile-02 (2026-11-30)

**Result:** Gate 1 source-backed reuse map and candidate minimum adapter contract completed at source-review scope. Gate 2 implementation/build/host testing NOT RUN; executable host prerequisite unavailable in this connector-only continuation. No product/runtime source changed.

**Identity / authority:** reviewed prototype HEAD `aa6afdb9ccd616b960b714ce0de86183070f46ef`, sole parent `caec07409cecc937fc3fd108a7b4d589286b363e` (main); initialization changed only this handoff. Pre-write main `caec07409cecc937fc3fd108a7b4d589286b363e`, experimental `f341111953d180fe19295e3210619f5e2e3c1eca`. All three workflow definitions re-read at pinned HEAD: alpha-audit, iris-durable-preflight, pages-demo are manual dispatch only. No CI, deployment, merges, publication, external services, patient data or active-campaign changes.

### KNOWN — source ownership / reuse map

Paths relative to `prototypes/alpha/three-prototype/`; blob prefixes identify reviewed content at the pinned commit.

| Owner | Existing capability / socket |
|---|---|
| `src/main.jsx` (`34c8b02b`, lines 60–88, 142, 198–202, 255–282) | R3F Canvas, orbit camera and bounds fit, Three WebGPURenderer with forceWebGL and observed backend, scene primitives and semantic owner ray picks, lifecycle and bundle admission. Workstation App is NOT the embed target; camera/scene input wiring currently lives here and needs thin composition/extraction, not a new renderer. |
| `src/nrx-atlas/NrxAtlasFrame.jsx` (`cc0a78ba`) | Reusable R3F child with pointer-transparent native canvas supplied via canvasRef; Three retains input/raycast and scene; draw-list collection plus native frame submission; Three surface hidden after submission, restored on failure/cleanup. Stable onStatus callback required. Submission is not pixel proof. |
| `src/nrx-atlas/atlas-draw-list.mjs` (`2f8556d2`), `atlas-gpu.mjs` (`1eef1324`) | Existing scene/camera-to-draw-list and native WebGPU resource owner; adapter/device/context acquisition, loss and disposal. Reuse unchanged unless a localized test demonstrates a defect. Atlas path is JS direct WebGPU; historical Wasm64/CT NRX is a separate capability. |
| `src/renderer-factory.js` (`c616954f`), `src/RenderCadence.jsx` (`59c82cd0`) | Single-flight renderer initialization and bounded/on-demand scene cadence; reuse with explicit mount/unmount and resize. |
| `src/atlas.js` (`9f48e301`), `src/atlas-presentation.js` (`90ebab44`) | loadBundle(descriptor, signal, directory) independently verifies manifest/GLB hashes, declared bytes and exact owner mapping; pooled owned scene lease; disposeScene releases it. Presentation/visibility and owner selection remain product semantics. loadIndex also eagerly loads sourceNative if present; unnecessary for owner-level witness. |
| `vite.config.js` (`dffd3cde`), `package.json` (`841434c1`) | Existing Vite relative BASE_URL, publicDir:false, React 19.2.7/R3F 9.6.1/Three 0.180.0; asset staging and sandbox CSP/relative URL behavior need explicit qualification. Do not assume the repository asset directory is automatically served. |

`research/nrx/HANDOFF.md` (`bfd8b681`) records scoped historical Wasm64 and hardware WebGPU witnesses, known failures, and local evidence ownership. These do not qualify embedded atlas runtime. README (`2369c3c1`) separates educational reference from acquired images and identifies CC BY 4.0 expanded atlas terms. No historical milestone reopened.

### Candidate minimum fixture — owner-level Aorta

`expanded-atlas/index.json` (`08eb059f`) and `male-classified-vessels.manifest.json` (`c8cf5ca8`) agree on owner `FMA3734`, bundle `classified-vessels`, source elements FJ1931/FJ1932/FJ3411/FJ3413/FJ3427. Manifest identifies DIRECT owner and records 10,188 triangles / 5,416 vertices / 252,240 geometry-buffer bytes. GLB declared 253,488 B; SHA-256 `f8223fa5a508dc542adfc6e34844d66a1d7e8c39b23044bc79f7288242d76a2f`; manifest SHA-256 `e41cb147cbcfa4f25a19ff3d46366921405ff8593cdf5de6f01aa060b172c2d7`. Exact filenames `male-classified-vessels.glb` and `male-classified-vessels.manifest.json`. These are source declarations cross-checked, not fresh binary verification. Existing loader must independently verify actual bytes. No child-part picking claim.

Attribution: BodyParts3D, © The Database Center for Life Science, CC BY 4.0, https://dbarchive.biosciencedbc.jp/en/bodyparts3d/lic.html; retain `expanded-atlas/LICENSE.md` (`122c7e9f`), source manifests, conversion/axis/material change notices and historical provenance. Generalized educational reference, not patient anatomy.

HAR: use a build-generated allowlisted single descriptor from the pinned index plus the original manifest/GLB, not a second atlas catalog or manually re-authored mesh. Existing index is 1,046,231 text characters; sourceNative descriptor declares 7,260,913 B; aorta manifest 545,532 text characters (global hierarchy is present even in this single-owner manifest). Text character counts are not measured transfer bytes. Retain full canonical metadata at source, avoid eager sourceNative load; do not trim or rewrite the hash-bound manifest. Investigate manifest cost only after actual measurement. One owner, one bundle, no imaging payload.

### INFERRED — minimum MCP Apps adapter contract (candidate, not implemented)

- One read-only `explore_anatomy` tool with closed schema `{structureId: "FMA3734"}` for the initial witness; reject unknown fields/IDs. Output schema: catalog revision, ownerId, bundleId, label, source/provenance reference, educational scope. No geometry or pixel arrays in model-visible data. Tool remains useful without UI. Candidate versioned `ui://dicom3d/anatomy-v1.html`, MIME `text/html;profile=mcp-app`, tool `_meta.ui.resourceUri`, readOnlyHint. Resource owns compact HTML/JS/CSS; actual asset origin and delivery must be established before declaring exact CSP; no broad wildcard, external scripts, nested iframe or arbitrary URLs.
- Use standard MCP Apps initialization/tool-input/tool-result notifications and `ui/update-model-context` for intentional semantic selection. Host bridge owns handshake; adapter owns current generation, local camera/zoom and session status; DICOM3D owns scene, semantic IDs and provenance; GPU backend owns buffers. Return only validated compact selection (catalog revision, ownerId, bundleId, source reference) after active-generation check. Reject stale, invalid or unmounted picks; no per-frame host traffic.
- Build small separate R3F root composing existing renderer factory, camera fit/orbit and owner ray-pick path, RenderCadence, loadBundle/disposeScene and NrxAtlasFrame. Try NRX when eligible, then actual Three backend; explicitly test forced WebGL2 and report backend, never silently label Three WebGPU/WebGL2 as NRX. Keep fallback canvas visible until existing transition, verify actual native pixels independently. Abort pending loads, dispose scene/renderer/controls/NRX and bridge on teardown; inspect lifecycle counters including initialization cancellation, not merely final UI.
- Official contract cross-check 2026-11-30: https://developers.openai.com/plugins/build/chatgpt-ui ; https://developers.openai.com/plugins/reference ; https://apps.extensions.modelcontextprotocol.io/api/documents/overview.html . Standard UI resource/bridge and CSP documented; does not establish WebGPU permission, graphics support, asset delivery or Codex inline support.

### Tests / limits / next exact action

PASS (source scope): pinned commit ancestry, file identities, source interfaces, single-owner cross-reference and manual workflow triggers. NOT RUN: asset binary hash, compile, mock host, real ChatGPT/Codex host, pixels/pick, lifecycle, timing, memory, transfer or CSP. One attempted lookup of a conventional public/ directory returned 404; actual Vite configuration disables publicDir. One directory listing could not be parsed; neither establishes missing assets. No new dependencies installed; no runtime evidence created. Connector-only path cannot provide a disposable authenticated UI host or qualified renderer execution; user declined Work handoff in this continuation.

**Next exact action:** in an isolated executable checkout of this branch, inspect existing asset staging and camera/scene wiring; generate a fixture descriptor from the pinned index and verify the original manifest/GLB bytes and license. Implement the smallest separate MCP UI resource and standard bridge with the existing R3F/NRX modules, no workstation edits unless a justified thin extraction is required. Run a local disposable/mock host if available (label mock evidence); bound first run to one owner, one bundle, 120 s startup/build-test checkpoint, record actual build/transfer/frame/lifecycle results and any resource limits. Stop at first unavailable prerequisite. A real authorized ChatGPT inline witness is a separate gate; no external provisioning or CI dispatch. Preserve main, experimental, I001 and v0.8.0 publication. Append receipt here.
