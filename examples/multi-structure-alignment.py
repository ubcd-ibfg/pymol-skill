#!/usr/bin/env pymol -cq
"""
Multi-Structure Alignment: Compare kinase structures
=====================================================
Run:  pymol -cq multi-structure-alignment.py
Or:   pymol -r multi-structure-alignment.py   (with GUI)

Fetches multiple kinase structures, aligns them to a reference,
reports RMSD values, and renders a composite figure.
"""

from pymol import cmd

# Configuration
structures = ["3ERT", "1ERR", "1A52", "3DT3", "2JFA"]
colors = ["tv_red", "tv_green", "tv_blue", "tv_yellow", "cyan"]
reference = structures[0]

# Fetch all structures
for pdb in structures:
    cmd.fetch(pdb, async_=0)

# Set up representations
for pdb, color in zip(structures, colors):
    cmd.show_as("cartoon", pdb)
    cmd.color(color, pdb)

# Align all to reference and report RMSD
print(f"\n{'='*50}")
print(f"Structural Alignment Results")
print(f"Reference: {reference}")
print(f"{'='*50}")

for pdb in structures[1:]:
    result = cmd.align(pdb, reference)
    rmsd = result[0]
    n_atoms = result[1]
    n_cycles = result[2]
    print(f"  {pdb} → {reference}:  RMSD = {rmsd:.2f} Å  "
          f"({n_atoms} aligned atoms, {n_cycles} refinement cycles)")

print(f"{'='*50}\n")

# Render
cmd.orient()
cmd.bg_color("white")
cmd.set("ray_opaque_background", 1)
cmd.set("antialias", 2)
cmd.ray(3000, 2000)
cmd.png("kinase_alignment.png", dpi=300)
print("Saved: kinase_alignment.png")
