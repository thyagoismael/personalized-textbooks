# Topic 3 — Bravais Lattices and Crystal Symmetry

How many genuinely different lattices exist? Not infinitely many. Once you demand that a lattice be a periodic array of equivalent points in three dimensions, and you classify lattices by their symmetry, exactly **fourteen** distinct types remain: the fourteen Bravais lattices, named after Auguste Bravais, who enumerated them in 1848. Every crystal ever grown — every metal, ceramic, semiconductor, and protein crystal — has one of these fourteen lattices underneath its basis. This topic explains where the fourteen come from, how symmetry restricts them, and why fivefold symmetry is forbidden in a periodic crystal.

## Symmetry operations and crystal systems

A symmetry operation maps a crystal onto itself. The basic kinds are translation (the lattice itself), rotation about an axis, reflection in a mirror plane, inversion through a point, and combinations such as screw axes and glide planes (rotation or reflection plus a fractional translation). For a periodic lattice, rotation angles are severely restricted. If a lattice is invariant under rotation by angle θ, the rotation must map lattice vectors to lattice vectors; taking a shortest lattice vector and its rotations, one shows that 2 cos θ must be an integer:

$$ 2 cos θ ∈ {−2, −1, 0, 1, 2} $$

Hence cos θ ∈ {−1, −1/2, 0, 1/2, 1}, giving rotation orders 1, 2, 3, 4, 6 — rotations by 360°, 180°, 120°, 90°, 60°. Fivefold rotation (72°) is impossible: cos 72° ≈ 0.309, and 2 cos 72° ≈ 0.618 is not an integer. Pentagons cannot tile a floor, and icosahedral symmetry cannot coexist with translational periodicity. Quasicrystals evade the ban by abandoning periodicity while keeping long-range orientational order — which is why their discovery in 1982, showing sharp diffraction with fivefold symmetry, was so startling.

Grouping lattices by their rotational symmetry gives seven **crystal systems**, each with characteristic constraints on the lattice parameters a, b, c, α, β, γ:

- **Triclinic**: no constraints; only inversion symmetry at most. a ≠ b ≠ c, all angles arbitrary.
- **Monoclinic**: one twofold axis; α = γ = 90°, β ≠ 90°.
- **Orthorhombic**: three perpendicular twofold axes; all angles 90°, a ≠ b ≠ c.
- **Tetragonal**: one fourfold axis; a = b ≠ c, all angles 90°.
- **Trigonal** (rhombohedral): one threefold axis; a = b = c, α = β = γ ≠ 90° in the rhombohedral setting.
- **Hexagonal**: one sixfold axis; a = b ≠ c, α = β = 90°, γ = 120°.
- **Cubic**: four threefold axes along body diagonals; a = b = c, all angles 90°.

## Centring: from seven systems to fourteen lattices

Within each system, the conventional cell may contain extra lattice points beyond the corners — **centring** — provided the centring is compatible with the system's symmetry and does not secretly reduce to a smaller cell of the same or higher symmetry. The standard centrings are: primitive (P, corners only), body-centred (I, extra point at (1/2, 1/2, 1/2)), face-centred (F, extra points at all face centres), and base-centred (C, extra points on one pair of faces, e.g. (1/2, 1/2, 0)). Counting the distinct, non-redundant combinations: triclinic P (1); monoclinic P, C (2); orthorhombic P, C, I, F (4); tetragonal P, I (2); trigonal P (1, the rhombohedral lattice); hexagonal P (1); cubic P, I, F (3). Total: 1 + 2 + 4 + 2 + 1 + 1 + 3 = 14.

Why not more? Because most apparent extra centrings are redundant. A "face-centred tetragonal" cell, for instance, can be redrawn as a smaller body-centred tetragonal cell, so it is not a new lattice. A "base-centred cubic" cell would break cubic symmetry — centring one pair of faces singles out an axis — so it is really tetragonal. The fourteen are what survives after removing duplicates and symmetry violations. Note also that centring is a property of the chosen conventional cell, not of the lattice itself: every Bravais lattice has primitive cells; the centred conventional cell is chosen to display symmetry.

## Point groups and space groups

The lattice describes translations. The full symmetry of a crystal also includes the point operations (rotations, reflections, inversion) that leave at least one point fixed. Combining the allowed rotations with mirrors and inversion gives 32 **crystal point groups**. Combining point operations with the fourteen lattices, including screw axes and glide planes, gives 230 **space groups** — the complete catalogue of possible crystal symmetries, enumerated independently by several mathematicians in the 1890s. Every crystal structure determination ends with an assignment to one of these 230 groups, denoted by Hermann–Mauguin symbols such as Fm-3m (face-centred cubic, full octahedral symmetry: copper, aluminium, NaCl), Im-3m (bcc metals), Fd-3m (diamond, silicon), and P6_{3}/mmc (hcp metals). The symbol encodes the lattice centring and the key symmetry elements along the principal directions.

Symmetry is not taxonomy for its own sake; it constrains physics. A cubic crystal must have isotropic electrical conductivity and thermal expansion (a second-rank tensor in a cubic environment has only one independent component), though its elastic response can still be anisotropic, because elasticity is a fourth-rank tensor. A crystal lacking a centre of inversion can be piezoelectric — squeeze quartz and charge appears — while centrosymmetric crystals cannot. Properties are symmetry statements before they are material statements.

## Identifying a lattice from data

In practice the Bravais lattice is read off a diffraction pattern: the positions of spots give the reciprocal lattice (Topic 5), and systematic absences (Topic 6) reveal centring. A cubic pattern with reflections only where h, k, l are all even or all odd is F-centred; only where h + k + l is even, I-centred; all reflections present, P. The fourteen-lattice catalogue is thus an experimental tool: it tells you which spot patterns are possible and what each implies.

