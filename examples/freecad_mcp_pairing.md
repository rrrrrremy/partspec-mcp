# Pair PartSpec with a CAD MCP server

PartSpec supplies verified parts and placement transforms. A CAD MCP server builds the geometry around them. Register both servers in one client and let the agent call each for what it does best.

## FreeCAD

```json
{
  "mcpServers": {
    "partspec": {
      "type": "http",
      "url": "https://mcp.partspec.dev/mcp"
    },
    "freecad": {
      "command": "uvx",
      "args": ["freecad-mcp"]
    }
  }
}
```

## CadQuery

```json
{
  "mcpServers": {
    "partspec": {
      "type": "http",
      "url": "https://mcp.partspec.dev/mcp"
    },
    "cadquery": {
      "command": "uvx",
      "args": ["cadquery-mcp"]
    }
  }
}
```

## Blender

```json
{
  "mcpServers": {
    "partspec": {
      "type": "http",
      "url": "https://mcp.partspec.dev/mcp"
    },
    "blender": {
      "command": "uvx",
      "args": ["blender-mcp"]
    }
  }
}
```

Check each CAD server's own documentation for the exact package name and any host application it needs, such as a running FreeCAD or Blender instance. The commands above are the usual defaults.

## End-to-end prompt

Paste this into your agent after both servers connect:

```text
Build a NEMA 17 motor mount with PartSpec parts.

1. Call search_parts with permissive_only set to true for "Pololu NEMA 17 bracket",
   "SK12 shaft support", "6806 open bearing", and "M3x10 socket head cap screw".
2. Call bom with those four needs, with the screw quantity set to 4.
   Report every fit check and stop if the result lists a mismatch.
3. For each part, call place_part with the datum that bom returned and
   language set to the CAD server's language. Use these targets:
   bracket at [0, 0, 0], SK12 at [70, 0, 0], bearing at [-70, 0, 0].
4. Call download_part with detail "envelope" for each part.
5. Import the STEP files into the CAD server, apply the transforms from step 3,
   and run an interference check.
6. Export the assembly as STEP and list each part ID with its SPDX license.
```

## What to expect

The agent should use PartSpec for part IDs, datums, transforms, and licenses, and the CAD server for importing, moving, checking, and exporting. If the agent invents coordinates instead of calling `place_part`, tell it to read `frame.origin_definition` and the datum list first.

For a script version of this workflow, see [`nema17_drive_assembly.py`](nema17_drive_assembly.py).
