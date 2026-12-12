# DICOM3D IPM packages

DICOM3D 0.8.5 represents the installed product as a dependency graph instead of one oversized IPM archive.

```text
dicom3d
├── dicom3d-core
└── dicom3d-frontend
    ├── dicom3d-core
    ├── dicom3d-viewer-runtime
    ├── dicom3d-anatomy-male
    │   ├── dicom3d-anatomy-male-systems
    │   ├── dicom3d-anatomy-male-other
    │   ├── dicom3d-anatomy-male-unclassified-upper
    │   ├── dicom3d-anatomy-male-unclassified-lower
    │   └── dicom3d-anatomy-male-metadata
    ├── dicom3d-anatomy-female
    └── dicom3d-imaging-reference
```

The root `module.xml` remains the normal product identity. A user installs `dicom3d`; IPM resolves the implementation modules.

## Ownership

- **Core** owns the headless IRIS API and backend imaging/FHIR binding contract.
- **Frontend** owns browser entry, package asset verification, migration and web applications.
- **Payload modules** own disjoint installed files. No file target is shared between modules.
- **Male anatomy** is a composition module over source-native semantic domains.
- Canonical large assets remain in their established repository locations. They are not duplicated under `packages/`.

`packages/asset-ownership.json` binds every package-owned source path to its installed target, byte count and SHA-256. `scripts/build-ipm-layout.py` validates those identities and stages self-contained IPM source trees.

## Representation guard

Every payload ownership domain is kept below 64 MiB of canonical source bytes. This is an engineering guard against recreating the hosted publication failure caused by Base64 request expansion; it is not a claim about an undocumented registry limit.

Generated staging trees are build output and are not committed.
