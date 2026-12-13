---
name: partspec
description: Find, generate, verify, and place mechanical/electronic CAD STEP models using PartSpec's zero-auth MCP server or REST API. Use when designing assemblies in build123d, CadQuery, FreeCAD, or SolidCraft, checking mounting holes/datums, or verifying part licenses.
---

# PartSpec CAD Catalog & Parametric Engine

PartSpec gives AI CAD agents login-free access to **12,262+ verified STEP models** and **68 on-demand parametric OpenCASCADE generators**, each paired with a semantic `part.json` (canonical frame, mounting holes, mating faces, keep-out zones, FDM/CNC clearances, and SPDX license).

## Connection

**Streamable HTTP MCP (recommended):** `https://mcp.partspec.dev/mcp`

```json
{
  "mcpServers": {
    "partspec": {
      "type": "http",
      "url": "https://mcp.partspec.dev/mcp"
    }
  }
}
```

**Stdio MCP bridge (if your client requires stdio):**
- Node: `npx -y partspec-mcp`
- Python: `uvx partspec-mcp`

**REST API (no auth required):** `https://api.partspec.dev` (start at `https://partspec.dev/llms.txt`).

## Workflow

1. **Search first (`search_parts` or `GET /api/parts/search?q=...`):**
   - Use natural engineering designations: `"m3x10 shcs"`, `"608zz"`, `"2020 extrusion"`, `"nema 17"`, `"wago 221"`.
   - For commercial hardware without share-alike obligations, pass `permissive_only: true` (`?permissive_only=1` on REST) to restrict to `CC0-1.0`, `MIT`, `Apache-2.0`, `BSD`, `ISC`, `Unlicense`, `0BSD`.
   - Check `partial`, `low_confidence`, and `no_trusted_match`. If `no_trusted_match` is `true`, do **not** assume the fallback hits match your part; either retry with `include_unverified: true` (imported parts marked `trust: "unverified_import"`) or log the gap via `request_missing_part`.
2. **Generate custom standard sizes (`list_parametric_generators` → `generate_standard_part`):**
   - If an exact standard length/size isn't stored yet (e.g. `iso4762_shcs` M5x35, `tslot_metric_profile` 45x90 L=750mm, `deep_groove_ball_bearing` 6201), generate it on demand (returns `CC0-1.0` STEP + `part.json`).
3. **Resolve multi-part BOMs & check fits (`bom` / `POST /api/bom`):**
   - Pass a list of needs (e.g. `["M3x10 SHCS x4", "608 bearing"]`); PartSpec checks coaxial shaft/thread-to-bore compatibility and returns placement datums.
4. **Place accurately without guessing coordinates (`place_part` / `POST /api/place`):**
   - Read `frame.origin_definition` and `datums` (`mating_faces`, `mounting_holes`, `ports_and_shafts`).
   - Call `place_part` with `part_id`, `datum`, `target: {point, axis}`, and `language` (`build123d`, `cadquery`, `freecad`, `solidcraft`) to get the exact 4x4 transform matrix and runnable placement code.
5. **Download the right detail (`download_part` or `/api/parts/<id>/step?detail=envelope|full`):**
   - Use `detail=envelope` (lightweight B-rep with mounting holes) for assembly layout and interference checks; use `detail=full` for final visualization or manufacturing exports. Follow HTTP `302` redirects (`curl -L`) on REST downloads.
   - Always check `/api/parts/<id>/license` before redistributing non-`CC0` STEP assets.
