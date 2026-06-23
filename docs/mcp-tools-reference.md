# PyMOL MCP Server — Tool Reference

This document describes the tools exposed by the PyMOL MCP server ([vrtejus/pymol-mcp](https://github.com/vrtejus/pymol-mcp)). The server communicates with a running PyMOL instance over a socket connection (default port 9876). A PyMOL plugin listens for incoming commands and executes them in PyMOL's Python interpreter.

## Architecture

```
Claude ←→ MCP Server (pymol_mcp_server.py) ←→ Socket ←→ PyMOL Plugin (port 9876)
```

The MCP server parses natural-language-style commands, maps them to PyMOL Python API calls, and sends them to PyMOL via the socket. Responses (success/error, output text) flow back through the same channel.

## Tool Categories

### 1. `pymol_command` — Execute PML Command

The primary tool. Sends a single PyMOL PML command string.

**Input:** A PML command exactly as you'd type in the PyMOL command line.

**Supported commands** (non-exhaustive):

| Category | Commands |
|---|---|
| Visualization | `show`, `hide`, `as`, `color`, `spectrum`, `cartoon`, `label` |
| View | `center`, `orient`, `zoom`, `reset`, `turn`, `move`, `clip` |
| File I/O | `load`, `fetch`, `save`, `png` |
| Selection | `select`, `deselect` |
| Objects | `create`, `extract`, `delete`, `remove`, `copy` |
| Alignment | `align`, `super`, `cealign`, `intra_fit`, `intra_rms` |
| Measurement | `distance`, `angle`, `dihedral` |
| Settings | `set`, `unset`, `bg_color` |
| Editing | `alter`, `alter_state`, `h_add`, `bond`, `unbond` |
| Rendering | `ray`, `draw`, `mpng` |
| Movies | `mset`, `mplay`, `mstop`, `frame`, `scene` |
| Utility | `util.cbc`, `util.cbag`, `util.cbac`, `util.cbay`, `util.ss`, `util.rainbow` |
| System | `rebuild`, `refresh`, `cd`, `pwd`, `ls`, `viewport` |

**Error patterns the server detects:**

| Error Type | Meaning |
|---|---|
| `SYNTAX_ERROR` | Invalid command syntax |
| `SELECTION_ERROR` | Selection doesn't exist or matches no atoms |
| `OBJECT_NOT_FOUND` | Referenced object doesn't exist |
| `FILE_ERROR` | Can't read/write file |
| `PARAMETER_ERROR` | Wrong number or type of parameters |

### 2. `pymol_execute_code` — Execute Python Code

Sends arbitrary Python code to run inside PyMOL's Python interpreter. The code has access to the `pymol` module, `cmd`, and `stored`.

**When to use:** Multi-line logic, loops, data extraction, coordinate math, anything that needs Python rather than a single PML command.

**Example:**
```python
from pymol import cmd, stored

stored.residues = []
cmd.iterate("name CA and chain A", "stored.residues.append((resn, resi, b))")

high_b = [(r, i, b) for r, i, b in stored.residues if b > 50]
print(f"Residues with B > 50: {len(high_b)}")
for resn, resi, b in high_b:
    print(f"  {resn}{resi}: B={b:.1f}")
```

### 3. Convenience Tools

These wrap common PML commands for cleaner invocation:

| Tool | Maps to | Parameters |
|---|---|---|
| `pymol_fetch` | `fetch CODE, async=0` | `code` (PDB ID) |
| `pymol_show` | `show REP, SELE` | `representation`, `selection` |
| `pymol_hide` | `hide REP, SELE` | `representation`, `selection` |
| `pymol_color` | `color COLOR, SELE` | `color`, `selection` |
| `pymol_select` | `select NAME, EXPR` | `name`, `expression` |
| `pymol_align` | `align MOBILE, TARGET` | `mobile`, `target` |
| `pymol_super` | `super MOBILE, TARGET` | `mobile`, `target` |
| `pymol_ray` | `ray W, H` | `width`, `height` |
| `pymol_png` | `png FILE` | `filename` |

## Response Format

All tools return JSON:

```json
{
  "status": "success",
  "result": {
    "executed": true,
    "output": "optional text output from PyMOL",
    "error": null
  }
}
```

On failure:

```json
{
  "status": "error",
  "message": "Description of what went wrong",
  "result": {
    "executed": false,
    "output": null,
    "error": "Detailed error message"
  }
}
```

## Usage Guidelines for Claude

1. **Check connection first.** If a tool call fails with a connection error, tell the user to verify that the PyMOL plugin is listening on port 9876.

2. **Send commands one at a time** during interactive use. This lets the user see each change in their PyMOL window.

3. **Use `pymol_command` for single operations** — it's the most versatile tool.

4. **Use `pymol_execute_code` for data extraction** — when you need to read atom properties, calculate statistics, or run Python logic.

5. **Always use `async=0` with fetch** to ensure the structure loads before the next command.

6. **Report measurements** in natural language after calling a measurement tool.

7. **Confirm destructive operations** (`delete all`, `reinitialize`, `remove`) before executing.

8. **Handle errors gracefully.** If a selection doesn't match any atoms, explain what went wrong and suggest corrections.

## Alternative MCP Servers

The [ChatMol/molecule-mcp](https://github.com/ChatMol/molecule-mcp) project provides an alternative MCP server that also supports ChimeraX and GROMACS. Configuration:

```json
{
  "mcpServers": {
    "pymol": {
      "command": "/path/to/mcp",
      "args": ["run", "/path/to/molecule-mcp/pymol_server.py"]
    }
  }
}
```

This server uses the `chatmol` library and requires `pip install "mcp[cli]" chatmol`.
