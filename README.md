# PartSpec MCP

[![PartSpec MCP connector](https://glama.ai/mcp/connectors/dev.partspec/partspec/badges/score.svg)](https://glama.ai/mcp/connectors/dev.partspec/partspec)

[![Install in Cursor](https://cursor.com/deeplink/mcp-install-dark.svg)](cursor://anysphere.cursor-deeplink/mcp/install?name=partspec&config=eyJ1cmwiOiJodHRwczovL21jcC5wYXJ0c3BlYy5kZXYvbWNwIn0%3D)
[![Install in VS Code](https://img.shields.io/badge/VS_Code-Install_PartSpec-0098FF?logo=visualstudiocode&logoColor=white)](vscode:mcp/install?%7B%22name%22%3A%22partspec%22%2C%22type%22%3A%22http%22%2C%22url%22%3A%22https%3A%2F%2Fmcp.partspec.dev%2Fmcp%22%7D)

Stdio MCP bridges and an agent skill for [PartSpec](https://partspec.dev). The catalog holds 13,542 STEP models, and 2,164 of them are audited trusted parts. 73 parametric OpenCASCADE generators build more sizes on demand. Each part ships a `part.json` with a canonical coordinate frame, mounting holes, mating faces, keep-out zones, fit checks, and an SPDX license. Parts have studio 3D renders at `preview.png`. No login and no API key are needed.

- Website: https://partspec.dev
- Remote Streamable HTTP MCP: `https://mcp.partspec.dev/mcp`
- Official MCP Registry name: `dev.partspec/partspec`
- Agent documentation: https://partspec.dev/llms.txt
- REST API schema: https://partspec.dev/openapi.json

## One-click install

- Cursor: use the Install in Cursor badge above.
- VS Code: use the Install in VS Code badge above.

## Command line install

Claude Code:

```bash
claude mcp add --transport http partspec https://mcp.partspec.dev/mcp
```

Codex:

```bash
codex mcp add partspec --url https://mcp.partspec.dev/mcp
```

Stdio bridges, for clients that cannot speak HTTP:

```bash
npx -y partspec-mcp
uvx partspec-mcp
```

Agent Skill:

```bash
npx skills add rrrrrremy/partspec-mcp
```

Claude Code also reads the plugin manifests in `.claude-plugin/`, which bundle the skill and the remote server.

## JSON configuration

Remote Streamable HTTP, recommended:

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

Node.js stdio bridge, published on npm as [`partspec-mcp`](https://www.npmjs.com/package/partspec-mcp):

```json
{
  "mcpServers": {
    "partspec": {
      "command": "npx",
      "args": ["-y", "partspec-mcp"]
    }
  }
}
```

Python stdio bridge, published on PyPI as [`partspec-mcp`](https://pypi.org/project/partspec-mcp/):

```json
{
  "mcpServers": {
    "partspec": {
      "command": "uvx",
      "args": ["partspec-mcp"]
    }
  }
}
```

Set `PARTSPEC_MCP_URL` to override the endpoint. The default is `https://mcp.partspec.dev/mcp`.

## Agent skill

[`skills/partspec/SKILL.md`](skills/partspec/SKILL.md) teaches CAD coding agents to search the catalog, filter by license with `permissive_only`, generate standard sizes, check fits in a BOM, call `place_part` for transforms, and choose between `envelope` and `full` STEP files. It works with build123d, CadQuery, FreeCAD, and SolidCraft.

## Examples

All scripts use only the Python standard library for HTTP. Pass `--no-log` so your test requests stay out of PartSpec traffic metrics.

- [`examples/nema17_drive_assembly.py`](examples/nema17_drive_assembly.py) fetches a Pololu NEMA 17 bracket, an SK12 shaft support, a 6806 bearing, and an M3x10 screw found by search. It reads each datum name, requests placement transforms from `POST /api/place`, and downloads the envelope STEP files. When build123d is installed, it also writes one combined assembly STEP file.
- [`examples/cadquery_bracket_bom.py`](examples/cadquery_bracket_bom.py) sends four needs to `POST /api/bom` and prints part IDs, licenses, fit check notes, and CadQuery placement hints.
- [`examples/freecad_mcp_pairing.md`](examples/freecad_mcp_pairing.md) shows how to run PartSpec next to `freecad-mcp`, `cadquery-mcp`, or `blender-mcp`.

```bash
python3 examples/cadquery_bracket_bom.py --no-log
python3 examples/nema17_drive_assembly.py --no-log --out ./out
```

## License

MIT. See [`LICENSE`](LICENSE). Each catalog STEP file carries its own SPDX license in `part.json`.
