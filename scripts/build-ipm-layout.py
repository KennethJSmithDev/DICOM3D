#!/usr/bin/env python3
"""Build DICOM3D 0.8.5 modular IPM source trees from canonical repository assets."""

from __future__ import annotations

import argparse
import hashlib
import json
import shutil
from pathlib import Path
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
VERSION = "0.8.5"
OWNERSHIP = ROOT / "packages" / "asset-ownership.json"
PAYLOAD_ROOT = ROOT / "packages" / "payloads"

PAYLOADS = (
    "dicom3d-viewer-runtime",
    "dicom3d-anatomy-male-systems",
    "dicom3d-anatomy-male-other",
    "dicom3d-anatomy-male-unclassified-upper",
    "dicom3d-anatomy-male-unclassified-lower",
    "dicom3d-anatomy-male-metadata",
    "dicom3d-anatomy-female",
    "dicom3d-imaging-reference",
)
ALL_MODULES = (
    "dicom3d-core",
    "dicom3d-frontend",
    "dicom3d-anatomy-male",
    *PAYLOADS,
)
PACKAGE_DIR = {
    "dicom3d-core": ROOT / "packages" / "core",
    "dicom3d-frontend": ROOT / "packages" / "frontend",
    "dicom3d-anatomy-male": PAYLOAD_ROOT / "anatomy-male",
    "dicom3d-viewer-runtime": PAYLOAD_ROOT / "viewer-runtime",
    "dicom3d-anatomy-male-systems": PAYLOAD_ROOT / "anatomy-male-systems",
    "dicom3d-anatomy-male-other": PAYLOAD_ROOT / "anatomy-male-other",
    "dicom3d-anatomy-male-unclassified-upper": PAYLOAD_ROOT / "anatomy-male-unclassified-upper",
    "dicom3d-anatomy-male-unclassified-lower": PAYLOAD_ROOT / "anatomy-male-unclassified-lower",
    "dicom3d-anatomy-male-metadata": PAYLOAD_ROOT / "anatomy-male-metadata",
    "dicom3d-anatomy-female": PAYLOAD_ROOT / "anatomy-female",
    "dicom3d-imaging-reference": PAYLOAD_ROOT / "imaging-reference",
}


def add_text(parent: ET.Element, tag: str, value: str) -> ET.Element:
    node = ET.SubElement(parent, tag)
    node.text = value
    return node


def manifest(
    name: str,
    description: str,
    *,
    dependencies: tuple[str, ...] = (),
    resources: tuple[str, ...] = (),
    file_copies: tuple[tuple[str, str], ...] = (),
    invokes: tuple[tuple[str, str, tuple[str, ...]], ...] = (),
    webapps: tuple[dict[str, str], ...] = (),
    sources_root: str | None = None,
) -> bytes:
    export = ET.Element("Export", {"generator": "IRIS", "version": "26"})
    document = ET.SubElement(export, "Document", {"name": name + ".ZPM"})
    module = ET.SubElement(document, "Module")
    add_text(module, "Name", name)
    add_text(module, "Version", VERSION)
    add_text(module, "Description", description)
    add_text(module, "Packaging", "module")
    if sources_root:
        add_text(module, "SourcesRoot", sources_root)
    if dependencies:
        deps = ET.SubElement(module, "Dependencies")
        for dep in dependencies:
            ref = ET.SubElement(deps, "ModuleReference")
            add_text(ref, "Name", dep)
            add_text(ref, "Version", VERSION)
    for resource in resources:
        ET.SubElement(module, "Resource", {"Name": resource})
    for source, target in file_copies:
        ET.SubElement(module, "FileCopy", {"Name": source, "Target": target})
    for class_name, method, args in invokes:
        invoke = ET.SubElement(
            module,
            "Invoke",
            {"Class": class_name, "Method": method, "Phase": "Activate", "When": "After"},
        )
        for arg in args:
            add_text(invoke, "Arg", arg)
    for attrs in webapps:
        ET.SubElement(module, "WebApplication", attrs)
    ET.indent(export, space="  ")
    return b'<?xml version="1.0" encoding="UTF-8"?>\n' + ET.tostring(export, encoding="utf-8") + b"\n"


