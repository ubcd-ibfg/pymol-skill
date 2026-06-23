---
name: pymol-scripting
description: >
  Generate PyMOL scripts (.pml) and Python scripts for controlling PyMOL, the molecular visualization system,
  and control a live PyMOL session via the PyMOL MCP server.
  Use this skill whenever the user asks to visualize, render, color, align, or manipulate molecular structures
  in PyMOL — including generating PyMOL command scripts, Python API scripts using `from pymol import cmd`,
  writing custom PyMOL extensions via `cmd.extend`, creating publication-quality molecular figures,
  building movies/animations, working with selections and representations, or automating any PyMOL workflow.
  Also trigger when the user mentions PDB files, protein structures, molecular surfaces, ray tracing in PyMOL,
  cartoon representations, stick models, electrostatic surfaces, or anything involving structural biology
  visualization through PyMOL. Even casual mentions like "make a nice figure of this protein", "color by chain",
  "align these two structures", or "show the binding site" should trigger this skill if PyMOL is the context.
  Also trigger when the user wants to interact with PyMOL in real time through the PyMOL MCP server,
  including commands like "load this in PyMOL", "show me the structure", or "control PyMOL".
---

# PyMOL Scripting Skill

This skill helps generate scripts to control PyMOL, the molecular visualization system, and optionally control a live PyMOL session via the PyMOL MCP server. PyMOL supports two scripting interfaces: **PML command scripts** (.pml) and **Python scripts** (.py) using the `pymol.cmd` API. A third mode — **MCP live control** — sends commands directly to a running PyMOL instance.

## Choosing the Right Mode

**PML scripts (.pml)** — For straightforward visualization: loading structures, setting representations, coloring, orienting views, rendering images. Run with `@script.pml` in PyMOL.

**Python scripts (.py)** — For logic, loops, data processing, coordinate manipulation, custom functions, or external library integration. Run with `run script.py` in PyMOL or `pymol -cq script.py`.

**MCP live control** — For real-time, conversational interaction with a running PyMOL session. Claude sends commands via the PyMOL MCP server's tools. Use this when the user wants immediate visual feedback or iterative exploration.

## MCP Live Control

When a PyMOL MCP server is connected, Claude can directly control a running PyMOL instance. The MCP server exposes tools that send commands over a socket connection to a PyMOL plugin.

### Available MCP Tools

