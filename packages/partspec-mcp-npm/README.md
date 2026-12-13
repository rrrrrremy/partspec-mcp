# partspec-mcp

Zero-dependency stdio-to-HTTP MCP proxy for [PartSpec](https://partspec.dev) (`https://mcp.partspec.dev/mcp`).

## Usage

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

Override the target endpoint with `PARTSPEC_MCP_URL` (defaults to `https://mcp.partspec.dev/mcp`).
Requires Node.js >= 18.
