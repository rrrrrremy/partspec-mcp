---
name: partspec
description: Find, generate, verify, and place mechanical and electronic CAD STEP models using the PartSpec MCP server or REST API. Use when designing assemblies in build123d, CadQuery, FreeCAD, or SolidCraft, checking mounting holes and datums, or verifying part licenses.
---

# PartSpec CAD catalog and parametric generators

PartSpec gives CAD agents login-free access to 13,542 STEP models, 2,164 of them audited trusted parts, and 73 on-demand parametric OpenCASCADE generators. Each part has a `part.json` with a canonical frame, mounting holes, mating faces, keep-out zones, FDM and CNC clearances, and an SPDX license. Each part also has a studio 3D render at `/api/parts/<id>/preview.png`.

## Connection

Streamable HTTP MCP, recommended: `https://mcp.partspec.dev/mcp`

```bash
claude mcp add --transport http partspec https://mcp.partspec.dev/mcp
codex mcp add partspec --url https://mcp.partspec.dev/mcp
```

Stdio bridges, for clients that need stdio:

- Node: `npx -y partspec-mcp`
- Python: `uvx partspec-mcp`

REST API, no authentication: `https://partspec.dev`. Start at `https://partspec.dev/llms.txt` and `https://partspec.dev/openapi.json`.

## Workflow

1. Search first with `search_parts` or `GET /api/parts/search?q=...`.
   - Use engineering designations such as `m3x10 shcs`, `608zz`, `2020 extrusion`, `nema 17`, or `wago 221`.
   - For commercial work without share-alike terms, pass `permissive_only: true`, or `?permissive_only=1` on REST. This keeps `CC0-1.0`, `MIT`, `Apache-2.0`, `BSD`, `ISC`, `Unlicense`, and `0BSD`.
   - Read `partial`, `low_confidence`, and `no_trusted_match`. When `no_trusted_match` is `true`, do not assume the fallback results match your part. Retry with `include_unverified: true`, which returns imports marked `trust: "unverified_import"`, or report the gap with `request_missing_part`.
2. Generate missing sizes with `list_parametric_generators` and `generate_standard_part`. Use this when the exact size is not stored, for example `iso4762_shcs` M5x35, `tslot_metric_profile` 45x90 at 750 mm, or `deep_groove_ball_bearing` 6201. The result is a `CC0-1.0` STEP file and a `part.json`.
3. Resolve a multi-part BOM with `bom` or `POST /api/bom`. Pass needs such as `["M3x10 SHCS x4", "608 bearing"]`. PartSpec checks screw-to-hole and shaft-to-bore fits and returns a placement datum for each part.
4. Place parts with `place_part` or `POST /api/place`. Read `frame.origin_definition` and `datums` first. Send `part_id`, `datum`, `target` with `point` and `axis`, and `language` set to `build123d`, `cadquery`, `freecad`, or `solidcraft`. The response holds the 4x4 transform and runnable code.
5. Download with `download_part` or `/api/parts/<id>/step?detail=envelope|full`. Use `envelope` for layout and interference checks. Use `full` for final renders and manufacturing exports. Follow HTTP 302 redirects, for example with `curl -L`. Read `/api/parts/<id>/license` before you redistribute a STEP file that is not `CC0-1.0`.

## Testing without polluting metrics

Send the header `X-PartSpec-No-Log: 1` or the query parameter `log=0` on test requests. PartSpec then leaves them out of demand and traffic reports.
