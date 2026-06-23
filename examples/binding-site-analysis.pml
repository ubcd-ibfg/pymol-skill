# Binding Site Analysis: HIV-1 Protease with Inhibitor (1HSG)
# =============================================================
# Run: @binding-site-analysis.pml
#
# Highlights the binding pocket, shows hydrogen bonds between
# the ligand and surrounding residues, and labels contact residues.

fetch 1HSG, async=0
remove solvent

# Base representation — transparent cartoon
show_as cartoon, polymer.protein
set cartoon_transparency, 0.7

# Select and show ligand
select ligand, organic
show sticks, ligand
util.cbag ligand

# Binding site: all residues within 5 Å of ligand
select binding_site, byres polymer.protein within 5 of ligand
show sticks, binding_site
color cyan, binding_site and elem C

# Hydrogen bonds (polar contacts)
distance hbonds, ligand, binding_site, mode=2
set dash_color, yellow, hbonds
set dash_width, 2.0
set dash_gap, 0.15

# Label binding site residues (CA atoms only for clarity)
label binding_site and name CA, "%s%s" % (resn, resi)
set label_size, 12
set label_color, black
set label_font_id, 7

# Orient on binding site and render
zoom binding_site or ligand, 5
bg_color white
set ray_opaque_background, 1
set antialias, 2
ray 2400, 1800
png hiv_binding_site.png, dpi=300
