# DICOM3D 0.8.5 IPM installation candidate

DICOM3D 0.8.5 uses native IPM dependencies. The normal installation identity remains `dicom3d`.

## Maintainer source build

Create the modular source layout from a clean checkout:

```sh
python scripts/build-ipm-layout.py --write-contracts --output .package/ipm-0.8.5
```

The top-level source tree is:

```text
.package/ipm-0.8.5/dicom3d/
├── module.xml
└── .modules/
    └── ...
```

Load that top-level directory into an authorized development namespace:

```objectscript
zpm "load /path/to/.package/ipm-0.8.5/dicom3d"
```

IPM resolves Core, Frontend and all payload dependencies from the local `.modules` repository.

## Headless Core

For backend-only use, stage the layout and load the Core module directly:

```text
.package/ipm-0.8.5/modules/dicom3d-core
```

Core installs `DICOM3D.Health`, `DICOM3D.Binding` and `/dicom3d-api`. It does not create the browser viewer tree.

## Registry installation

Registry installation is intentionally not claimed until the exact 0.8.5 dependency modules have been published and read back from the authorized test registry.

The intended user command is:

```objectscript
zpm "install dicom3d"
```

The registry must then resolve the same dependency graph proven locally.

## Historical 0.8.0 split installer

The older thin-module + `provision-ipm-assets.py` path is preserved as historical/recovery evidence. It is not the 0.8.5 package architecture.
