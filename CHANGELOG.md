# Changelog

## 0.8.5 — Modular Platform Packaging (development candidate)

Unreleased candidate on `main`. Replace the 0.8.0 single-package/external-provisioner packaging experiments with native IPM dependency ownership: a headless `dicom3d-core`, replaceable `dicom3d-frontend`, semantic anatomy/imaging payload modules and a tiny top-level `dicom3d` composer. Backend FHIR source/study binding moves from the frontend entry class into Core. A fresh local stock-IPM qualification resolved all 12 modules from one top-level load, matched all 124 package-owned frontend files exactly, enforced Core dependency protection and passed dependency-safe teardown. Fresh headed Edge/WebGL2 rendering from the exact committed package-owned frontend bytes also passed representative startup, anatomy, H000 imaging, responsive-layout and teardown gates. Largest measured package: `dicom3d-imaging-reference` at 42,275,494 TGZ bytes / 56,367,328 Base64 bytes. Hosted registry publication/readback and fresh registry-consumer resolution remain separate gates. See [architecture](docs/IPM_085_ARCHITECTURE.md), [install candidate](docs/INSTALL_085.md), [IPM qualification](docs/receipts/2026-12-12-ipm-085-modular-qualification.md) and [visible-render qualification](docs/receipts/2026-12-12-ipm-085-visible-render.md).

## 0.7.0-alpha.1 — Anatomy & Imaging Foundation

The Three.js/R3F alpha's expanded source-native anatomy, H000 CT/SEG presentation, contextual learning and materialization have separately recorded local static/Core/IPM qualification. See [release notes](docs/RELEASE_NOTES_070_ALPHA1.md), [exact downloads](docs/DOWNLOADS_070_ALPHA.md) and [acceptance boundaries](docs/RELEASE_070_ALPHA_ACCEPTANCE.md). Publication and Pages dispatch require separate operator approval; v0.6.5 remains the preserved stable rollback. No native installer, live PACS/organ-segmentation provider, registry update or installed migration/rollback is implied.

## 0.6.5 — published October 28, 2026