def load_ownership() -> dict:
    data = json.loads(OWNERSHIP.read_text(encoding="utf-8"))
    if data.get("schema") != "dicom3d-ipm-asset-ownership/v1" or data.get("version") != VERSION:
        raise ValueError("asset ownership contract identity differs")
    return data


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def write(path: Path, content: bytes) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(content)


def write_contracts() -> None:
    ownership = load_ownership()
    files = ownership["files"]

    payload_entries: dict[str, list[tuple[str, str]]] = {name: [] for name in PAYLOADS}
    asset_contract: dict[str, dict] = {}
    seen_targets: set[str] = set()
    for source, record in sorted(files.items()):
        package = record["package"]
        if package not in payload_entries:
            raise ValueError(f"unknown payload package {package}: {source}")
        target = record["target"]
        relative = record["relativeTarget"]
        if relative in seen_targets:
            raise ValueError(f"duplicate installed target: {relative}")
        seen_targets.add(relative)
        payload_entries[package].append((source, target))
        asset_contract[relative] = {
            "bytes": record["bytes"],
            "sha256": record["sha256"],
            "package": package,
        }

    write(
        ROOT / "module.xml",
        manifest(
            "dicom3d",
            "DICOM3D modular anatomy and imaging platform",
            dependencies=("dicom3d-core", "dicom3d-frontend"),
        ),
    )

    write(
        PACKAGE_DIR["dicom3d-core"] / "module.xml",
        manifest(
            "dicom3d-core",
            "DICOM3D headless IRIS API and imaging-binding core",
            resources=("DICOM3D.Binding.CLS", "DICOM3D.Health.CLS"),
            file_copies=(
                ("notices/DICOM3D-Core-LICENSE.txt", f"{{$mgrdir}}dicom3d-core-notices/{VERSION}/LICENSE"),
                ("notices/DICOM3D-Core-NOTICE.txt", f"{{$mgrdir}}dicom3d-core-notices/{VERSION}/NOTICE"),
            ),
            webapps=(
                {
                    "Name": "/dicom3d-api",
                    "NameSpace": "USER",
                    "DispatchClass": "DICOM3D.Health",
                    "Recurse": "0",
                    "ServeFiles": "0",
                    "AutheEnabled": "32",
                    "Resource": "%Development",
                    "GroupById": "DICOM3D",
                    "CookiePath": "/",
                },
            ),
            sources_root="src",
        ),
    )

    write(
        PACKAGE_DIR["dicom3d-anatomy-male"] / "module.xml",
        manifest(
            "dicom3d-anatomy-male",
            "DICOM3D male anatomy composition package",
            dependencies=(
                "dicom3d-anatomy-male-systems",
                "dicom3d-anatomy-male-other",
                "dicom3d-anatomy-male-unclassified-upper",
                "dicom3d-anatomy-male-unclassified-lower",
                "dicom3d-anatomy-male-metadata",
            ),
        ),
    )

    frontend_dependencies = (
        "dicom3d-core",
        "dicom3d-viewer-runtime",
        "dicom3d-anatomy-male",
        "dicom3d-anatomy-female",
        "dicom3d-imaging-reference",
    )
    write(
        PACKAGE_DIR["dicom3d-frontend"] / "module.xml",
        manifest(
            "dicom3d-frontend",
            "DICOM3D replaceable browser presentation layer",
            dependencies=frontend_dependencies,
            resources=("DICOM3D.Assets.CLS", "DICOM3D.Entry.CLS", "DICOM3D.InstallMigration.CLS"),
            file_copies=(
                ("contracts/frontend-assets.json", f"{{$mgrdir}}dicom3d/frontend-assets-{VERSION}.json"),
            ),
            invokes=(
                (
                    "DICOM3D.Assets",
                    "Verify",
                    ("{$cspdir}dicom3d/", f"{{$mgrdir}}dicom3d/frontend-assets-{VERSION}.json"),
                ),
                ("DICOM3D.InstallMigration", "Retire051", ("{$cspdir}dicom3d/",)),
            ),
            webapps=(
                {
                    "Name": "/dicom3d",
                    "NameSpace": "USER",
                    "Path": "{$cspdir}dicom3d/",
                    "Recurse": "1",
                    "ServeFiles": "3",
                    "ServeFilesTimeout": "0",
                    "AutheEnabled": "32",
                    "Resource": "%Development",
                    "GroupById": "DICOM3D",
                    "CookiePath": "/",
                },
                {
                    "Name": "/dicom3d/assets",
                    "NameSpace": "USER",
                    "Path": "{$cspdir}dicom3d/assets/",
                    "Recurse": "1",
                    "ServeFiles": "3",
                    "ServeFilesTimeout": "3600",
                    "AutheEnabled": "32",
                    "Resource": "%Development",
                    "GroupById": "DICOM3D",
                    "CookiePath": "/",
                },
            ),
            sources_root="src",
        ),
    )

    for package in PAYLOADS:
        write(
            PACKAGE_DIR[package] / "module.xml",
            manifest(
                package,
                "DICOM3D package-owned payload: " + package.removeprefix("dicom3d-").replace("-", " "),
                file_copies=tuple(payload_entries[package]),
            ),
        )

    contract = {
        "schema": "dicom3d-ipm-assets/v1",
        "version": VERSION,
        "files": asset_contract,
    }
    write(
        PACKAGE_DIR["dicom3d-frontend"] / "contracts" / "frontend-assets.json",
        (json.dumps(contract, indent=2, sort_keys=True) + "\n").encode("utf-8"),
    )


