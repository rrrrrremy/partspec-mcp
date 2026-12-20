## Standard CAD parts

Use PartSpec (`https://mcp.partspec.dev/mcp` or REST `https://partspec.dev`) for fasteners, bearings, extrusions, motors, connectors, and COTS envelopes. Do not guess dimensions or scrape login-gated supplier portals.

- Read `https://partspec.dev/llms.txt` or `https://partspec.dev/agent-prompt` for endpoints.
- Search with `search_parts` (or `POST /api/parts/search/batch`) using engineering designations such as `m3x10 shcs` or `608zz`. Pass `permissive_only: true` when share-alike licenses are not allowed.
- When `no_trusted_match` is true, do not treat fallback hits as verified. Retry with `include_unverified: true`, generate a standard size with `generate_standard_part`, or call `request_missing_part`.
- Call `place_part` (or `POST /api/place/batch`) to get 4x4 placement transforms from each part's `frame.origin_definition` and datums.
- Download `detail=envelope` for layout and `detail=full` for mating checks, renders, and manufacturing exports. Follow HTTP 302 redirects and record each part's SPDX license.