> **Misconception:** There are fourteen crystal structures. There are fourteen Bravais lattices, but infinitely many crystal structures, because the basis can be anything. Diamond, zinc blende, NaCl, and copper all share the fcc Bravais lattice with different bases. Conversely, the same chemistry can adopt different lattices: iron is bcc at room temperature and fcc at high temperature; carbon is diamond (fcc lattice), graphite (hexagonal), and more. Lattice classifies the repetition, not the material.

## Worked examples

**Example 1 — Why no fivefold axis?** Suppose a lattice had a fivefold rotation axis, θ = 72°. The crystallographic restriction requires 2 cos θ to be an integer. cos 72° = 0.3090, so 2 cos θ = 0.618, not an integer. Contradiction: no periodic lattice has fivefold symmetry. The same test excludes sevenfold (2 cos 51.4° = 1.247) and every order above 6, since for n ≥ 7 the angle is under 60° and 2 cos θ lies strictly between 1 and 2. Only n = 1, 2, 3, 4, 6 survive.

**Example 2 — Counting lattice points in centred cells.** The F-centred conventional cell contains 8 × (1/8) + 6 × (1/2) = 4 lattice points, so its volume is four times the primitive volume. The I-centred cell contains 8 × (1/8) + 1 = 2. The C-centred cell contains 8 × (1/8) + 2 × (1/2) = 2. A triclinic P cell contains exactly 1. These factors convert between conventional-cell contents (what tables quote) and primitive-cell contents (what band theory uses): silicon's conventional cell has 8 atoms, its primitive cell has 2 — one basis pair per lattice point, 4 lattice points per conventional cell.

**Example 3 — Tetragonal distortion.** A cubic crystal with a = 4.00 Å is compressed along z to c = 3.80 Å, keeping a = b = 4.00 Å and all angles 90°. The symmetry drops from cubic to tetragonal: the fourfold axis along z survives, but the threefold body-diagonal axes are destroyed, since the body diagonals are no longer equivalent to one another under the new metric. The volume changes from 64.0 Å^{3} to 4.00 × 4.00 × 3.80 = 60.8 Å^{3}, a 5.0 percent reduction. Such distortions, driven by electronic or magnetic ordering, are common: the cubic-to-tetragonal transition in some ferroelectrics is exactly this, with c/a deviating from 1 by about 1 percent and producing the spontaneous polarisation that makes the material useful.

## Exercises

1. List the seven crystal systems with their lattice-parameter constraints, and state how many Bravais lattices each contains. Verify the total is 14.
2. Apply the 2 cos θ test to rotation orders n = 3, 4, 6, 8, 12 and state which are allowed in a periodic lattice.
3. A crystal has a = b = 5.0 Å, c = 7.0 Å, α = β = 90°, γ = 120°. Which crystal system is it, and what is its cell volume?
4. An orthorhombic crystal has a = 4 Å, b = 5 Å, c = 6 Å. Compute the volumes of its P, C, I, and F conventional cells (same edge lengths) and the primitive volume in each case.
5. Explain why "face-centred tetragonal" is not a fifteenth Bravais lattice. (Hint: find a smaller cell.)
6. Quartz is piezoelectric; sodium chloride is not. Using inversion symmetry, explain the difference, and name the space-group feature responsible in each case.

### Solutions

1. Triclinic (no constraints) 1; monoclinic (α = γ = 90°) 2; orthorhombic (all angles 90°) 4; tetragonal (a = b, angles 90°) 2; trigonal (a = b = c, α = β = γ) 1; hexagonal (a = b, γ = 120°) 1; cubic (a = b = c, angles 90°) 3. Sum: 14.
2. θ = 120°: 2 cos θ = −1, allowed. θ = 90°: 0, allowed. θ = 60°: 1, allowed. θ = 45°: 2 × 0.707 = 1.414, forbidden. θ = 30°: 2 × 0.866 = 1.732, forbidden.
3. Hexagonal. The base is a rhombus of area a^{2} sin 120° = 25 × 0.866 = 21.65 Å^{2}; volume = 21.65 × 7.0 = 151.6 Å^{3}. Equivalently V = (√3/2)a^{2}c.
4. All four conventional cells have volume 4 × 5 × 6 = 120 Å^{3}. Primitive volumes: P contains 1 lattice point, V_{p} = 120 Å^{3}; C and I contain 2, V_{p} = 60 Å^{3}; F contains 4, V_{p} = 30 Å^{3}. Same box, different lattice content.
5. In a face-centred tetragonal cell, choose new axes along the face diagonals of the basal plane, rotated 45°, with length a/√2. The face-centre points become corners and body centre of a smaller tetragonal cell of half the volume — body-centred tetragonal, already counted. The F cell was a redundant description, not a new lattice.
6. Piezoelectricity couples a polar vector (polarisation) to stress; under inversion, polarisation reverses sign while stress does not, so the coupling must vanish in any centrosymmetric crystal. NaCl (Fm-3m) has inversion centres; quartz (P3_{1}21 or P3_{2}21) lacks inversion symmetry, so a piezoelectric response is allowed — and observed, which is why quartz clocks work.

## Essay prompts

1. Derive or explain the crystallographic restriction on rotation orders, and discuss how quasicrystals relate to it: what exactly did their discovery overturn, and what remained intact?
2. "Symmetry constrains properties before chemistry does." Discuss with reference to conductivity in cubic crystals and piezoelectricity in centrosymmetric versus non-centrosymmetric crystals.
