# PyMOL Commands Reference — Categorized

## Input/Output
| Command | Description |
|---------|-------------|
| `fetch CODE` | Download from PDB (`fetch 1ubq, async=0`) |
| `load FILE` | Load structure from file (PDB, CIF, MOL2, SDF, etc.) |
| `load_traj FILE, obj` | Load trajectory onto existing object |
| `save FILE, sele` | Save structure/selection to file |
| `get_pdbstr sele` | Return PDB-format string |
| `delete name` | Delete object or selection |
| `reinitialize` | Reset PyMOL completely |
| `quit` | Exit PyMOL |

## View & Display
| Command | Description |
|---------|-------------|
| `zoom sele, buffer` | Zoom to selection with buffer (Å) |
| `center sele` | Center view on selection |
| `orient sele` | Orient to fill viewport |
| `reset` | Reset to default view |
| `turn axis, angle` | Rotate camera (axis: x, y, z) |
| `move axis, dist` | Translate camera |
| `clip near/far/slab, dist` | Adjust clipping |
| `get_view` / `set_view` | Print/restore view matrix |
| `bg_color color` | Background color |
| `viewport w, h` | Set viewport size |

## Representations
| Command | Description |
|---------|-------------|
| `show rep, sele` | Show representation |
| `hide rep, sele` | Hide representation |
| `show_as rep, sele` | Show exclusively (hides others) |
| `enable`/`disable name` | Toggle object visibility |

**Types:** `lines`, `sticks`, `spheres`, `cartoon`, `ribbon`, `surface`, `mesh`, `dots`, `nb_spheres`

## Coloring
| Command | Description |
|---------|-------------|
| `color COLOR, sele` | Color selection |
| `set_color name, [r,g,b]` | Define custom color (0-1) |
| `spectrum prop, palette, sele` | Color by spectrum |
| `util.cbc` | Color by chain |
| `util.cbag/cbac/cbay/cbam sele` | Color by atom (green/cyan/yellow/magenta carbon) |

## Selection
| Command | Description |
|---------|-------------|
| `select name, expr` | Create named selection |
| `deselect` | Clear selection markers |
| `count_atoms sele` | Count atoms |
| `get_names type` | List object/selection names |

## Editing
| Command | Description |
|---------|-------------|
| `create name, sele` | New object from selection |
| `remove sele` | Remove atoms |
| `h_add sele` | Add hydrogens |
| `alter sele, expr` | Modify atom properties |
| `alter_state state, sele, expr` | Modify coordinates |
| `split_states obj` | Split multi-state object |
| `undo` / `redo` | Undo/redo |

## Alignment
| Command | Description |
|---------|-------------|
| `align mobile, target` | Sequence-based alignment |
| `super mobile, target` | Structure-based superposition |
| `cealign target, mobile` | CE algorithm |
| `fit mobile, target` | RMS fit (same atom count) |
| `pair_fit a1,b1, a2,b2...` | Pairwise atom fitting |
| `rms_cur mobile, target` | RMSD without moving |

## Measurement
| Command | Description |
|---------|-------------|
| `distance name, a1, a2` | Measure distance |
| `distance name, s1, s2, mode=2` | Polar contacts (H-bonds) |
| `angle name, a1, a2, a3` | Measure angle |
| `dihedral name, a1,a2,a3,a4` | Measure dihedral |
| `get_area sele` | Surface area |
| `centerofmass sele` | Center of mass |

## Settings (Common)
**Cartoon:** `cartoon_fancy_helices`, `cartoon_transparency`, `cartoon_oval_length`, `cartoon_loop_radius`, `cartoon_side_chain_helper`

**Sticks:** `stick_radius` (0.25), `stick_transparency`

**Surface:** `transparency` (0-1), `surface_quality`, `surface_color`, `surface_cavity_mode`

**Labels:** `label_size`, `label_color`, `label_font_id` (5-16), `label_position`

**Rendering:** `antialias` (0-4), `ambient`, `specular`, `ray_shadows`, `ray_trace_mode` (0-3), `ray_opaque_background`, `ray_trace_fog`, `depth_cue`

**Misc:** `valence`, `dash_width`, `dash_gap`, `dash_color`, `line_width`

## Imaging
| Command | Description |
|---------|-------------|
| `ray width, height` | Ray trace |
| `draw width, height` | OpenGL render (faster) |
| `png FILE, w, h, dpi, ray` | Save PNG |
| `mpng PREFIX` | Save movie frames |

## Movies
| Command | Description |
|---------|-------------|
| `mset SPEC` | Define frames (`1 x360`) |
| `mdo N, commands` | Assign commands to frame |
| `mview store, frame` | Store keyframe |
| `mview interpolate` | Smooth interpolation |
| `mplay`/`mstop` | Play/stop |
| `scene name, store/recall` | Scene management |
| `util.mroll s, e, axis` | Rolling rotation |

## Maps & Surfaces
| Command | Description |
|---------|-------------|
| `isomesh name, map, level` | Mesh from map |
| `isosurface name, map, level` | Surface from map |
| `ramp_new name, map, range, colors` | Color ramp from map |

## Atom Properties (for iterate/alter)
**Read/Write:** `name`, `resn`, `resi`, `chain`, `segi`, `elem`, `alt`, `b`, `q`, `vdw`, `ss`, `color`, `partial_charge`, `formal_charge`

**Read-only:** `ID`, `index`, `rank`, `model`, `oneletter`

**Coordinates (iterate_state/alter_state only):** `x`, `y`, `z`

## Scripting
| Command | Description |
|---------|-------------|
| `run FILE` | Execute Python script |
| `@FILE` | Execute PML script |
| `python`/`python end` | Python block |
| `alias name, commands` | Create alias |
| `group name, members` | Group objects |
| `symexp prefix, obj, sele, cutoff` | Symmetry mates |
