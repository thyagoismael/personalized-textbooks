# Topic 5 — The Reciprocal Lattice

Every periodic structure has a dual description in the space of wavevectors. For crystals this dual is the **reciprocal lattice**, and it is not a mathematical ornament: diffraction patterns are pictures of the reciprocal lattice, electronic band structure lives in its primitive cell (the Brillouin zone), and phonon spectra are plotted along paths through it. Whoever understands the reciprocal lattice understands where solid-state physics takes place. This topic defines it, computes it for the important cubic lattices, and states the two theorems that make it useful.

## Definition

Given primitive vectors **a**_{1}, **a**_{2}, **a**_{3} of the direct lattice, the reciprocal primitive vectors **b**_{1}, **b**_{2}, **b**_{3} are defined by

$$ b_{1} = 2π (a_{2} × a_{3}) / V_{p}, ; b_{2} = 2π (a_{3} × a_{1}) / V_{p}, ; b_{3} = 2π (a_{1} × a_{2}) / V_{p} $$

where V_{p} = **a**_{1} · (**a**_{2} × **a**_{3}) is the primitive cell volume. The defining property, immediate from the cross products, is

$$ a_{i} · b_{j} = 2π δ_{ij} $$

where δ_{ij} is 1 if i = j and 0 otherwise. The reciprocal lattice is the set of vectors **G** = h**b**_{1} + k**b**_{2} + l**b**_{3} for integers h, k, l. Its units are inverse length (with the 2π convention used by physicists; crystallographers often omit the 2π, so always check which convention a source uses — spacings differ by exactly 2π).

The fundamental characterisation: **G** is a reciprocal lattice vector if and only if e^{i G·R} = 1 for every direct lattice translation **R**. That is, plane waves with wavevector **G** have the full periodicity of the crystal. Any function with the crystal's periodicity — electron density, electrostatic potential — can therefore be expanded as a Fourier series over reciprocal lattice vectors alone:

$$ ρ(r) = Σ_{G} ρ_{G} e^{i G·r} $$

This single fact underlies band theory: a periodic potential couples electron states whose wavevectors differ by a **G**, opening gaps at Brillouin zone boundaries.

## Relation to lattice planes

Each reciprocal lattice vector **G**_{hkl} = h**b**_{1} + k**b**_{2} + l**b**_{3} is perpendicular to the family of direct-lattice planes (hkl), and its magnitude is

$$ |G_{hkl}| = 2π / d_{hkl} $$

This is why Miller indices are reciprocals of intercepts: the indices are literally the components of the plane normal in reciprocal space. Widely spaced planes give short **G**; fine plane families give long **G**. For a simple cubic lattice with a = 4.00 Å, the reciprocal lattice is simple cubic with b = 2π/a = 1.571 Å^{-1}; the (100) planes with d = 4.00 Å correspond to G = 1.571 Å^{-1}, the (110) planes with d = 2.828 Å to G = 2.221 Å^{-1} = √2 × 1.571, and so on.

## Reciprocals of fcc and bcc

Centred lattices swap type under reciprocation. The reciprocal of face-centred cubic is body-centred cubic, and vice versa. To see the scale: fcc with conventional parameter a has primitive vectors of length a/√2; its reciprocal is bcc with conventional parameter 4π/a. Bcc with parameter a has reciprocal fcc with conventional parameter 4π/a. The simple cubic lattice is its own reciprocal (with parameter 2π/a), and hexagonal maps to hexagonal, rotated 30° about the c-axis.

This swapping has a direct experimental meaning. Copper is fcc in real space, so its diffraction pattern — a map of reciprocal space — has bcc geometry. Iron is bcc, so its pattern has fcc geometry. The systematic absences of Topic 6 are exactly this statement in disguise: the allowed reflections of an fcc crystal are those **G** vectors of a bcc reciprocal lattice.

## Brillouin zones