The [GitHub v0.6.5 release](https://github.com/KennethJSmithDev/DICOM3D/releases/tag/v0.6.5) provides the Safe Demo ZIP and Core source ZIP. The Core archive is source, not a built runtime. Exact download identities and the distinction between publication, historical manifest flags and qualification are recorded in [release notes](docs/RELEASE_NOTES_065.md).

[Pages deployment 40733714771](https://github.com/KennethJSmithDev/DICOM3D/actions/runs/40733714771) subsequently completed successfully on October 28 for `e8164dbde83d85f24ca997c6ae989626d46f9b2f`; this workflow result is not fresh browser or payload-readback qualification. No v0.6.5 installer, built Core ZIP, live IRIS/Orthanc adapter or clinical capability is established by this publication; registry listing/link observations are recorded separately in [distribution guidance](docs/INSTALL_065.md).

### Historical 0.6.5 private-candidate preparation — October 28, 2026

The following preparation entry is preserved; its candidate wording is not current publication status.

Integrated accepted386male/380female source-backed anatomy, verified classicCT admission, generation-safe Babylon lifecycle, source-aware OpenStudy entry and bounded accumulated H000CT/SEG presentation. Separate Core/reference and curated offlineSafeDemo artifacts; no liveIRIS/PACS distribution, native renderer migration, installer/OEX publication or clinical claim. Exact qualification is bound by externalRC receipts.

## v0.6.0 Safe Demo follow-on — curated H000 profile

- Explicit `curated-h000` web build over the existing reference/study workstation; generalized anatomy remains the initial view.
- Five owner-admitted unchanged CT/SEG research files with exact path/size/hash guards, lazy explicit loading, source credits and TCIA policy access.
- Current admission is separate from preserved historical source metadata. No CT screenshot, arbitrary import, private connection or new geometry is admitted.
- Default Core/native frontend remains reference-only. Original tags, frozen installer artifacts and the historical release notes below remain unchanged. Exact browser/deployment qualification is a separate receipt.

## 0.6.0 — Visual Research Workstation

**From Pixels to Meaning.** The selected GitHub/Pages release is reference-only. Publication completion and final remote rendering are recorded separately in the release receipt; earlier local candidate evidence is not a deployment claim.

- Dominant 4:3 desktop 3D workspace with collapsible tools and Learn below Lab.
- Scientific, holographic and bounded materialization presentations over unchanged source geometry and semantic identities.
- Existing male BodyParts3D and female HRA catalogs, including multi-primitive semantic groups and source-specific coverage limits.
- Desktop camera/pan/cancellation controls, reduced motion and reversible presentation state.
- Semantic-cube branding and actual generalized-reference screenshots.

The five H000 candidate files and CT screenshot are excluded. Safe Demo offers no acquired-study download or arbitrary patient-data load. The earlier CT-inclusive lab candidate and evidence remain separately preserved.

Installation completion is a later packaging commit: Core/Docker and protected IRIS/IPM version ownership is reconciled to 0.6.0, using the same guarded visual source and exact admitted reference assets. The original web/source tag stays immutable. Exact archive hashes, source snapshot, supported-host qualification and upload status are bound by the external release manifest and receipts. See [installation](docs/INSTALL_060.md) and [reproduction](docs/PACKAGING_060.md). No OEX/IPM registry publication or new native Windows qualification is included. Existing v0.5.0/v0.5.1 artifacts stay immutable.

See [release notes](docs/RELEASE_060.md), [visual evidence limits](docs/VISUAL_RELEASE_060.md), [data policy](docs/PUBLIC_RESEARCH_DATA_POLICY.md) and [publication/readback](docs/VISUAL_PUBLICATION_PROCEDURE.md).

## 0.5.1 — published October 20, 2026

The [GitHub release](https://github.com/KennethJSmithDev/DICOM3D/releases/tag/v0.5.1) was published from commit `f03162cdec8b89a522dd4032e3815ea7d3ed0401`. Seven qualified installation-recovery assets were promoted without rebuilding. Their frozen candidate/preparation fields remain unchanged. The static viewer/reference payload is unchanged from v0.5.0; this release does not contain the planned visual-workstation redesign.

Open Exchange listing, archive-link and IPM registry reconciliation remain distinct from GitHub publication. See [current publication status and preserved preparation evidence](docs/RELEASE_051.md).

## v0.5.0 — research and development release

Standalone Core distribution based on qualified UX-RACE-001 archive `03a8bcf6e05b127cdcc7068c0ee534b53522cde3d6737e3fa1f3cbb13e0fa77d`. The baseline bytes remain immutable. Release metadata, documentation and package source paths are reconciled separately.

- Licensed generalized male/female reference subsets, semantic selection and contextual source explanations.
- Shared Basic/DICOM presentation, persistent isolation, skin-picking exclusion and world-bounds camera controls.
- Local acquired-CT/image-bundle presentation and accepted intensity/memory safeguards; no study bundled.
- Superseded GPU pick results cannot overwrite newer explicit selection or reference lifecycle intent.
- Reproducible Core Docker source ZIP and IPM package with matching versioned reference-viewer payload.
- Correct repository FileCopy sources so registry packaging has the built shell/assets it requires.

Desktop-first prototype/research scope. Optional Connect/FHIR, other-platform production support, clinical validity and public-demo deployment are not promoted by this candidate. GitHub publication is approved; Open Exchange/IPM synchronization remains a separate pending step.

---

## Historical preparation notes

### 0.5.1 preparation record — installation recovery

- Prepare only DICOM3D package destinations in an optional, nonroot IRIS development host; persist them on its owned durable volume.
- Preserve the pinned IRIS base, protected web applications, licensed anatomy and standalone Core implementation.
- Include current installation/recovery documentation in the Core source distribution.
- Separate confirmed registry publication from the Open Exchange timeout notification; no timeout setting or package-size workaround is claimed as a fix.

At this preparation stage the candidate was not published. Qualification and exact artifact identities: docs/RELEASE_051.md. The dated publication entry above records the later release.


## 0.2.0 — published October 17, 2026

Five deterministic open surface bands of the exact synthetic demo fixture, stable derived identities, independent selection/hide/isolate/opacity/translation/rotation and reversible model-Y expansion. World-bounds camera fit/focus/refit/reset is presentation-only. Original fixture and H000 geometry/transforms remain authoritative. Mutable-shell freshness and a content-bound native entry prevent stale normal upgrade navigation while protected hashed assets retain caching. Narrow status text wraps. No new dependency or rendering engine. H002 bounded qualification passed; the immutable v0.2.0 release was subsequently published. See docs/H002_CANDIDATE.md and docs/CACHE_POLICY.md.

## 0.0.2 — native IRIS for Health development shell

- Host the unchanged Babylon Lite/WebGPU viewer under `/dicom3d/` with protected native authentication and a bounded `/dicom3d-api/health` response.
- Add two native classes, the deployment base path and development installation instructions without a new production dependency.
- Verify authenticated viewer/API, semantic selection, visibility and native restart on IRIS for Health 2026.2 Build 221U; complete post-restart rendering checks in Edge.
- Keep IPM lifecycle and exact-artifact Docker qualification pending for subsequent campaign gates. No CT volume feature or example medical asset is added.

## 0.0.1 — public development baseline

- Establish the public DICOM3D product repository and its ownership boundaries.
- Add an asset-optional Babylon Lite/WebGPU viewer shell for local manifest and GLB files.
- Document the H000 qualification scope, limitations, and release roadmap.

## 0.0.3
Qualified isolated IRIS for Health Docker IPM package with resource enforcement and exact-artifact uninstall/absence/reinstall. No viewer geometry changes.

## 0.0.4
Deterministic standard-library IPM archive generation; unchanged frontend asset graph and same-artifact lifecycle verified.

## 0.0.5 qualification milestone
Second independent IRIS for Health Docker target passed the unchanged frozen 0.0.4 archive lifecycle and restart persistence. Artifact version/hash retained.

## 0.1.0 — 2026-10-17
Apache-2.0 with personal copyright ownership; exact pinned third-party notices retained in source and IPM distribution. Final release archive passed two-target lifecycle, native resource enforcement and restart persistence. No geometry, semantic identity, smooth-normal behavior, voxelization or dependency changes. Unrelated engine implementations excluded.
