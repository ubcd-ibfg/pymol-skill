# PyMOL Selection Algebra — Quick Reference

## Table of Contents
1. [Logical Operators](#logical-operators)
2. [Identifier Selectors](#identifier-selectors)
3. [Chemical Classes](#chemical-classes)
4. [Property Selectors](#property-selectors)
5. [Proximity Operators](#proximity-operators)
6. [Entity Expansion](#entity-expansion)
7. [Bond Expansion](#bond-expansion)
8. [Common Patterns](#common-patterns)

---

## Logical Operators

| Operator | Alias | Description |
|----------|-------|-------------|
| `not S1` | `!` | Inverts selection |
| `S1 and S2` | `&` | Intersection |
| `S1 or S2` | `|` | Union |
| `(S1 or S2)` | | Parentheses control evaluation order |
| `first S1` | | First atom in S1 |
| `last S1` | | Last atom in S1 |
| `all` | `*` | All loaded atoms |
| `none` | | Empty selection |

## Identifier Selectors

| Selector | Alias | Example | Description |
|----------|-------|---------|-------------|
| `model` | `m.` | `model 1ubq` | Object name |
| `chain` | `c.` | `chain A` | Chain ID |
| `segi` | `s.` | `segi S` | Segment ID |
| `resn` | `r.` | `resn ALA+GLY` | Residue name (3-letter) |
| `resi` | `i.` | `resi 100-200` | Residue number (ranges ok) |
| `name` | `n.` | `name CA+CB` | Atom name |
| `alt` | | `alt A` | Alternate conformation |
| `index` | `idx.` | `index 123` | Internal atom index |
| `id` | | `id 123` | PDB atom ID |
| `pepseq` | `ps.` | `pepseq ACDEF` | 1-letter protein sequence |

**Named selections:** `%sele` (safe), `?sele` (safe, empty if missing)

**Macro syntax:** `object/segi/chain/resi/name` → `1ubq//A/100-120/CA`

**Multi-value:** `resn ALA+GLY+VAL`, `name CA+CB+CG`, `chain A+B`

## Chemical Classes

| Keyword | Alias | Description |
|---------|-------|-------------|
| `organic` | `org.` | Ligands, buffers (non-polymer organic) |
| `inorganic` | `ino.` | Ions, metals (non-polymer inorganic) |
| `solvent` | `sol.` | Water molecules |
| `polymer` | `pol.` | Protein or nucleic acid |
| `polymer.protein` | | Protein only (PyMOL 2.1+) |
| `polymer.nucleic` | | Nucleic acid only (PyMOL 2.1+) |
| `guide` | | Protein CA + nucleic C4' |
| `hetatm` | | PDB HETATM records |
| `hydrogens` | `h.` | Hydrogen atoms |
| `backbone` | `bb.` | Polymer backbone (1.6.1+) |
| `sidechain` | `sc.` | Polymer sidechains (1.6.1+) |
| `metals` | | Metal atoms (1.6.1+) |
| `donors` | `don.` | H-bond donors |
| `acceptors` | `acc.` | H-bond acceptors |

## Property Selectors

| Selector | Description |
|----------|-------------|
| `b < 100.0` | B-factor comparison |
| `q < 1.0` | Occupancy comparison |
| `ss H+S` | Secondary structure (H=helix, S=sheet) |
| `elem C` (`e.`) | Element symbol |
| `bonded` | Atoms with at least one bond |

## Proximity Operators

| Operator | Syntax | Includes S2? | Description |
|----------|--------|--------------|-------------|
| `within X of` | `S1 within X of S2` | If matches S1 | Atoms ≤ X Å from S2 |
| `near_to X of` | `S1 near_to X of S2` | Never | Same but excludes S2 |
| `around X` | `S1 around X` | Never | Atoms within X Å of S1 |
| `expand X` | `S1 expand X` | Always | Expands S1 by X Å |
| `gap X` | `S1 gap X` | Never | VDW-separated ≥ X Å |
| `beyond X of` | `S1 beyond X of S2` | Never | Atoms > X Å from S2 |

## Entity Expansion

**Important:** `by*` operators have **weak priority** — `byres S1 or S2` = `byres (S1 or S2)`. Use parentheses!

| Operator | Alias | Description |
|----------|-------|-------------|
| `byres S1` | `br.` | Complete residues |
| `bychain S1` | `bc.` | Complete chains |
| `byobject S1` | | Complete objects |
| `bymolecule S1` | `bm.` | Complete molecules (bonded) |
| `bycalpha S1` | `bca.` | CA atoms of matched residues |
| `byring S1` | | Rings of size ≤ 7 (1.8.2+) |

## Bond Expansion

| Operator | Alias | Description |
|----------|-------|-------------|
| `bound_to S1` | `bto.` | Atoms bonded to S1 (may include S1) |
| `neighbor S1` | `nbr.` | Atoms bonded to S1 (excludes S1) |
| `S1 extend N` | `xt.` | Expand S1 by N bonds |

## Common Patterns

```pml
# Interface residues
select interface_A, byres chain A within 4 of chain B

# Binding site around ligand
select binding_site, byres polymer.protein within 5 of organic

# Specific residues
select cat_triad, (resi 57 and resn HIS) or (resi 102 and resn ASP) or (resi 195 and resn SER)

# Non-protein, non-water
select cofactors, not (polymer or solvent)

# Aromatic residues
select aromatics, resn PHE+TYR+TRP+HIS and chain A

# Disulfide cysteines
select ss_cys, (resn CYS and name SG) and bound_to (resn CYS and name SG)
```
