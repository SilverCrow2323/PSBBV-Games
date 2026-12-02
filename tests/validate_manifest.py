#!/usr/bin/env python3
"""Validate this node's manifest against the pinned PSBBV Core contract."""

import copy
import json
from pathlib import Path

from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]


def load(path: Path):
    with path.open("r", encoding="utf-8") as stream:
        return json.load(stream)


def main() -> int:
    schema = load(ROOT / "schemas" / "psbbv-node-manifest.schema.json")
    manifest = load(ROOT / "psbbv-node.json")
    Draft202012Validator.check_schema(schema)
    errors = sorted(
        Draft202012Validator(schema).iter_errors(manifest),
        key=lambda error: list(map(str, error.absolute_path)),
    )
    if errors:
        for error in errors:
            location = ".".join(str(part) for part in error.absolute_path) or "<root>"
            print(f"INVALID {location}: {error.message}")
        return 1
    validator = Draft202012Validator(schema)
    invalid_cases = []

    too_many_capabilities = copy.deepcopy(manifest)
    too_many_capabilities["capabilities"] = [f"games.item{i}" for i in range(17)]
    invalid_cases.append(("capability array overflow", too_many_capabilities))

    too_many_permissions = copy.deepcopy(manifest)
    too_many_permissions["permissions"] = [
        "media.read", "media.write", "network.client",
        "storage.private", "storage.shared.read", "input.global", "media.read"
    ]
    invalid_cases.append(("permission array overflow", too_many_permissions))

    malformed_capability = copy.deepcopy(manifest)
    malformed_capability["capabilities"] = ["Invalid.Capability"]
    invalid_cases.append(("malformed capability identifier", malformed_capability))

    duplicate_capabilities = copy.deepcopy(manifest)
    duplicate_capabilities["capabilities"] = [
        manifest["capabilities"][0], manifest["capabilities"][0]
    ]
    invalid_cases.append(("duplicate capability identifiers", duplicate_capabilities))

    duplicate_permissions = copy.deepcopy(manifest)
    duplicate_permissions["permissions"] = [
        manifest["permissions"][0], manifest["permissions"][0]
    ]
    invalid_cases.append(("duplicate permission identifiers", duplicate_permissions))

    duplicate_platforms = copy.deepcopy(manifest)
    duplicate_platforms["platforms"] = [
        manifest["platforms"][0], manifest["platforms"][0]
    ]
    invalid_cases.append(("duplicate platform identifiers", duplicate_platforms))

    for label, fixture in invalid_cases:
        if not list(validator.iter_errors(fixture)):
            print(f"INVALID TEST: {label} was not rejected by the schema.")
            return 1


    # Module identity is stricter than the shared schema: each node owns one category and ID.
    expected_category = "games"
    expected_id = "factory.spdw.psbbv.games"
    capability_prefix = "games" + "."
    def identity_errors(candidate):
        problems = []
        if candidate.get("category") != expected_category:
            problems.append("category does not match this repository")
        if candidate.get("id") != expected_id:
            problems.append("node ID does not match this repository")
        if candidate.get("runtime", {}).get("kind") != "builtin":
            problems.append("PSBBV nodes must declare the built-in runtime")
        capabilities = candidate.get("capabilities", [])
        if not any(isinstance(item, str) and item.startswith(capability_prefix) for item in capabilities):
            problems.append("node must declare at least one capability in its own namespace")
        return problems

    identity_problems = identity_errors(manifest)
    if identity_problems:
        for problem in identity_problems:
            print(f"INVALID module identity: {problem}")
        return 1

    wrong_category = copy.deepcopy(manifest)
    wrong_category["category"] = "system" if expected_category != "system" else "games"
    wrong_id = copy.deepcopy(manifest)
    wrong_id["id"] = "factory.spdw.psbbv.wrong-node"
    missing_namespace = copy.deepcopy(manifest)
    missing_namespace["capabilities"] = ["foreign.capability"]
    for label, fixture in (
        ("wrong category", wrong_category),
        ("wrong node ID", wrong_id),
        ("missing module capability namespace", missing_namespace),
    ):
        if not identity_errors(fixture):
            print(f"INVALID IDENTITY TEST: {label} was not rejected.")
            return 1

    print(f"PSBBV node manifest: valid; {len(invalid_cases)} invalid fixtures rejected.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