The **first Brillouin zone** is the Wigner–Seitz cell of the reciprocal lattice: the set of wavevectors **k** closer to the origin than to any other reciprocal lattice point. Its volume is (2π)^{3}/V_{p}, and it contains exactly one allowed **k**-state per primitive cell (per spin) in a finite crystal with periodic boundary conditions — the counting that fills electron bands. For simple cubic with a = 4.00 Å, the zone is a cube of side 2π/a = 1.571 Å^{-1}, with faces at k_{x} = ±π/a = ±0.785 Å^{-1}. For fcc, the zone is a truncated octahedron (the Wigner–Seitz cell of bcc); for bcc, a rhombic dodecahedron. High-symmetry points in the zone carry standard labels: Γ is the centre, X the face centre of the cubic zone, L the corner along ⟨111⟩ in fcc, and band structures are plotted along paths such as Γ–X–W–L–Γ.

Zone boundaries are where Bragg reflection of electron waves occurs: at a boundary, **k** and **k** − **G** have equal energy, the periodic potential mixes them, and a gap opens. The size of the zone therefore sets the energy scale of bands. A useful estimate: a free electron at the zone boundary of a simple cubic lattice with a = 4.00 Å has k = π/a = 0.785 Å^{-1} and energy ħ^{2}k^{2}/(2m) = 3.81 eV·Å^{2} × (0.785)^{2} = 2.35 eV. Band gaps and bandwidths of a few electronvolts — the scale of visible light and of chemistry — come directly from atomic-scale periodicity.

Disorder also speaks in reciprocal space. Perfect periodicity concentrates scattering into sharp Bragg spots at reciprocal lattice points; thermal vibration, defects, and short-range order spread intensity between the spots as diffuse scattering. Its distribution maps the correlations that the average lattice hides — which atoms prefer which neighbours in an alloy, how a ferroelectric's local displacements align. The reciprocal lattice is thus both the address system for sharp order and the canvas on which departures from order are drawn.

> **Misconception:** The reciprocal lattice is a physical lattice of something in the crystal, or its points are atoms seen in a diffraction pattern. Neither: it is the set of wavevectors compatible with the crystal's periodicity. A diffraction spot at position **G** records that the crystal's electron density has a Fourier component ρ_{G} at that wavevector; the spot's intensity measures |ρ_{G}|^{2}, not the presence of an object at **G**. Confusing the two spaces also produces the classic error of expecting an fcc crystal to give an fcc diffraction pattern — it gives bcc geometry.

## Worked examples

**Example 1 — Reciprocal of a rectangular lattice.** In two dimensions, take **a**_{1} = (3, 0) Å and **a**_{2} = (0, 5) Å. The reciprocal vectors satisfying **a**_{i} · **b**_{j} = 2πδ_{ij} are **b**_{1} = (2π/3, 0) = (2.094, 0) Å^{-1} and **b**_{2} = (0, 2π/5) = (0, 1.257) Å^{-1}. The Brillouin zone is a rectangle of width 2.094 Å^{-1} and height 1.257 Å^{-1}, area (2π)^{2}/(3 × 5) = 2.632 Å^{-2}, checking against (2π)^{2}/A_{p}. The longer real-space period gives the narrower zone: real and reciprocal scales invert.

**Example 2 — G vectors for copper.** Copper fcc, a = 3.615 Å. The shortest reciprocal vectors correspond to {111} planes: d_{111} = 3.615/√3 = 2.087 Å, so |G_{111}| = 2π/2.087 = 3.010 Å^{-1}. Next, {200}: d = 1.808 Å, |G| = 3.476 Å^{-1}. The ratio |G_{200}|/|G_{111}| = 2/√3 = 1.155. In a powder pattern these give the first two rings, at 2θ = 43.3° and 50.4° for copper Kα radiation (λ = 1.5406 Å) — standard fingerprint values for copper metal.

**Example 3 — Counting states in the zone.** A crystal has N primitive cells. With periodic boundary conditions over a large volume, allowed **k** values form a grid of density V/(2π)^{3} per unit reciprocal volume, where V is the crystal volume. The first Brillouin zone has volume (2π)^{3}/V_{p}, so it contains (2π)^{3}/V_{p} × V/(2π)^{3} = V/V_{p} = N allowed **k** points, one per primitive cell. With two spin states each, one band holds 2N electrons — exactly 2 electrons per primitive cell. Silicon's primitive cell has 2 atoms contributing 8 valence electrons, filling 4 bands completely: the valence bands are full, the conduction bands empty, and silicon is a semiconductor rather than a metal. Band filling is zone counting.

