# partspec-mcp

mcp-name: dev.partspec/partspec

Zero-dependency Python stdio-to-HTTP MCP proxy for [PartSpec](https://partspec.dev) (`https://mcp.partspec.dev/mcp`).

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

Override the target endpoint with `PARTSPEC_MCP_URL` (defaults to `https://mcp.partspec.dev/mcp`).
Requires Python >= 3.11.
