#!/usr/bin/env pymol -cq
"""
B-Factor Heatmap: Color structure by temperature factor
========================================================
Run: pymol -cq bfactor-heatmap.py

Colors protein by B-factor using a blue→white→red gradient.
High B-factor = more flexible / disordered regions.
"""

from pymol import cmd, stored

pdb_code = "1UBQ"

cmd.fetch(pdb_code, async_=0)
cmd.remove("solvent")

# Cartoon colored by B-factor
cmd.show_as("cartoon")
cmd.spectrum("b", "blue_white_red", "all")

# Report B-factor statistics
stored.bfactors = []
cmd.iterate("name CA", "stored.bfactors.append(b)")

if stored.bfactors:
    avg_b = sum(stored.bfactors) / len(stored.bfactors)
    min_b = min(stored.bfactors)
    max_b = max(stored.bfactors)
    print(f"\nB-factor statistics for {pdb_code}:")
    print(f"  Min:  {min_b:.1f}")
    print(f"  Max:  {max_b:.1f}")
    print(f"  Mean: {avg_b:.1f}")
    print(f"  Range mapped: blue ({min_b:.0f}) → white → red ({max_b:.0f})\n")

# Render
cmd.orient()
cmd.bg_color("white")
cmd.set("ray_opaque_background", 1)
cmd.set("antialias", 2)
cmd.ray(2400, 1800)
cmd.png(f"{pdb_code}_bfactor.png", dpi=300)
print(f"Saved: {pdb_code}_bfactor.png")
