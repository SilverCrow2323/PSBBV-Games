"""Pin the PSBBV v1 node-manifest schema snapshot used by this repository."""
import hashlib
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCHEMA = ROOT / "schemas" / "psbbv-node-manifest.schema.json"
EXPECTED_GIT_BLOB_SHA1 = "847b0c44fb8a36c7f6d7f35db7d0e6d92de5477f"


class SchemaSnapshotTests(unittest.TestCase):
    def test_schema_matches_the_coordinated_core_snapshot(self):
        data = SCHEMA.read_bytes()
        header = f"blob {len(data)}\\0".encode("ascii")
        digest = hashlib.sha1(header + data).hexdigest()
        self.assertEqual(digest, EXPECTED_GIT_BLOB_SHA1)


if __name__ == "__main__":
    unittest.main()
