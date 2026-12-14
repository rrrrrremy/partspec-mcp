# partspec-mcp

mcp-name: dev.partspec/partspec

Zero-dependency Python stdio-to-HTTP MCP proxy for [PartSpec](https://partspec.dev), which serves 13,542 STEP models and 73 parametric generators at `https://mcp.partspec.dev/mcp`. No login or API key is needed.

## Usage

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

Clients that support Streamable HTTP can skip the bridge:

```bash
claude mcp add --transport http partspec https://mcp.partspec.dev/mcp
codex mcp add partspec --url https://mcp.partspec.dev/mcp
```

Set `PARTSPEC_MCP_URL` to override the endpoint. The default is `https://mcp.partspec.dev/mcp`.

Requires Python 3.11 or later.
