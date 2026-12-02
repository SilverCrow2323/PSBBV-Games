# PSBBV Games — Roadmap

**SPDW Factory · Catalogue first, launch safely.**

## Phase 0 — Contract and host foundation

- [x] Define Games node ownership and Core integration boundary.
- [x] Add provisional PSBBV node manifest and schema validation CI.
- [x] Add portable fixed-capacity catalogue model.
- [x] Validate Vita title IDs and bounded metadata fields.
- [x] Implement unique upsert, removal, lookup and case-insensitive search.
- [x] Implement favourites, recently-played timestamps and deterministic sorting.
- [x] Add host tests and GitHub Actions build/test workflow.

## Phase 1 — Installed-title discovery

- [x] Document the conventional ux0:/app/<TITLE_ID>/sce_sys/param.sfo source and relevant VitaSDK interfaces.
- [x] Add host fixtures for valid, partial, malformed and adversarial PARAM.SFO metadata.
- [x] Implement a bounded, allocation-free parser for the supported PARAM.SFO string fields.
- [x] Map parsed records through an injected, bounded provider without following arbitrary paths or symlinks.
- [x] Add transactional rescan, stale-record pruning and duplicate-source handling.
- [x] Implement the user-mode VitaSDK read-only adapter for the selected ux0:/app root.
- [ ] Validate the adapter on a physical Vita, including absent/unmounted ux0, malformed entries and symlink fixtures.

## Phase 2 — Library experience

- [ ] View models for all games, favourites, recently played and categories.
- [ ] Sorting and filtering controls exposed to the Core host UI.
- [ ] Artwork metadata and bounded cache policy.
- [ ] Empty, scanning, unavailable and error states.

## Phase 3 — Launch and return lifecycle

- [ ] Research and document supported Vita title-launch interfaces.
- [ ] Implement a narrow Vita launch adapter with explicit result codes.
- [ ] Preserve enough host state to recover after a title returns.
- [ ] Test missing title, malformed ID, launch rejection and unexpected return.
- [ ] Physical Vita tests for repeated launch/return and low-storage conditions.

## Quality rule

Catalogue host tests prove data-model behavior only. They do not prove that installed titles are discovered or launch correctly. No launch capability is marked ready before physical Vita validation.

## Evening integration evidence — 2026-11-28

- Verified [Games host tests #46124367275](https://github.com/SilverCrow2323/PSBBV-Games/actions/runs/46124367275) and [node validation #46124367230](https://github.com/SilverCrow2323/PSBBV-Games/actions/runs/46124367230) on `c3e0b18`.
- Installed-title discovery overflow acceptance and node manifest checks passed.
- Remaining gate: verify the Core discovery contract and filesystem behavior on a Vita; host tests do not establish device discovery correctness.

## Release readiness verification — 2026-11-28

- Workflow evidence: https://github.com/SilverCrow2323/PSBBV-Games/actions/runs/46179973403.
- The node identity contract plus portable Games library build and host tests passed on `7638ad1`. Installed-title discovery and emulator launch still require integration with Core and Vita hardware.


## Core contract v1 synchronization — 2026-11-29

- Linked the Games node to PSBBV Core's versioned manifest/lifecycle contract.
- Added identity regression coverage for manifest schema version, Core API version and node semantic version. The pinned schema remains byte-identical to the Core contract copy; the node's runtime implementation and physical Vita qualification are still pending.

## 2026-12-01 — node capability and permission boundary

- [x] Document the exact Core/node ownership boundary and the current least-privilege permission allowlist.
- [x] Add a host test for node identity, Vita built-in target, unique capabilities, domain-scoped capability names and reviewed permission scope.
- [x] Run the boundary test in the node's manifest validation workflow.
- [ ] Implement and qualify the built-in Core adapter; keep availability planned until VitaSDK and physical Vita evidence exists.


## 2026-12-01 — federated schema snapshot lock

- [x] Pin the local manifest schema to the shared Core Git blob 847b0c44fb8a36c7f6d7f35db7d0e6d92de5477f.
- [x] Add a host regression that fails if this repository's schema copy drifts from the coordinated snapshot.
- [ ] Update Core and all six nodes together for any future schema revision; keep manifest, API and implementation versions distinct.


## 2026-12-02 — coordinated PSBBV schema snapshot

- [x] Record the coordinated v1 schema snapshot shared by Core and all six capability nodes (Git blob SHA-1: `847b0c44fb8a36c7f6d7f35db7d0e6d92de5477f`).
- [x] Add a standard-library regression test that computes the Git blob identity from the checked-in bytes and fails on local schema drift.
- [ ] When the schema changes, update Core and all six node copies and their expected snapshot digest in one reviewed integration cycle.
- [ ] Complete runtime registration and physical Vita validation separately; schema parity does not prove node implementation readiness.
