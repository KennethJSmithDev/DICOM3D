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
