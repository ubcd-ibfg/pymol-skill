# PyMOL Python Scripting Patterns

## Script Basics

**PML scripts (.pml):** Run with `@script.pml`. Bare PyMOL commands, one per line.

**Python scripts (.py):** Run with `run script.py` or `pymol -cq script.py`. Use `from pymol import cmd`.

Note: Python 3 reserves `async`, so use `async_=0` (trailing underscore) in Python API calls.

## The `stored` Module

Bridge between Python and PyMOL's expression evaluator:
```python
from pymol import cmd, stored
stored.data = []
cmd.iterate("name CA", "stored.data.append((resn, resi, chain, b))")
```

## Iterate & Alter

### Read properties
```python
stored.residues = []
cmd.iterate("name CA and chain A", "stored.residues.append((resn, resi, b))")

stored.chains = set()
cmd.iterate("all", "stored.chains.add(chain)")
```

### Read coordinates
```python
stored.coords = []
cmd.iterate_state(1, "name CA", "stored.coords.append((x, y, z))")
```

### Modify properties
```python
cmd.alter("all", "b=0")
cmd.alter("resn ALA", "b=1.0")
cmd.alter("segi A", "chain='X'")
cmd.rebuild()
cmd.recolor()
```

### Modify coordinates
```python
cmd.alter_state(1, "all", "(x,y,z) = (x+10, y, z)")
cmd.rebuild()
```

## Custom Commands

```python
from pymol import cmd

def highlight_site(target="organic", radius="5.0", color="yellow"):
    """
    DESCRIPTION
        Highlights residues near a target selection.
    USAGE
        highlight_site [target [, radius [, color]]]
    """
    radius = float(radius)
    cmd.select("site", f"byres polymer.protein within {radius} of ({target})")
    cmd.show("sticks", "site")
    cmd.color(color, "site and elem C")
    cmd.zoom(f"site or ({target})", 3)

cmd.extend("highlight_site", highlight_site)
```

Decorator syntax (PyMOL 1.6+):
```python
@cmd.extend
def my_command(selection="all"):
    cmd.show("sticks", selection)
```

## Batch Processing

```python
import os
from pymol import cmd

for filename in os.listdir("/path/to/pdbs"):
    if not filename.endswith(".pdb"):
        continue
    name = filename[:-4]
    cmd.load(os.path.join("/path/to/pdbs", filename), name)
    cmd.show_as("cartoon", name)
    cmd.orient(name)
    cmd.ray(2400, 1800)
    cmd.png(f"/path/to/output/{name}.png", dpi=300)
    cmd.delete(name)
```

## Coordinate Math with NumPy

```python
import numpy as np
from pymol import cmd, stored

stored.xyz = []
cmd.iterate_state(1, "name CA", "stored.xyz.append([x, y, z])")
coords = np.array(stored.xyz)

com = coords.mean(axis=0)
rg = np.sqrt(np.mean(np.sum((coords - com)**2, axis=1)))
print(f"Radius of gyration: {rg:.2f} Å")
```

## Getting Selection Info

```python
n = cmd.count_atoms("organic")            # count
objects = cmd.get_names("objects")          # list objects
obj_type = cmd.get_type("myobj")           # "object:molecule", etc.
coords = cmd.get_coords("name CA", 1)      # numpy array (N, 3)

model = cmd.get_model("name CA and chain A")
for atom in model.atom:
    print(f"{atom.chain}/{atom.resn}{atom.resi}: B={atom.b:.1f}")
```

## Multi-State Objects

```python
n_states = cmd.count_states("myobj")
cmd.frame(5)                               # go to state 5
cmd.create("state5", "myobj", 5, 1)        # extract state
cmd.split_states("myobj")                  # split all
```

## Headless Rendering

```bash
pymol -cq script.py                        # no GUI, quit after
pymol -cq -d "fetch 1ubq; show_as cartoon; ray; png out.png; quit"
```

```python
cmd.feedback("disable", "all", "everything")
cmd.fetch("1ubq", async_=0)
cmd.show_as("cartoon")
cmd.ray(3000, 2000)
cmd.png("figure.png", dpi=300)
cmd.quit()
```

## pymol2 (Independent Instances)

```python
import pymol2

with pymol2.PyMOL() as p:
    p.cmd.fetch("1ubq", async_=0)
    p.cmd.show_as("cartoon")
    p.cmd.ray(2400, 1800)
    p.cmd.png("output.png", dpi=300)
```

## CGO (Custom 3D Graphics)

```python
from pymol.cgo import *
from pymol import cmd

obj = [
    COLOR, 1.0, 0.0, 0.0,
    SPHERE, 10.0, 10.0, 10.0, 2.0,
]
cmd.load_cgo(obj, "my_sphere")
```

## Command-Line Flags

| Flag | Description |
|------|-------------|
| `-c` | No GUI |
| `-q` | Quiet (no splash) |
| `-r` | Run script then show GUI |
| `-d "cmds"` | Execute commands on startup |
| `-l FILE` | Log commands |