The PyMOL MCP server (from [vrtejus/pymol-mcp](https://github.com/vrtejus/pymol-mcp)) exposes these tool categories:

**`pymol_command`** — Send any PML command to PyMOL. This is the primary tool. It accepts a raw PyMOL command string and returns the result.

**`pymol_execute_code`** — Run arbitrary Python code inside PyMOL's interpreter. Use for complex operations that need loops, conditionals, or data extraction.

**`pymol_fetch`** — Fetch a structure from PDB by code.

**`pymol_show`** / **`pymol_hide`** / **`pymol_color`** — Shortcut tools for common representation and coloring operations.

**`pymol_select`** — Create named selections.

**`pymol_align`** / **`pymol_super`** — Structural alignment tools.

**`pymol_measure`** — Distance, angle, and dihedral measurements.

**`pymol_ray`** / **`pymol_png`** — Rendering and image export.

### MCP Usage Patterns

When using MCP tools to control PyMOL:

1. **Build commands incrementally** — send one operation at a time so the user sees each change in their PyMOL window. Don't batch 20 commands into one call unless the user asks for a script.

2. **Use `pymol_command` for simple PML** — most single-line operations:
   ```
   tool: pymol_command
   command: "fetch 1UBQ, async=0"
   ```

3. **Use `pymol_execute_code` for multi-line Python** — when you need logic:
   ```
   tool: pymol_execute_code
   code: |
     from pymol import cmd, stored
     stored.res = []
     cmd.iterate("name CA and chain A", "stored.res.append((resn, resi))")
     print(f"Found {len(stored.res)} residues")
   ```

4. **Report results conversationally** — after a measurement or calculation, summarize the result in natural language. "The distance between K48 CA and K63 CA is 14.2 Å."

5. **Confirm destructive operations** — before `delete all`, `reinitialize`, or `remove`, confirm with the user.

Read `docs/mcp-tools-reference.md` for the complete tool specification.

## Core Concepts

### Loading Structures

```pml
# From PDB (downloads from RCSB)
fetch 1ubq, async=0

# From local file
load /path/to/structure.pdb
load structure.cif

# Multiple structures
fetch 1ubq 2ubq 3ubq
```

### Selection Language

PyMOL's selection language is central to almost every operation. Read `references/selection-algebra.md` for the complete operator table. Key patterns:

```pml
# By chain, residue, atom name
select active_site, chain A and resi 100-120 and name CA+CB

# By residue type
select aromatics, resn PHE+TYR+TRP

# Chemical classes
select lig, organic
select wat, solvent
select prot, polymer.protein
select na, polymer.nucleic

# Proximity
select near_lig, byres polymer.protein within 5 of organic

# By properties
select flexible, b > 60
select helix, ss H

# Logic
select interface, (chain A and byres chain A within 4 of chain B)
```

### Representations

```pml
show cartoon, polymer.protein
show sticks, organic
show spheres, metals
show surface, chain A

hide everything, all
show_as cartoon, polymer.protein    # exclusive (hides all others first)
```

**Types:** `lines`, `sticks`, `spheres`, `cartoon`, `ribbon`, `surface`, `mesh`, `dots`, `nb_spheres`

### Coloring

```pml
color green, chain A
spectrum b, blue_white_red, all       # by B-factor
util.cbc                               # color by chain
util.cbag organic                      # color by atom, carbon=green
set_color myblue, [0.2, 0.4, 0.8]    # custom RGB
color myblue, chain A
```

### Camera & View

```pml
orient                    # auto-orient
zoom organic, 5           # zoom to selection + buffer
center resi 100           # center view
turn x, 90                # rotate camera
get_view                  # print view matrix
set_view (...)            # restore view matrix
```

### Settings

```pml
set cartoon_fancy_helices, 1
set transparency, 0.5, chain A
set stick_radius, 0.15
bg_color white
set label_size, 14
```

Read `references/commands-reference.md` for the full settings list.

### Publication Rendering

```pml
bg_color white
set ray_opaque_background, 1
set antialias, 2
set ray_shadows, 1
ray 3000, 2000
png output.png, dpi=300
```

### Structural Alignment

```pml
align mobile, target             # sequence-based
super mobile, target             # structure-based
cealign target, mobile           # CE algorithm
rms_cur mobile, target           # RMSD without moving
```

### Measurements

```pml
distance d1, /1ubq//A/10/CA, /1ubq//A/20/CA
distance hbonds, chain A, chain B, mode=2    # polar contacts
angle a1, atom1, atom2, atom3
dihedral dih1, atom1, atom2, atom3, atom4
```

### Movies

```pml
mset 1 x360
util.mroll 1, 360, 1
mpng frame_                       # export frames
```

### Labels

```pml
label name CA and resi 100, resn+resi
label all, ""                     # clear
```

## Python API

For complex tasks, use the `pymol.cmd` API. Read `references/scripting-patterns.md`.

```python
from pymol import cmd, stored

cmd.fetch("1ubq", async_=0)
cmd.show_as("cartoon")

# Extract data
stored.data = []
cmd.iterate("name CA", "stored.data.append((resn, resi, b))")

# Modify properties
cmd.alter("chain A", "b=50.0")

# Custom command
@cmd.extend
def highlight_site(selection="organic", radius="5.0"):
    radius = float(radius)
    cmd.select("site", f"byres polymer.protein within {radius} of ({selection})")
    cmd.show("sticks", "site")
```

### Headless Rendering

```bash
pymol -cq script.py              # no GUI, quit after
pymol -cq -d "fetch 1ubq; show_as cartoon; ray; png out.png; quit"
```

## Output Guidelines

1. **Always output a complete, runnable script** saved to `/mnt/user-data/outputs/`. Use `.pml` for simple tasks, `.py` for logic-heavy tasks.

2. **Add comments** explaining each block.

3. **Include a header** with description and run instructions.

4. **Use `async=0` / `async_=0`** with `fetch` to ensure loading completes before subsequent commands.

5. **Prefer `show_as` over `show`** when you want exclusive representations.

6. **For publication figures**, always include: `bg_color white`, appropriate `ray` resolution (≥2400×1800), `set antialias, 2`.

7. **When using MCP**, send commands incrementally and report results conversationally.

## Reference Files

- `references/selection-algebra.md` — Complete selection operator table. Read for complex selections.
- `references/commands-reference.md` — All PyMOL commands categorized. Read when looking for the right command.
- `references/scripting-patterns.md` — Python API patterns: iterate/alter, batch processing, custom extensions. Read for Python tasks.
- `docs/mcp-tools-reference.md` — PyMOL MCP server tool specifications. Read when controlling PyMOL live.
