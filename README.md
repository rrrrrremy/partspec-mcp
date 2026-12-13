# PartSpec MCP

[![PartSpec MCP connector](https://glama.ai/mcp/connectors/dev.partspec/partspec/badges/score.svg)](https://glama.ai/mcp/connectors/dev.partspec/partspec)

Official stdio MCP bridges and agent skill for [PartSpec](https://partspec.dev) — **12,262+ verified STEP CAD models** and **68 on-demand OpenCASCADE parametric generators** with canonical coordinate frames, mounting holes, mating faces, keep-out zones, fit checks, and SPDX license metadata (`permissive_only` commercial-safe filter). Zero login, zero API keys, zero CAPTCHA walls.

- **Website:** https://partspec.dev
- **Remote Streamable HTTP MCP:** `https://mcp.partspec.dev/mcp`
- **Official MCP Registry:** `dev.partspec/partspec`
- **REST API & Docs:** https://partspec.dev/llms.txt · https://partspec.dev/openapi.json

## Quick Connect

### Remote Streamable HTTP (recommended)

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

### Node.js stdio bridge ([npm: `partspec-mcp`](https://www.npmjs.com/package/partspec-mcp))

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

### Python stdio bridge ([PyPI: `partspec-mcp`](https://pypi.org/project/partspec-mcp/))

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

Override the target endpoint with `PARTSPEC_MCP_URL` (defaults to `https://mcp.partspec.dev/mcp`).

## Agent Skill

Install or copy [`skills/partspec/SKILL.md`](skills/partspec/SKILL.md) to guide CAD coding agents (`build123d`, `CadQuery`, `FreeCAD`, `SolidCraft`) through search, `permissive_only` filtering, on-demand generation, BOM fit checks, `place_part` transforms, and `envelope` vs `full` STEP selection.

## License

MIT — see [`LICENSE`](LICENSE). Catalog STEP assets carry per-part SPDX licenses (see `part.json`).
