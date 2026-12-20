# Companion MCP configs

These configs pair PartSpec (`https://mcp.partspec.dev/mcp`) with a CAD modeling MCP server in the same client. PartSpec supplies measured STEP files, mounting datums, placement transforms, and SPDX licenses. The companion server creates geometry, imports the STEP files, and exports the assembly.

- [`mcp_build123d.json`](mcp_build123d.json) pairs PartSpec with [`build123d-mcp`](https://github.com/pzfreo/build123d-mcp).
- [`mcp_freecad.json`](mcp_freecad.json) pairs PartSpec with [`freecad-mcp`](https://github.com/neka-nat/freecad-mcp).
- [`mcp_cadquery.json`](mcp_cadquery.json) pairs PartSpec with [`cadquery-mcp`](https://github.com/CadQuery/cadquery-contrib/tree/master/mcp-server).
- [`AGENTS_SNIPPET.md`](AGENTS_SNIPPET.md) gives a short rules block for `CLAUDE.md`, `AGENTS.md`, or `.cursorrules`.

Check each companion server's repository for host requirements such as a running FreeCAD instance or Python environment setup.
