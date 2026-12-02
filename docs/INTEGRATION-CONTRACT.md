# PSBBV Games — integration contract

## Ownership

This repository owns installed game discovery, catalogue management, favourites and guarded title launching. PSBBV Core owns global navigation, focus, lifecycle, node registration, permission presentation and shared operation UI. This node must not duplicate those Core responsibilities or reach into another node's private storage.

## Registered identity

- Node ID: factory.spdw.psbbv.games
- Category: games
- Target: PS Vita (built-in node)
- Current availability: planned
- Manifest: psbbv-node.json
- Pinned schema: schemas/psbbv-node-manifest.schema.json

## Capability boundary

Allowed capabilities in this node are scoped to games. The explicit cross-domain exceptions are: none.

The manifest is a declaration, not proof that a capability is implemented. Keep availability at planned until the Core adapter, host tests, VitaSDK build and required hardware checks support promotion.

## Permission boundary

The current least-privilege permission allowlist is:

- storage.private
- storage.shared.read

Do not add a permission because a future feature might need it. Add it only with a concrete use case, a reviewable implementation and tests proving the access boundary.

## Core integration

- Consume the versioned PSBBV Core Node API; keep the local schema synchronized with the Core contract.
- Return explicit result/error states and respect caller-owned buffers and operation cancellation.
- Do not execute shell commands or modify another node's data.
- Keep host contract tests distinct from VitaSDK compilation and physical Vita validation.

## Acceptance

1. The node identity, category, platform and runtime match the manifest contract.
2. Capabilities are unique and remain within the owned domain or an explicitly reviewed exception.
3. Permissions are unique and remain within the reviewed allowlist.
4. Unsupported operations remain unavailable; manifest status is not promoted by a host-only test.
