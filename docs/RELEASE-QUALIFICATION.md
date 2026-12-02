# Games Node Release Qualification

## Product boundary

Installed-title discovery and metadata only. Discovery does not imply a launch handoff; OPL, POPS and other backends require their own verified adapters.

This repository is a separately versioned PSBBV capability node, not an independently installable Vita application. PSBBV Core owns discovery, trust, node activation and the combined VPK distribution contract.

## Automated acceptance

- Node identity matches the repository-specific ID, name and category.
- Manifest version and Core API version are explicit and compatible.
- Runtime remains the declared built-in runtime until a separately reviewed plugin ABI exists.
- Capability names stay within the node's namespace, except explicitly shared Core capabilities.
- Capability and permission arrays are unique and bounded.
- The node remains marked planned until Core integration and device qualification are complete.
- The Core manifest schema snapshot is byte-identical to the pinned shared schema.

Run the node's validation workflow and host tests from the repository root. A green manifest workflow is not a PS Vita runtime test.

## Integration acceptance

1. Core accepts the node manifest without widening its permission set.
2. Missing, malformed, duplicated or incompatible node metadata fails closed.
3. The Core UI reports the node as unavailable until the required adapter is integrated.
4. Node failure does not corrupt Core preferences or prevent unrelated nodes from loading.
5. The relevant node-specific behavior is exercised through Core's integration test harness.

## Vita acceptance

Record the PS Vita model, firmware, storage layout, PSBBV Core build and node manifest version. Verify startup, navigation, error handling, memory use and interaction with the actual Vita subsystem. Do not infer this from host CI.

## Release target and blockers

Target: a built-in node revision bundled with the next approved PSBBV Core VPK. No standalone node VPK or release tag is planned.

Blocked until Core integration tests pass and the physical Vita qualification record exists. Keep the node's readiness field conservative; do not mark it ready merely because the manifest validates.
