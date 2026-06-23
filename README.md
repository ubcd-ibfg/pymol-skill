# PyMOL Scripting Skill for Claude

A Claude skill for generating and controlling **PyMOL**, the molecular visualization system. Works in two modes: **script generation** (outputs `.pml` or `.py` files) and **live control** via the [PyMOL MCP Server](https://github.com/vrtejus/pymol-mcp) for real-time, conversational structural biology.

---

## What This Skill Does

When installed, this skill teaches Claude how to:

- Generate complete, runnable PyMOL scripts (`.pml` command scripts or `.py` Python API scripts)
- Use the correct PyMOL selection algebra to target atoms, residues, chains, and regions
- Set up publication-quality molecular figures with proper ray tracing, coloring, and lighting
- Perform structural alignment, superposition, and RMSD calculations
- Build movies and animations with keyframes and scene transitions
- Control a running PyMOL session in real time via the PyMOL MCP server
- Execute multi-step structural biology workflows conversationally

---

## Installation

### For Claude Desktop / Claude Code

1. Download the latest `pymol-skill.skill` file from the [Releases](https://github.com/ubcd-ibfg/pymol-skill/releases) page
2. Open **Claude Desktop** or **Claude Code**
3. Go to **Settings → Skills** (or **⚙️ → Skills**)
4. Click **Install Skill** and select the downloaded `.skill` file
5. The skill is now available in all Claude conversations

### For VS Code (with GitHub Copilot Chat)

VS Code doesn't natively support Claude skills, but you have two options:

**Option A: Use GitHub Copilot Chat Extension**
- Install [GitHub Copilot Chat](https://marketplace.visualstudio.com/items?itemName=GitHub.copilot-chat) in VS Code
- This integrates Claude-powered chat into VS Code's editor
- You can still reference the skill's documentation and generate PyMOL scripts in chat
- Ask Claude to generate PyMOL scripts directly in the chat

**Option B: Use Cursor IDE** (Recommended for full skill support)
- Download [Cursor](https://cursor.com), a VS Code-compatible editor with Claude integration
- Go to **Settings → Skills** in Cursor
- Install the `.skill` file using the same process as Claude Desktop
- Full skill support with native integration

### From Source (for Development)

```bash
git clone https://github.com/ubcd-ibfg/pymol-skill.git
cd pymol-skill
```

To package manually:

```bash
tar -czf pymol-skill.skill .
```

Then install the resulting `.skill` file as above.

### Setting Up PyMOL MCP (for Live Control)

To enable Claude to directly control a running PyMOL session, you need the PyMOL MCP server. This creates a two-way bridge between Claude and PyMOL via the Model Context Protocol.

#### Prerequisites

- PyMOL installed on your system
- Claude Desktop app
- Python 3.10+
- [uv](https://docs.astral.sh/uv/getting-started/installation/) package manager

#### Step 1: Install the MCP server

```bash
git clone https://github.com/vrtejus/pymol-mcp
cd pymol-mcp
python -m venv venv
source venv/bin/activate   # macOS/Linux
# venv\Scripts\activate    # Windows
pip install mcp
```

#### Step 2: Configure Claude Desktop

Open Claude Desktop → **Settings → Developer → Edit Config** and add:

```json
{
  "mcpServers": {
    "pymol": {
      "command": "/absolute/path/to/pymol-mcp/venv/bin/python",
      "args": ["/absolute/path/to/pymol-mcp/pymol_mcp_server.py"]
    }
  }
}
```

> Replace paths with your actual absolute paths. Use forward slashes on Windows.

#### Step 3: Install the PyMOL plugin

1. Open PyMOL → **Plugin → Plugin Manager → Install New Plugin**
2. Navigate to `pymol-mcp/pymol-mcp-socket-plugin/__init__.py`
3. Install and restart PyMOL

#### Step 4: Start the connection

1. In PyMOL: **Plugin → PyMOL MCP Socket Plugin → Start Listening**
2. Status should show "Listening on port 9876"
3. In Claude Desktop, the hammer icon confirms the tools are available

---

## Repository Structure

```
pymol-scripting/
├── SKILL.md                          # Main skill (Claude reads this)
├── references/
│   ├── selection-algebra.md          # Complete selection operator table
│   ├── commands-reference.md         # All ~200 PyMOL commands categorized
│   └── scripting-patterns.md         # Python API patterns and recipes
├── examples/
│   ├── publication-figure.pml        # Publication-quality figure
│   ├── binding-site-analysis.pml     # Binding site visualization
│   ├── multi-structure-alignment.py  # Batch alignment script
│   ├── bfactor-heatmap.py            # B-factor coloring script
│   └── movie-rotation.pml            # Simple rotation movie
├── docs/
│   └── mcp-tools-reference.md        # PyMOL MCP tool documentation
├── README.md                         # This file
├── LICENSE
└── .gitignore
```

---

## Examples & Use Cases

### 1. Publication-Quality Figure

**Prompt:** *"Make a publication figure of PDB 4HHB (hemoglobin) — cartoon colored by chain, ligands as sticks, white background, 300 DPI"*

Claude generates (see `examples/publication-figure.pml`):

```pml
# Publication figure: Hemoglobin (4HHB) colored by chain
# Run: pymol publication-figure.pml
# Or:  @publication-figure.pml   (from PyMOL command line)

fetch 4HHB, async=0
remove solvent

# Representations
show_as cartoon, polymer.protein
show sticks, organic
util.cbag organic

# Color by chain
color marine, chain A
color forest, chain B
color salmon, chain C
color wheat, chain D

# Appearance
set cartoon_fancy_helices, 1
set cartoon_highlight_color, grey70
bg_color white

# Render
orient
set ray_opaque_background, 1
set antialias, 2
ray 3000, 2000
png hemoglobin_figure.png, dpi=300
```

### 2. Binding Site Analysis

**Prompt:** *"Show the active site of 1HSG (HIV protease with inhibitor) — highlight residues within 5 Å of the ligand, show H-bonds"*

```pml
# Binding site analysis: HIV-1 Protease (1HSG)
# Run: @binding-site-analysis.pml

fetch 1HSG, async=0
remove solvent

# Setup representations
show_as cartoon, polymer.protein
set cartoon_transparency, 0.7

# Binding site
select ligand, organic
select binding_site, byres polymer.protein within 5 of ligand
show sticks, binding_site
show sticks, ligand
util.cbag ligand
color cyan, binding_site and elem C

# Hydrogen bonds
distance hbonds, ligand, binding_site, mode=2
set dash_color, yellow, hbonds
set dash_width, 2.0

# Labels
label binding_site and name CA, "%s%s" % (resn, resi)
set label_size, 12

# Orient and render
zoom binding_site or ligand, 5
bg_color white
ray 2400, 1800
png hiv_binding_site.png, dpi=300
```

### 3. Multi-Structure Alignment (Python)

**Prompt:** *"Align 5 kinase structures and color by RMSD"*

```python
#!/usr/bin/env pymol -cq
"""
Align multiple kinase structures, report RMSD, color by chain.
Run: pymol -cq multi-structure-alignment.py
"""
from pymol import cmd

structures = ["3ERT", "1ERR", "1A52", "3DT3", "2JFA"]
colors = ["red", "green", "blue", "yellow", "cyan"]
reference = structures[0]

# Fetch all
for pdb in structures:
    cmd.fetch(pdb, async_=0)

# Show as cartoon
for pdb, color in zip(structures, colors):
    cmd.show_as("cartoon", pdb)
    cmd.color(color, pdb)

# Align all to reference
print(f"\nAlignment results (reference: {reference}):")
print("-" * 45)
for pdb in structures[1:]:
    result = cmd.align(pdb, reference)
    rmsd = result[0]
    n_atoms = result[1]
    print(f"  {pdb} → {reference}: RMSD = {rmsd:.2f} Å ({n_atoms} atoms)")

# Render
cmd.orient()
cmd.bg_color("white")
cmd.set("ray_opaque_background", 1)
cmd.ray(3000, 2000)
cmd.png("kinase_alignment.png", dpi=300)
```

### 4. B-Factor Heatmap

**Prompt:** *"Color a structure by B-factor using a blue-white-red gradient"*

```python
#!/usr/bin/env pymol -cq
"""Color structure by B-factor with a blue-white-red gradient."""
from pymol import cmd

cmd.fetch("1UBQ", async_=0)
cmd.remove("solvent")
cmd.show_as("cartoon")
cmd.spectrum("b", "blue_white_red", "all")
cmd.set("cartoon_putty_scale_min", 0.5)
cmd.set("cartoon_putty_scale_max", 4.0)
cmd.orient()
cmd.bg_color("white")
cmd.ray(2400, 1800)
cmd.png("bfactor_heatmap.png", dpi=300)
```

### 5. Live MCP Control (Conversational)

When the PyMOL MCP server is connected, you can talk to Claude naturally and it will control PyMOL in real time:

> **You:** "Load 1UBQ and show it as a blue cartoon"
>
> **Claude:** *(calls `pymol_command` tool)* Done — 1UBQ is loaded and displayed as a blue cartoon.
>
> **You:** "Now highlight the lysine residues as yellow sticks"
>
> **Claude:** *(calls `pymol_command` tool)* Highlighted 7 lysine residues as yellow sticks.
>
> **You:** "Measure the distance between K48 and K63 alpha carbons"
>
> **Claude:** *(calls `pymol_command` tool)* Distance between K48 CA and K63 CA: 14.2 Å
>
> **You:** "Ray trace it at high resolution and save as ubiquitin_lysines.png"
>
> **Claude:** *(calls `pymol_command` tool)* Saved ray-traced image at 3000×2000 to ubiquitin_lysines.png

### 6. Protein–Protein Interface Analysis

**Prompt:** *"Analyze the interface between chains A and B of 1A2K — show contact residues, calculate buried surface area"*

```python
#!/usr/bin/env pymol -cq
"""Protein-protein interface analysis."""
from pymol import cmd, stored

cmd.fetch("1A2K", async_=0)
cmd.remove("solvent")

# Interface residues (within 4 Å)
cmd.select("interface_A", "byres chain A within 4 of chain B")
cmd.select("interface_B", "byres chain B within 4 of chain A")

# Representations
cmd.show_as("cartoon")
cmd.color("lightblue", "chain A")
cmd.color("lightorange", "chain B")
cmd.show("sticks", "interface_A or interface_B")
cmd.color("marine", "interface_A and elem C")
cmd.color("orange", "interface_B and elem C")

# Polar contacts at interface
cmd.distance("interface_hbonds", "interface_A", "interface_B", mode=2)
cmd.set("dash_color", "yellow", "interface_hbonds")

# Count interface residues
n_A = cmd.count_atoms("interface_A and name CA")
n_B = cmd.count_atoms("interface_B and name CA")
print(f"Interface residues: Chain A = {n_A}, Chain B = {n_B}")

# Surface area (total vs components)
area_complex = cmd.get_area("chain A or chain B")
area_A = cmd.get_area("chain A")
area_B = cmd.get_area("chain B")
bsa = (area_A + area_B - area_complex) / 2
print(f"Buried surface area: {bsa:.0f} Å²")

cmd.orient("interface_A or interface_B")
cmd.bg_color("white")
cmd.ray(3000, 2000)
cmd.png("interface_analysis.png", dpi=300)
```

### 7. Electrostatic Surface Visualization

**Prompt:** *"Show the electrostatic surface potential of lysozyme (1LYZ)"*

```pml
# Electrostatic surface of lysozyme
# Requires APBS plugin or pre-calculated map

fetch 1LYZ, async=0
remove solvent
h_add all

# Generate vacuum electrostatics (built-in, approximate)
util.protein_vacuum_esp 1LYZ, mode=2

# Or with pre-calculated APBS map:
# load 1LYZ_esp.dx, emap
# ramp_new eramp, emap, [-5, 0, 5], [red, white, blue]
# set surface_color, eramp, 1LYZ

orient
bg_color white
ray 2400, 1800
png lysozyme_esp.png, dpi=300
```

---

## Use Case Summary

| Use Case | Mode | Output |
|---|---|---|
| Publication figures | Script | `.pml` or `.py` file → PNG |
| Binding site analysis | Script or MCP | Visualization + measurements |
| Batch structure alignment | Script | `.py` file → RMSD table + PNG |
| Interactive exploration | MCP (live) | Real-time PyMOL control |
| Movie / animation | Script | `.pml` → frame PNGs → video |
| Protein–protein interface | Script | `.py` → buried SA + contacts |
| Electrostatic surfaces | Script | `.pml` → ESP visualization |
| Custom PyMOL extensions | Script | `.py` with `cmd.extend` |
| Crystallographic analysis | Script or MCP | Symmetry mates, unit cells |
| Trajectory visualization | Script | `.py` → multi-state movies |

---

## Contributing

Contributions are welcome. To add new example scripts or improve the skill:

1. Fork the repository
2. Add your changes (new examples go in `examples/`, reference updates in `references/`)
3. Submit a pull request

---

## License

MIT License. See [LICENSE](LICENSE) for details.

---

## Acknowledgments

- [PyMOL Wiki](https://pymolwiki.org) — community documentation
- [PyMOL MCP](https://github.com/vrtejus/pymol-mcp) by vrtejus — MCP server for live control
- [Molecule MCP](https://github.com/ChatMol/molecule-mcp) by ChatMol — alternative MCP with ChimeraX + GROMACS support
