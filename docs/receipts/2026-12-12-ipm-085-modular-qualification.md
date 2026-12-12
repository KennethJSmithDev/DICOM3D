# 0.8.5 modular IPM qualification receipt

Date: 2026-12-12
Base source: `caec07409cecc937fc3fd108a7b4d589286b363e` plus the 0.8.5 modular restructuring candidate.

## Result

**PASS** for local fresh-install, dependency resolution, exact payload ownership and dependency-safe uninstall.

A fresh offline stock-IPM fixture loaded only the top-level `dicom3d` composition source. All twelve modules resolved through IPM's local `.modules` repository support.

- Fresh state: all five DICOM3D classes absent.
- Installed state: `Health`, `Binding`, `Assets`, `Entry` and `InstallMigration` present.
- Installed module list contained all twelve 0.8.5 modules.
- Package-owned frontend payload: 124/124 files exact, no missing/extra/mismatched SHA-256 identities.
- Attempted Core uninstall while dependents remained: Core preserved.
- Dependency-safe teardown removed all package-owned viewer files.
- Final state: all five DICOM3D classes absent.

## Measured IPM packages

| Module | TGZ bytes | Base64 bytes | SHA-256 |
|---|---:|---:|---|
| dicom3d | 333 | 444 | `a2a05563b6fcb6dfde2ef4652be1efbd3f2cc986fc1cb4c728dbfa279079bb15` |
| dicom3d-core | 5,779 | 7,708 | `1d6908302b31797ea854479de988d32343df948bcb95ab2a45bc3e67930e7d39` |
| dicom3d-frontend | 25,218 | 33,624 | `ad12c949cb4722f37d070d3f1d68ad1fbb3be922d4ef2aa17d26744d813fc42b` |
| dicom3d-anatomy-male | 361 | 484 | `e6f98195b06818f0f70f1c11c9b479666b6677c61c3d5c96980ff16a233ae2d2` |
| dicom3d-viewer-runtime | 850,646 | 1,134,196 | `f6a1dcf55438ea46d79b01c1e52eecd5d3a6b2f41cf3c47f21d9dfb27f50bea2` |
| dicom3d-anatomy-male-systems | 37,035,884 | 49,381,180 | `b516fd15f8f7cfe7fbf9372bb21619e47c538dfd1a52b245a256f7ffd141ab63` |
| dicom3d-anatomy-male-other | 13,591,616 | 18,122,156 | `0e16f926906df7e43a51109abdc74da4c37ba1740ddc858c616fe8d80d1977c4` |
| dicom3d-anatomy-male-unclassified-upper | 32,173,790 | 42,898,388 | `b61896e611701e3b95be8f22e2eeddbf9e0cfc186eb173f235aa9ff52ca28951` |
| dicom3d-anatomy-male-unclassified-lower | 9,534,126 | 12,712,168 | `bc7134e944b22fa41f6e089d8ad9c4286431d80e6d0360fab2c512f07e7d8801` |
| dicom3d-anatomy-male-metadata | 1,467,586 | 1,956,784 | `cef6fbcb46625922fca8962763e32e97fd11023d99808872b483e023833d0798` |
| dicom3d-anatomy-female | 27,846,325 | 37,128,436 | `dc6f842472a530b912278b96c2ad18afdfbda5921de1c56a600bcd78a2738f6f` |
| dicom3d-imaging-reference | 42,275,494 | 56,367,328 | `41cf4559e2e985131a584230687f45c8b4f3949769d5a77d1194fa33628b72aa` |

The largest measured Base64 payload is 56,367,328 bytes, substantially below the previously observed failing request sizes. This does not establish the hosted registry's undocumented limit.

## Not established

This receipt does not claim public/test-registry publication, Open Exchange mutation or release approval. Fresh representative visible rendering was qualified separately after commit; see `docs/receipts/2026-12-12-ipm-085-visible-render.md`.
