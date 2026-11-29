# Install DICOM3D 0.8.0 with IRIS and IPM

For anatomy and the public imaging examples alone, use [standalone Core](INSTALL_CORE.md). It needs no IRIS or model service.

## Self-contained GitHub release archive

1. Use an isolated research IRIS installation with an appropriate web gateway, IPM in USER and Embedded Python available for the installation adapter. This is a fresh-install route, not an in-place upgrade.
2. Download `dicom3d-0.8.0.tgz` from the [GitHub 0.8.0 release](https://github.com/KennethJSmithDev/DICOM3D/releases/tag/v0.8.0), verify the published SHA-256, and make the file readable to the instance.
3. In an authorized USER terminal run:

   ```objectscript
   zpm "load /path/to/dicom3d-0.8.0.tgz -v"
   zpm "list"
   ```

4. Confirm activation and registration as **0.8.0**. On the instance's web origin, open `/dicom3d/DICOM3D.Entry.cls`, sign in, and open the viewer. Explore H000; authenticated `/dicom3d-api/health` reports the product identity.

## Current split source module

The default branch separates the IRIS module from its viewer assets. Follow [split module setup](INSTALL_SPLIT_IPM.md) to provision and verify assets **before** loading the source module. The released self-contained TGZ above is unchanged. The Open Exchange listing's version does not by itself verify the registry archive or install route.

For historical 0.7.0 instructions, see [the earlier guide](INSTALL_070.md). Do not use these research examples for diagnosis or treatment.
