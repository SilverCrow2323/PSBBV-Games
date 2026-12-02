"""Verify the PSBBV node's declared identity and conservative readiness state."""
import hashlib
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
EXPECTED_ID = "factory.spdw.psbbv.games"
EXPECTED_CATEGORY = "games"
EXPECTED_NAME = "PSBBV Games"
SHARED_CAPABILITIES = {"network.source.connect"}


class NodeIdentityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.manifest = json.loads((ROOT / "psbbv-node.json").read_text(encoding="utf-8"))

    def test_manifest_identity_matches_repository_role(self):
        self.assertEqual(self.manifest["id"], EXPECTED_ID)
        self.assertEqual(self.manifest["name"], EXPECTED_NAME)
        self.assertEqual(self.manifest["category"], EXPECTED_CATEGORY)

    def test_manifest_and_core_api_versions_are_explicit(self):
        self.assertEqual(self.manifest["manifestVersion"], 1)
        self.assertEqual(self.manifest["apiVersion"], "1.0")
        version_core = self.manifest["version"].split("-", 1)[0].split(".")
        self.assertEqual(len(version_core), 3)
        self.assertTrue(all(part.isdigit() for part in version_core))

    def test_vita_runtime_remains_builtin(self):
        self.assertEqual(self.manifest["runtime"]["kind"], "builtin")

    def test_capabilities_are_namespaced_to_node_domain(self):
        for capability in self.manifest["capabilities"]:
            self.assertTrue(
                capability.startswith(EXPECTED_CATEGORY + ".") or capability in SHARED_CAPABILITIES,
                capability,
            )

    def test_node_does_not_claim_ready_before_vita_qualification(self):
        self.assertEqual(self.manifest["availability"], "planned")



    def test_schema_snapshot_matches_federated_core(self):
        path = ROOT / "schemas" / "psbbv-node-manifest.schema.json"
        payload = path.read_bytes()
        header = f"blob {len(payload)}\0".encode("ascii")
        self.assertEqual(hashlib.sha1(header + payload).hexdigest(), "847b0c44fb8a36c7f6d7f35db7d0e6d92de5477f")

    def test_release_metadata_and_capability_sets_are_bounded(self):
        self.assertRegex(
            self.manifest["version"],
            r"^[0-9]+[.][0-9]+[.][0-9]+(?:-[0-9A-Za-z.-]+)?(?:[+][0-9A-Za-z.-]+)?$",
        )
        for field in ("capabilities", "permissions"):
            with self.subTest(field=field):
                values = self.manifest[field]
                self.assertIsInstance(values, list)
                self.assertEqual(len(values), len(set(values)))
                self.assertLessEqual(len(values), 64)


if __name__ == "__main__":
    unittest.main()
