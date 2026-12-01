import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOMAIN = "games"
NODE_ID = "factory.spdw.psbbv.games"
CROSS_DOMAIN_CAPABILITIES = []
ALLOWED_PERMISSIONS = ["storage.private","storage.shared.read"]


class NodeCapabilityScopeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.manifest = json.loads((ROOT / "psbbv-node.json").read_text(encoding="utf-8"))

    def test_identity_and_builtin_vita_target(self):
        self.assertEqual(self.manifest["id"], NODE_ID)
        self.assertEqual(self.manifest["category"], DOMAIN)
        self.assertEqual(self.manifest["platforms"], ["psvita"])
        self.assertEqual(self.manifest["runtime"]["kind"], "builtin")

    def test_capabilities_stay_inside_owned_domain(self):
        capabilities = self.manifest["capabilities"]
        self.assertEqual(len(capabilities), len(set(capabilities)))
        for capability in capabilities:
            self.assertTrue(
                capability.startswith(DOMAIN + ".") or capability in CROSS_DOMAIN_CAPABILITIES,
                msg=f"capability escapes the {DOMAIN} node: {capability}",
            )

    def test_permissions_remain_within_reviewed_allowlist(self):
        permissions = self.manifest["permissions"]
        self.assertEqual(len(permissions), len(set(permissions)))
        self.assertLessEqual(set(permissions), set(ALLOWED_PERMISSIONS))


if __name__ == "__main__":
    unittest.main()
