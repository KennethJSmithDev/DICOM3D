#!/usr/bin/env python3
import hashlib
import json
import unittest
from pathlib import Path
from xml.etree import ElementTree as ET

ROOT=Path(__file__).resolve().parents[1]
VERSION="0.8.5"
CAP=64*1024*1024
MODULE_PATHS={
 "dicom3d":ROOT/"module.xml",
 "dicom3d-core":ROOT/"packages/core/module.xml",
 "dicom3d-frontend":ROOT/"packages/frontend/module.xml",
 "dicom3d-anatomy-male":ROOT/"packages/payloads/anatomy-male/module.xml",
 "dicom3d-viewer-runtime":ROOT/"packages/payloads/viewer-runtime/module.xml",
 "dicom3d-anatomy-male-systems":ROOT/"packages/payloads/anatomy-male-systems/module.xml",
 "dicom3d-anatomy-male-other":ROOT/"packages/payloads/anatomy-male-other/module.xml",
 "dicom3d-anatomy-male-unclassified-upper":ROOT/"packages/payloads/anatomy-male-unclassified-upper/module.xml",
 "dicom3d-anatomy-male-unclassified-lower":ROOT/"packages/payloads/anatomy-male-unclassified-lower/module.xml",
 "dicom3d-anatomy-male-metadata":ROOT/"packages/payloads/anatomy-male-metadata/module.xml",
 "dicom3d-anatomy-female":ROOT/"packages/payloads/anatomy-female/module.xml",
 "dicom3d-imaging-reference":ROOT/"packages/payloads/imaging-reference/module.xml",
}

def digest(path):
    h=hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda:f.read(1024*1024),b""): h.update(chunk)
    return h.hexdigest()

def module(path):
    return ET.parse(path).find(".//Module")

class LayoutTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.ownership=json.loads((ROOT/"packages/asset-ownership.json").read_text())
        cls.modules={name:module(path) for name,path in MODULE_PATHS.items()}

    def test_asset_ownership_is_exact_and_disjoint(self):
        self.assertEqual(self.ownership["schema"],"dicom3d-ipm-asset-ownership/v1")
        self.assertEqual(self.ownership["version"],VERSION)
        files=self.ownership["files"]
        self.assertEqual(len(files),124)
        targets=[r["relativeTarget"] for r in files.values()]
        self.assertEqual(len(targets),len(set(targets)))
        for source,record in files.items():
            path=ROOT/source
            self.assertTrue(path.is_file(),source)
            self.assertEqual(path.stat().st_size,record["bytes"],source)
            self.assertEqual(digest(path),record["sha256"],source)

    def test_payload_source_domains_remain_bounded(self):
        totals={}
        for record in self.ownership["files"].values():
            totals[record["package"]]=totals.get(record["package"],0)+record["bytes"]
        self.assertEqual(set(totals),set(self.ownership["summary"]))
        for name,total in totals.items():
            self.assertLessEqual(total,CAP,(name,total))

    def test_module_graph_is_complete_acyclic_and_versioned(self):
        deps={}
        for expected,node in self.modules.items():
            self.assertIsNotNone(node,expected)
            self.assertEqual(node.findtext("Name"),expected)
            self.assertEqual(node.findtext("Version"),VERSION)
            deps[expected]=[r.findtext("Name") for r in node.findall("./Dependencies/ModuleReference")]
            for ref in node.findall("./Dependencies/ModuleReference"):
                self.assertEqual(ref.findtext("Version"),VERSION)
                self.assertIn(ref.findtext("Name"),self.modules)
        visiting=set(); done=set()
        def visit(name):
            if name in visiting: self.fail("dependency cycle: "+name)
            if name in done: return
            visiting.add(name)
            for dep in deps[name]: visit(dep)
            visiting.remove(name); done.add(name)
        for name in deps: visit(name)
        self.assertEqual(set(deps["dicom3d"]),{"dicom3d-core","dicom3d-frontend"})
        self.assertIn("dicom3d-core",deps["dicom3d-frontend"])

    def test_class_ownership_matches_architecture(self):
        core={p.name for p in (ROOT/"packages/core/src/DICOM3D").glob("*.cls")}
        front={p.name for p in (ROOT/"packages/frontend/src/DICOM3D").glob("*.cls")}
        self.assertEqual(core,{"Binding.cls","Health.cls"})
        self.assertEqual(front,{"Assets.cls","Entry.cls","InstallMigration.cls"})
        old=ROOT/"src/DICOM3D"
        self.assertFalse(old.exists() and any(old.glob("*.cls")))

    def test_frontend_asset_contract_matches_ownership(self):
        contract=json.loads((ROOT/"packages/frontend/contracts/frontend-assets.json").read_text())
        self.assertEqual(contract["schema"],"dicom3d-ipm-assets/v1")
        self.assertEqual(contract["version"],VERSION)
        expected={r["relativeTarget"]:{
            "bytes":r["bytes"],"sha256":r["sha256"],"package":r["package"]
        } for r in self.ownership["files"].values()}
        self.assertEqual(contract["files"],expected)

if __name__=="__main__":
    unittest.main()
