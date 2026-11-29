# DICOM3D

Explore reference anatomy and public CT and segmentation examples in an interactive 3D viewer. For education and research, not diagnosis or treatment.

**[Open the browser demo](https://kennethjsmithdev.github.io/DICOM3D/)** · **[First five minutes](docs/BEGINNER_GUIDE.md)** · **[Download Core 0.8.0](https://github.com/KennethJSmithDev/DICOM3D/releases/tag/v0.8.0)** · **[IRIS install](docs/INSTALL_080.md)**

## Try it and download

On a desktop browser, open the demo and choose **Imaging → H000** to explore the public CT example, or select a structure in the reference atlas. The demo is deployed separately and may show an older build than the download.

For exact **0.8.0**, download the **standalone Core ZIP**, check its published SHA-256, extract it, and run this from the extraction directory with **Node.js 24**:

```sh
node docker/core/server.mjs --local
```

Open the loopback URL printed in the terminal. Stop it with Ctrl+C. Core needs no IRIS, Orthanc or AI service.

## Install and integrate

[Core and Docker](docs/INSTALL_CORE.md) · [IRIS: release archive vs. split source module](docs/INSTALL_080.md) · [Project guide, capabilities and screenshots](PROJECT-GUIDE.md)

Reference anatomy, acquired images, and derived meshes are separate sources, not a registered reconstruction of one patient. See [software license](LICENSE), [attribution](NOTICE), and [research boundaries](PROJECT-GUIDE.md#research-scope-data-and-licenses).

## Development transparency

This project is developed through human-directed, AI-assisted collaboration. AI assistants, including ChatGPT and OpenAI Codex, contribute to research, design, code, tests, documentation, and reviews. Some project materials are AI-generated or substantially AI-assisted; they are not represented as exclusively human-authored.

Kenneth J. Smith directs the project, decides what is accepted and published, and takes responsibility for its releases. Functionality and verification claims are limited to the evidence documented for the relevant version. This disclosure does not replace individual contributor credits, dependency licenses, or third-party attribution.
