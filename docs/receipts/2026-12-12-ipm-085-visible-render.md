# 0.8.5 committed-candidate visible rendering receipt

Date: 2026-12-12

## Identity

- Product source commit: `df75a2e0b1484f87a7139a5806c742fd64ddc8e5`
- Branch at qualification time: `release/0.8.5-modular-platform`
- Package-owned viewer reconstruction: 124 files, 274,491,145 bytes
- Browser: Microsoft Edge / Chromium 159.0.4402.55
- Renderer scope: headed Edge, forced WebGL2 on THEBEAST
- Source: the exact per-file paths and SHA-256 identities in `packages/asset-ownership.json`

The qualification reconstructed the installed viewer tree only from the 124 files owned by the 0.8.5 IPM payload graph. Every reconstructed file was size/hash verified before the preview server started.

## Result

**PASS** for representative visible rendering of the committed 0.8.5 package-owned frontend bytes.

Six browser gates passed:

1. startup and skin-hidden reference;
2. complete male atlas: 17 bundles / 1,205 owners;
3. female composite: 1,235 owners, uterus selection and isolation, positive search;
4. male restoration and responsive 1024x768 layout;
5. public H000 source/SEG: nonzero acquired CT frame 71, frame advance to 72, clean close;
6. explicit renderer/control/atlas teardown.

Final lifecycle state included renderer active 0, controls active 0 and zero loaded atlas bundles. No uncaught page errors and no HTTP responses >= 400 were observed.

WebGL2 correctly reported whole-CT volume rendering as unsupported; source imaging and lesion presentation remained available. This receipt does not claim fresh hardware WebGPU qualification.

## Harness reconciliation

The committed browser smoke contained stale pre-recovery assumptions. The external qualification harness was corrected only where current source/evidence proved the accepted behavior:

- male complete atlas: 15 / 1,186 -> 17 / 1,205;
- female owners: 1,184 -> 1,235;
- removed the obsolete female-search assertion that "prostate" must produce zero results;
- entered imaging through the current `a[href="#imaging"]` workspace navigation instead of the removed `CT + 3D` button;
- removed a redundant `Scientific` click from teardown because closing H000 remains in the Imaging workspace and runtime appearance was already `original`.

Those corrections are also applied to the repository smoke test in the follow-up test/documentation commit. They do not change runtime/package bytes.

## Evidence identities

| Evidence | Bytes | SHA-256 |
|---|---:|---|
| browser-result.json | 4,011 | `d792e7709c1c20210f50ba260723008c0f68d77377fc41cc9d6c3e1e546d191b` |
| male-startup.png | 619,251 | `a7a83cbc115b235a6a2be34a81cd754537a189d3240af69dcf51e66556d35add` |
| male-complete.png | 756,179 | `a2c3f4e4bd344baa3d5cb07c659c2a3513d915d8e4609ecd3d73a39b06d52ff4` |
| female-uterus.png | 466,868 | `e743002f3f13c32d064e4ed4a40d066aa809694b34c112e3dc8bcd25a70b8b76` |
| female-complete.png | 580,558 | `cad35dbaca727be1d8c40ec81bd627fc6abcaab7dd08fd4e1df24dfa7c84bb1c` |
| laptop.png | 347,588 | `953df9a04d0f563aba9a9518e065ce2cc744803955fc2c8f8c409dcec63d0fbb` |
| h000.png | 432,975 | `fdf191847382d6f2e46e3b9938786ed9346d272a2af1a56a1be60b7c37d8f01e` |

Screenshots and raw browser output remain local qualification evidence; they are not added to the public Git repository.

## Remaining release boundary

Visible rendering is no longer pending for the committed package-owned frontend bytes. Remaining external distribution gates are:

- publish the exact 0.8.5 dependency modules to the authorized test registry;
- read back exact hosted identities;
- prove a fresh consumer can run `zpm "install dicom3d"` and resolve the complete graph;
- owner approval before release/tag/Open Exchange mutation.
