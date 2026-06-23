# Publication Figure: Hemoglobin (4HHB) colored by chain
# ========================================================
# Run in PyMOL:  @publication-figure.pml
# From terminal: pymol publication-figure.pml
#
# Produces a print-ready 300 DPI figure with white background,
# cartoon representation colored by chain, and heme groups as sticks.

# Load structure
fetch 4HHB, async=0
remove solvent

# Set up representations
show_as cartoon, polymer.protein
show sticks, organic
util.cbag organic

# Color each chain distinctly
color marine, chain A
color forest, chain B
color salmon, chain C
color wheat, chain D

# Cartoon styling
set cartoon_fancy_helices, 1
set cartoon_highlight_color, grey70
set cartoon_oval_length, 1.2

# Background and lighting
bg_color white
set ambient, 0.4
set specular, 0.15
set ray_shadows, 1

# Orient and render
orient
set ray_opaque_background, 1
set antialias, 2
ray 3000, 2000
png hemoglobin_figure.png, dpi=300
