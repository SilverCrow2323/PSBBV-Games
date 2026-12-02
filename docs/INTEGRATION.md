# PSBBV Games — Integration Contract

## Ownership boundary

Games owns installed-title discovery, metadata normalization, catalogue filters, favourites and the guarded title-launch adapter. Core owns shell navigation, focus, process lifecycle, permission policy and node registration. Discovery must use documented Vita metadata sources and treat title IDs, paths and artwork references as untrusted input. Never package commercial game data. Acceptance requires fixture-driven metadata parsing, bounded discovery, stable sorting/favourites and a launch-failure path that returns control to Core.

## Host contract

- Node manifest: `psbbv-node.json`, manifest version 1, Node API `1.0`.
- Runtime: built-in native node; no script runtime or dynamic third-party module loading.
- Capabilities are namespaced under `games.*`; only explicitly declared permissions may be requested.
- Core decides whether the node is registered, visible, enabled and allowed to perform an operation.
- Node code reports typed results and errors; it must not change global focus or terminate the shell directly.

## Release gates

1. The repository manifest passes the pinned Core JSON Schema and its repository-specific identity checks.
2. Host-side tests cover valid and invalid input, failure paths and bounded resource use.
3. VitaSDK build succeeds with the documented toolchain.
4. Device validation is recorded separately from host CI; no hardware claim may be inferred from a passing host test.
5. The README and roadmap describe implemented behavior separately from planned capability.

## Change coordination

When the Core Node API or manifest schema changes, update the pinned schema here and in the other PSBBV node repositories in the same coordinated change set. Do not silently widen permissions or reuse another node's capability namespace.