def copy_file(source: Path, target: Path) -> None:
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(source, target)


def stage_module(name: str, destination: Path, ownership: dict) -> dict:
    contract_dir = PACKAGE_DIR[name]
    if destination.exists():
        shutil.rmtree(destination)
    destination.mkdir(parents=True)
    copy_file(contract_dir / "module.xml", destination / "module.xml")

    if name == "dicom3d-core":
        shutil.copytree(contract_dir / "src", destination / "src")
        copy_file(ROOT / "LICENSE", destination / "notices" / "DICOM3D-Core-LICENSE.txt")
        copy_file(ROOT / "NOTICE", destination / "notices" / "DICOM3D-Core-NOTICE.txt")
    elif name == "dicom3d-frontend":
        shutil.copytree(contract_dir / "src", destination / "src")
        copy_file(
            contract_dir / "contracts" / "frontend-assets.json",
            destination / "contracts" / "frontend-assets.json",
        )
    elif name in PAYLOADS:
        for source, record in ownership["files"].items():
            if record["package"] != name:
                continue
            actual = ROOT / Path(source)
            if actual.stat().st_size != record["bytes"] or sha256(actual) != record["sha256"]:
                raise ValueError(f"canonical asset identity differs: {source}")
            copy_file(actual, destination / Path(source))

    files = [p for p in destination.rglob("*") if p.is_file()]
    return {"files": len(files), "bytes": sum(p.stat().st_size for p in files)}


def stage(output: Path) -> dict:
    ownership = load_ownership()
    if output.exists():
        shutil.rmtree(output)
    output.mkdir(parents=True)
    report = {"schema": "dicom3d-ipm-stage/v1", "version": VERSION, "modules": {}}

    stages: dict[str, Path] = {}
    for name in ALL_MODULES:
        target = output / "modules" / name
        report["modules"][name] = stage_module(name, target, ownership)
        stages[name] = target

    root_stage = output / "dicom3d"
    root_stage.mkdir()
    copy_file(ROOT / "module.xml", root_stage / "module.xml")
    dot_modules = root_stage / ".modules"
    dot_modules.mkdir()
    for name, source in stages.items():
        shutil.copytree(source, dot_modules / name)

    root_files = [p for p in root_stage.rglob("*") if p.is_file()]
    report["composition"] = {
        "path": str(root_stage),
        "files": len(root_files),
        "bytes": sum(p.stat().st_size for p in root_files),
    }
    (output / "build-report.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    return report


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--write-contracts", action="store_true")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    if not args.write_contracts and args.output is None:
        parser.error("choose --write-contracts and/or --output")
    if args.write_contracts:
        write_contracts()
    if args.output is not None:
        write_contracts()
        report = stage(args.output.resolve())
        print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
