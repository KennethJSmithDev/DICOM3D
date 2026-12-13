# DICOM3D 0.8.5 release candidate notes

**Status:** development candidate on `main`. Not released or published to Open Exchange.

The qualified packaging/rendering candidate was promoted to `main` from commit `38cae58ef50f0588f4d58221607e0b7c9ec199df`; later documentation-only reconciliation does not change the qualified runtime/package bytes.

0.8.5 is a distribution-architecture milestone. It does not replace accepted anatomy/imaging behavior with a new renderer. Instead, the repository and IPM lifecycle now reflect the product's actual boundaries.

## Changes

- Introduce a headless `dicom3d-core` package.
- Move backend FHIR source/study binding ownership from the frontend entry class into Core.
- Introduce a replaceable `dicom3d-frontend` package.
- Split package-owned viewer/anatomy/imaging payloads into native IPM dependency modules.
- Preserve one-button `dicom3d` composition as the normal product identity.
- Replace external-provisioner asset verification with a generated package-owned exact hash contract.
- Add deterministic package staging from canonical repository assets.
- Add an explicit per-file package ownership map.
- Keep semantic payload ownership domains below the repository's 64 MiB source guard.

## Local qualification

A fresh isolated stock-IPM installation resolved all 12 modules from the top-level composition source.

All 124 frontend files matched their expected hashes. Dependency protection and full uninstall passed.

See [the qualification receipt](receipts/2026-12-12-ipm-085-modular-qualification.md).

## Remaining release gates

Fresh representative headed Edge/WebGL2 rendering from the exact committed package-owned frontend bytes passed on 2026-12-12; see [the rendering receipt](receipts/2026-12-12-ipm-085-visible-render.md).

Remaining external distribution gates:

- test-registry publication of dependencies in approved order;
- fresh registry consumer installing only `dicom3d`;
- registry download/readback hashes;
- operator approval before release/tag/Open Exchange mutation.
