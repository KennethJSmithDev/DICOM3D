# DICOM3D 0.8.5 modular IPM architecture

## Objective

DICOM3D 0.8.5 replaces the 0.8.0 single-package / external-provisioner experiments with native IPM dependency ownership.

The product remains installed as `dicom3d`. Internally, IPM resolves a headless Core, replaceable Frontend and bounded semantic payload modules.

## Why this changed

The 0.8.0 self-contained frontend was valid but too large for the observed hosted publication boundary. A later exact EOP3 archive reduced the TGZ below 100 MB, but IPM's hosted publication request Base64-encoded that archive into a substantially larger JSON body and received HTTP 413.

A thin source module plus external asset provisioner proved that the IRIS module could stay small, but it split lifecycle ownership between IPM and a Python side channel.

0.8.5 uses IPM's native `ModuleReference` dependency graph instead.

## Boundaries

### dicom3d-core

Core is independently useful and contains no browser payload.

It owns:

- `DICOM3D.Health`
- `DICOM3D.Binding`
- `/dicom3d-api`
- Core notice installation

The FHIR source/study binding previously embedded in `DICOM3D.Entry` is now a Core responsibility.

### dicom3d-frontend

Frontend depends on Core and the semantic payload modules.

It owns:

- `DICOM3D.Entry`
- `DICOM3D.Assets`
- `DICOM3D.InstallMigration`
- `/dicom3d`
- `/dicom3d/assets`
- the generated package-owned asset verification contract

### Payload packages

Payload modules own only `FileCopy` resources. Their installed targets are disjoint.

The male atlas remains source-native and is divided by existing semantic structure, not arbitrary byte chunks. Upper/lower unclassified height domains are separate so the package representation retains transport headroom.

## Source versus package representation

Large assets stay in their existing canonical repository locations. `packages/asset-ownership.json` points to those sources and binds their expected size/hash.

`scripts/build-ipm-layout.py` creates self-contained module source trees for IPM without introducing a second committed copy of the payload.

## Qualification boundary

A fresh offline stock-IPM fixture loaded only the top-level `dicom3d` source with all dependency modules supplied through the supported local `.modules` repository mechanism.

The qualification established:

- all 12 modules resolved and installed;
- all five ObjectScript classes compiled;
- all 124 package-owned frontend files matched exact SHA-256 identities;
- Core uninstall was refused while dependents required it;
- all payload files were removed after dependency-safe uninstall;
- all five classes were absent after final teardown.

This is installation/package qualification. A fresh visible browser-rendering regression remains a separate release gate.