## Exercises

1. A simple cubic lattice has a = 5.00 Å. Give the reciprocal lattice type and parameter, the Brillouin zone shape and dimensions, and |G_{210}|.
2. Verify **a**_{i} · **b**_{j} = 2πδ_{ij} for the two-dimensional oblique lattice **a**_{1} = (4, 0) Å, **a**_{2} = (1, 3) Å by computing **b**_{1} and **b**_{2}. (In 2D, **b**_{1} is perpendicular to **a**_{2}, and conversely.)
3. Iron is bcc with a = 2.866 Å. What is its reciprocal lattice type and conventional parameter? Compute |G_{110}|, the shortest reciprocal vector, and d_{110}.
4. A free electron reaches the Brillouin zone boundary along [100] in a simple cubic crystal with a = 3.00 Å. Compute k at the boundary and the electron energy in eV.
5. Aluminium fcc, a = 4.050 Å. Compute d_{111}, |G_{111}|, and the ratio of |G_{220}| to |G_{111}|.
6. Explain, using e^{i G·R} = 1, why a periodic potential can scatter an electron from **k** to **k** + **G** but not to an arbitrary **k**′.

### Solutions

1. Reciprocal: simple cubic, b = 2π/5.00 = 1.257 Å^{-1}. Zone: cube of side 1.257 Å^{-1}, faces at ±0.628 Å^{-1}. |G_{210}| = (2π/a)√(4 + 1 + 0) = 1.257 × √5 = 2.810 Å^{-1}.
2. Cell area A = 4 × 3 − 0 × 1 = 12 Å^{2}. **b**_{1} must be perpendicular to **a**_{2} = (1, 3) and satisfy **a**_{1} · **b**_{1} = 2π: try **b**_{1} = (2π/12)(3, −1) = (1.571, −0.524) Å^{-1}; check **a**_{1} · **b**_{1} = 6.283 = 2π and **a**_{2} · **b**_{1} = 1.571 − 1.571 = 0. **b**_{2} perpendicular to **a**_{1}: **b**_{2} = (0, 2π/3) = (0, 2.094) Å^{-1}; **a**_{2} · **b**_{2} = 6.283 = 2π, **a**_{1} · **b**_{2} = 0. Note **b**_{1} is not parallel to **a**_{1} for an oblique lattice.
3. Reciprocal of bcc is fcc with conventional parameter 4π/a = 12.566/2.866 = 4.385 Å^{-1}. d_{110} = a/√2 = 2.027 Å; |G_{110}| = 2π/2.027 = 3.100 Å^{-1}. (Check via fcc reciprocal: shortest vectors are {111} type of the 4.385 Å^{-1} cube: (√3/4.385) × 2π/... in components (2π/a)(1,1,0) has magnitude (2π/2.866)√2 = 3.100 Å^{-1}. Consistent.)
4. k = π/a = 1.047 Å^{-1}. E = 3.81 × (1.047)^{2} = 4.18 eV.
5. d_{111} = 4.050/√3 = 2.338 Å; |G_{111}| = 2π/2.338 = 2.687 Å^{-1}. |G_{220}|/|G_{111}| = √8/√3 = 1.633.
6. The potential has the lattice periodicity, so its Fourier expansion contains only wavevectors **G** of the reciprocal lattice. Scattering by the potential transfers a Fourier component's wavevector to the electron: **k**′ = **k** + **G**. Any other transfer would require a Fourier component the periodic potential does not possess. This is momentum conservation modulo **G** — crystal momentum conservation.

## Essay prompts

1. "The reciprocal lattice is where solid-state physics happens." Justify this claim with reference to diffraction, band structure, and the counting of electron states.
2. Explain why the reciprocal of fcc is bcc, and how this fact appears experimentally as systematic absences in diffraction patterns.
