# Experimental mobile continuation — 2026-11-30

**State:** active source-review / bounded prototype handoff; local runtime qualification separate.
**Revision:** mobile-20261130-01. **Writer:** Chat, GitHub connector.
**Base:** main at `caec07409cecc937fc3fd108a7b4d589286b363e`, fast-forwarded from `57e0c3f889d51af5578de8edbb57af0771e33c17`. The prior experimental tip is an ancestor, not discarded. This document is the experimental branch's existing handoff, not a replacement for the owning local controller.
**Doctrine:** [EGEHAR mobile protocol revision 4](https://github.com/KennethJSmithDev/EGEHAR/blob/e9a0ff08475d92507c2698f03bfc4a5049fbf7a0/docs/MOBILE_HANDOFF_PROTOCOL.md).

## Active boundary

Prepare the next connected-imaging integration candidate from the current v0.8.0 product source, preserving accepted NRX, alpha, standalone and IRIS/IPM boundaries. Start with a source-backed inventory of the DICOMweb integration seam; then examine terminology compatibility only as it becomes relevant. This is a prototype investigation, not clinical, production or release qualification.

Read current branch identity, [README](README.md), [roadmap](ROADMAP.md), and the relevant [historical interoperability evidence](docs/INTEROPERABILITY_065.md). Read the existing [NRX handoff](research/nrx/HANDOFF.md) and [alpha handoff](prototypes/alpha/README.md) only for the affected contracts. The historical source-review section below is retained unchanged. Reconcile newer evidence rather than restarting completed experiments.

Upstream source leads: [DICOMweb](https://github.com/intersystems-ib/dicomweb) and [terminology server listing](https://openexchange.intersystems.com/package/iris-terminology-server). Pin actual upstream revisions, inspect licenses, interfaces, tests and dependencies, and establish the smallest reusable seam. Do not assume a working package install demonstrates end-to-end DICOM3D integration or that a terminology API supports every FHIR version.

**Authority:** read-only GitHub/source review, bounded disposable synthetic checks in the current Chat environment when available and expressly authorized by the invoking user, and public-safe handoff/receipt documentation on experimental within the user's authorized scope. No new Codex/Work task, CI dispatch, deployment, registry publication, release, default-branch merge, force push, or local machine mutation. Do not publish private evidence, local-only source, medical data, credentials or unadmitted assets. Current user directions govern; this document does not grant additional permissions.

**Accepted evidence:** v0.8.0 source/release scope in README and the distinct historical NRX and interoperability receipts below. GitHub source inspection cannot establish local fixture state, current GPU/IRIS runtime results or later local qualification. Preserve local ownership; mark inaccessible evidence UNOBSERVED/NOT RUN rather than assuming success or failure. No redundant runtime campaign while another executor owns it.

**Acceptance for this first slice:** exact source refs; current product and upstream data/control path; existing capabilities vs smallest missing socket; proposed adapter boundary with authority/provenance, source identity, geometry and failure requirements; focused tests or explicitly NOT RUN checks. If a synthetic experiment is performed, record actual inputs, commands, outcomes and limits. Do not call it live IRIS/PACS or clinical qualification.

**Next role/action:** Chat reviewer: reconcile the latest available receipts, trace one authenticated discovery/retrieval-to-viewer path from pinned upstream and DICOM3D source, and return one evidence receipt plus the smallest justified next action. Advance only within current user authorization; stop on local-only evidence, budget exhaustion or consequential design/publication decisions. Preserve previously accepted milestones.

**Writeback:** use this existing file and append a concise public-safe result, source identity, limits and next action after meaningful work. Recheck current branch and blob before writing; preserve concurrent work. If writeback is unavailable/unauthorized, return UNSAVED/PENDING. CompDocs registry is derived navigation, not a separate active controller; do not write another repository without authorization.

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
