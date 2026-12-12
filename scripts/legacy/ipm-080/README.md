# Historical 0.8.0 IPM experiments

These scripts preserve the 0.8.0 thin-module, external asset provisioner and frontend-refresh experiments that preceded DICOM3D 0.8.5.

They are **not** the current package path. The 0.8.5 working tree moves ObjectScript ownership and changes the asset verification contract, so do not run these scripts against 0.8.5 source and interpret the result as a current package.

To reproduce the historical behavior, check out the exact v0.8.0 source/tag or the recorded historical commit and use the scripts from that revision.

Current modular packaging is built with:

```sh
python scripts/build-ipm-layout.py --write-contracts --output .package/ipm-0.8.5
```

See `docs/IPM_085_ARCHITECTURE.md`.
