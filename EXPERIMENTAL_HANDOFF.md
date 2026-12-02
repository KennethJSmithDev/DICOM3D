# Experimental mobile continuation — 2026-11-30

**State:** active source-review / bounded prototype handoff; local runtime qualification separate.
**Revision:** mobile-20261201-03. **Writer:** Chat, GitHub connector.
**Base:** main at `caec07409cecc937fc3fd108a7b4d589286b363e`, fast-forwarded from `57e0c3f889d51af5578de8edbb57af0771e33c17`. The prior experimental tip is an ancestor, not discarded. This document is the experimental branch's existing handoff, not a replacement for the owning local controller.
**Doctrine:** [EGEHAR mobile protocol revision 4](https://github.com/KennethJSmithDev/EGEHAR/blob/e9a0ff08475d92507c2698f03bfc4a5049fbf7a0/docs/MOBILE_HANDOFF_PROTOCOL.md).

## Active boundary

Prepare the next connected-imaging integration candidate from the current v0.8.0 product source, preserving accepted NRX, alpha, standalone and IRIS/IPM boundaries. Start with a source-backed inventory of the DICOMweb integration seam; then examine terminology compatibility only as it becomes relevant. This is a prototype investigation, not clinical, production or release qualification.

Read current branch identity, [README](README.md), [roadmap](ROADMAP.md), and the relevant [historical interoperability evidence](docs/INTEROPERABILITY_065.md). Read the existing [NRX handoff](research/nrx/HANDOFF.md) and [alpha handoff](prototypes/alpha/README.md) only for the affected contracts. The historical source-review section below is retained unchanged. Reconcile newer evidence rather than restarting completed experiments.

Upstream source leads: [DICOMweb](https://github.com/intersystems-ib/dicomweb) and [terminology server listing](https://openexchange.intersystems.com/package/iris-terminology-server). Pin actual upstream revisions, inspect licenses, interfaces, tests and dependencies, and establish the smallest reusable seam. Do not assume a working package install demonstrates end-to-end DICOM3D integration or that a terminology API supports every FHIR version.

**Authority:** read-only GitHub/source review, bounded disposable synthetic checks in the current Chat environment when available and expressly authorized by the invoking user, and public-safe handoff/receipt documentation on experimental within the user's authorized scope. No new Codex/Work task, CI dispatch, deployment, registry publication, release, default-branch merge, force push, or local machine mutation. Do not publish private evidence, local-only source, medical data, credentials or unadmitted assets. Current user directions govern; this document does not grant additional permissions.

**Accepted evidence:** v0.8.0 source/release scope in README and the distinct historical NRX and interoperability receipts below. GitHub source inspection cannot establish local fixture state, current GPU/IRIS runtime results or later local qualification. Preserve local ownership; mark inaccessible evidence UNOBSERVED/NOT RUN rather than assuming success or failure. No redundant runtime campaign while another executor owns it.

**Acceptance for this first slice:** exact source refs; current product and upstream data/control path; existing capabilities vs smallest missing socket; proposed adapter boundary with authority/provenance, source identity, geometry and failure requirements; focused tests or explicitly NOT RUN checks. If a synthetic experiment is performed, record actual inputs, commands, outcomes and limits. Do not call it live IRIS/PACS or clinical qualification.

**Next role/action:** Chat reviewer: reconcile the owning local DICOMweb H000 qualification receipt against the pinned source seam in the latest receipt below. Do not duplicate active local runtime work. Advance only within current user authorization; preserve accepted milestones.

**Writeback:** use this existing file and append a concise public-safe result, source identity, limits and next action after meaningful work. Recheck current branch and blob before writing; preserve concurrent work. If writeback is unavailable/unauthorized, return UNSAVED/PENDING. CompDocs registry is derived navigation, not a separate active controller; do not write another repository without authorization.


## Latest receipt — mobile-20261130-02 / DICOMweb source seam

**Result:** source trace complete at prototype/source-review scope; runtime and integration qualification NOT RUN here. Reviewed DICOM3D `adff4c43a406c136b5fb744dc1e441dc42863dd4` (product baseline `caec07409cecc937fc3fd108a7b4d589286b363e`) and upstream [dicomweb](https://github.com/intersystems-ib/dicomweb/tree/a534a476612c9f5b4e439288bfb69e219eb11f4a) `a534a476612c9f5b4e439288bfb69e219eb11f4a`, module 0.7.0, MIT license, IRIS for Health >=2024.1, IPM WebApplication support. No source transplant, runtime invocation or product promotion.

**KNOWN — upstream path:** authenticated IRIS /dicomweb webapp (module.xml, AutheEnabled=32) -> DICOMWeb.REST.Dispatch (allowlisted route grammar, Accept/query preservation, no client Authorization/cookie forwarding) -> DICOMWeb.Service.Inbound.SendRequestSync -> DICOMWeb.Operation.HTTP.Send -> DICOMWeb.Client.Send (configured PACS root, environment service credentials, TLS server identity checking, redirects disabled) -> Orthanc/PACS HTTP. Status, selected headers and binary response return through the same chain. The existing [integration test](https://github.com/intersystems-ib/dicomweb/blob/a534a476612c9f5b4e439288bfb69e219eb11f4a/tests/integration.mjs) exercises anonymous 401, QIDO UID query and WADO single-instance multipart retrieval, exact file SHA-256 in HTTP mode, metadata/BulkDataURI, frame bytes and 404. Its DIMSE branch tests UID/pixel preservation, not identical Part 10 serialization. Tests are present, not rerun.

**KNOWN — current DICOM3D path:** [preview-static](scripts/preview-static.mjs) optionally loads the loopback H000 route; [live-h000-ct](scripts/live-h000-ct.mjs) already owns authenticated retrieval, pinned TLS and fixed IRIS I001 endpoint allowlist, correlation header, Orthanc instance-handle inventory, exact object size/hash and pinned pixel-span extraction, per-frame and volume digests, request origin/method constraints, bounded concurrency and cancellation. [LocalStudyPanel](prototypes/alpha/three-prototype/src/imaging/LocalStudyPanel.jsx) GETs descriptor/pixels with Basic auth, same-origin/no redirect/no cache and bounded reads; it calls [verifyVolume](prototypes/alpha/viewer/src/verified-volume.mjs) -> optional imaging module registry -> classic CT admission and [imaging-core](prototypes/alpha/viewer/src/imaging-core.mjs) spatial/identity/hash validation. On success main.jsx receiveLocal selects the verified local-study mode; LocalStudyScene transforms source frame corners into model metres, draws original-value-derived RGBA and disposes resources. This is distinct from the public H000 CT+SEG and native NRX rendering path, and does not grant live SEG or whole-volume NRX parity. Existing native-image and FHIR modules are neighboring capabilities, not new active tasks.

**INFERRED — smallest socket (THIN_ADAPT candidate only):** keep existing verified-volume descriptor/pixel admission, TLS/auth ownership, source geometry and viewer unchanged. Introduce or reuse a configured read-only QIDO/WADO producer upstream of the pinned H000 packet boundary, mapping admitted Study/Series/SOP UIDs to single-instance retrieval; validate returned MIME and exactly one bounded DICOM part before the existing exact-byte/hash/pixel-span path. Existing I001 endpoint uses Orthanc handles, raw application/dicom and X-I001-Correlation; WADO uses UID path + multipart/related and does not establish that custom header. Do not relax the existing checks or pass multipart bytes into the raw parser. Keep transport-specific correlation and authorization in the adapter; reject mismatched/missing/duplicate identities, wrong MIME/transfer syntax, truncation, redirects, foreign endpoints and stale generations. HTTP-only exact-byte H000 is the first candidate; DIMSE reserialization needs its own source-versus-retrieval provenance policy, not weaker hash checks. No generic importer, new renderer, FHIR/terminology expansion, STOW, credential persistence or alternate production chosen here.

**HAR:** transport owns endpoint/credentials and handle-to-UID mapping; viewer receives only verified source UIDs, per-frame identities/hashes, affine/calibration and stored-value payload. For H000, the decoded 103 x 512 x 512 x 2 payload is 54,001,664 bytes; fixed current producer allocates a volume and one bounded original object at a time, while browser reads an exact-size pixel buffer and verifies frame digests. These are source-derived sizes, not measured peak memory or speedup. Preserve these bounds and measure any multipart overhead at the adapter before adopting it.

**Verification / limits:** GitHub branch comparison, immutable source refs, directory listings and source/test inspection performed; code search returned no matches and was replaced by direct contents reads. All three repository workflows are manual-dispatch only at reviewed source; no CI dispatched. Existing test-verified-volume.mjs and upstream integration.mjs identified; neither executed here. No live IRIS, Orthanc, GPU, local fixture, package install or clinical claim. Current local evidence remains owned by the local qualification controller; no new duplicate runtime campaign. Historical interoperability/NRX receipts preserved. Documentation alone is not a new acceptance gate.

**Next exact action (Chat reviewer):** reconcile the existing local DICOMweb H000 qualification receipt (or its screened summary) against this pinned QIDO/WADO-to-verified-volume seam; inspect only the existing producer/adapter evidence for the raw-versus-multipart and UID/correlation boundary, then record PASS/PARTIAL/BLOCKED at its actual scope. Do not start another runtime campaign or implement a competing adapter while the local owner is active. If the receipt is inaccessible, mark that boundary BLOCKED/UNOBSERVED and preserve this source review.

## Documentation reconciliation — mobile-20261201-03

**Result:** documentation-only reconciliation on experimental, based on `f341111953d180fe19295e3210619f5e2e3c1eca`. Current roadmap distinguishes released v0.8.0, proposed v0.9.0 connected imaging and the separate beta installation/recovery objective; no milestone promotion or version change. The two historical alpha installation/download documents now distinguish the published [Open Exchange listing](https://openexchange.intersystems.com/package/DICOM3D) (displayed v0.8.0 on 2026-12-01) from independently unverified exact registry artifact resolution. Historical release artifacts and hashes unchanged.

**Ownership:** operator retired AIHub-Contest-Build (`8631beab6717b1508aa86437c68f4acbe5ea083a`) from active DICOM3D development; its successor [DICOM3D_AI](https://github.com/KennethJSmithDev/DICOM3D_AI) is independent. At its observed main `bdeae01573d32d3ee446cdb508a4bdec9e425b87`, Build154 native source, fixtures, model configuration, Compose and selection schema match the former branch's Git identities; frontend/scripts differ. No merge back into DICOM3D or physical ref deletion performed. Optional AI authentication/provider integration remains separate from Core and MCP tool access; no new published support claim.

**Scope:** preserve all active DICOMweb/I001 and NRX boundaries; no CI, source or distribution changes, main update, provider authentication, runtime or registry tests. The previous DICOMweb receipt's next exact action remains unchanged. This documentation reconciliation is not acceptance of a new runtime milestone.

---

## Preserved historical handoff

> Historical source-review handoff. Public `main` and `experimental` now include the released v0.7.0-alpha.1; use the [current README](README.md), [downloads](docs/DOWNLOADS_070_ALPHA.md) and [roadmap](ROADMAP.md). Earlier checkpoint and qualification boundaries below are preserved, not silently promoted.

# NRX and DICOM3D v0.7.0-alpha.1 — independent review

This branch is the temporary public **source-review home** of NRX research and the Three.js / React Three Fiber alpha. The operator authorized this destination on 2026-11-06. It is not a release, Pages deployment, replacement of the installed application, or production renderer certification.

Start here on mobile, then read:

1. [NRX research handoff and capability matrix](research/nrx/HANDOFF.md).
2. [Alpha status and asset boundary](prototypes/alpha/README.md).
3. [Exact source manifest](research/nrx/SOURCE_MANIFEST.json), [fresh witness](research/nrx/evidence/FRESH_WITNESS.json), and [measured resources](research/nrx/evidence/RESOURCES_AND_INTEGRITY.json).
4. [Independent review prompt](research/nrx/REVIEW_PROMPT.md).

The root README is the established public-product document and is intentionally preserved for the next reviewer to reconcile. It does **not** describe this entire research branch. Product identity: **an open-source interactive anatomy and medical imaging platform**.

The existing `main` product snapshot is preserved as the base. Research is under `research/nrx/`; alpha source is under `prototypes/alpha/`. The separately owned AI Hub checkout and local history are untouched. Earlier `experimental` history is retained as a parent of the handoff commit; no force push or history deletion is needed.

## What actually passed

- Fresh genuine Wasm64 compilation of the native CT and editable-field targets. Both binaries reproduce the accepted historical SHA-256 values.
- Fresh headed Edge on RX 7900 XT: native WebGPU H000 rendering, source-linked selection, smooth reference surface, actual brush/undo controls, learning inspection, and zero owned native/bridge/pending resources at close.
- The alpha's separate local pass covered beginner contextual Learn, male/female reference contexts, H000 accumulation, eight-second materialization, explicit Skip/reduced motion, and teardown at the recorded scopes.

## What this branch is not

No patient scans or reports, private DICOMs, raw restricted evidence, service credentials, or installed runtime is included. The expanded BodyParts3D atlas and HRA delta ship on this branch under CC BY 4.0. DICOM3D code is Apache 2.0. Broader atlas completeness, arbitrary organ segmentation, whole-scan NRX tissue reconstruction, live IRIS admission, and clinical accuracy are not established.

Public-safe captures below come from the identified local witnesses, not a deployed alpha.

![NRX native study](research/nrx/evidence/study.png)
![Alpha female reference and learning](prototypes/alpha/evidence/female-learn.png)
![Alpha H000 accumulation, build 3 witness](prototypes/alpha/evidence/h000-accumulation.png)
