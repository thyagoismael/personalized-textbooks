# Topic 2 — Periodic Potentials and the Bloch Theorem

Restore the ion cores. In a crystal an electron feels a potential U(**r**) repeating with the lattice, U(**r** + **R**) = U(**r**) for every lattice vector **R**. This discrete translation symmetry determines every electronic wavefunction in a perfect crystal: the **Bloch theorem**, foundation of band theory. States remain wave-like and labelled by a wavevector **k**, with amplitude modulated in step with the lattice.

## The Bloch theorem

Consider one electron moving in the periodic potential, described by the Schrödinger equation

$$ [−ħ²∇²/2m + U(r)] ψ(r) = E ψ(r), \quad U(r + R) = U(r) $$

Bloch's theorem states that the solutions can be chosen in the form

$$ ψ_k(r) = e^(ik·r) u_k(r), \quad u_k(r + R) = u_k(r) $$

That is, a plane wave e^(i**k**·**r**) multiplied by a function u_**k**(**r**) with the periodicity of the lattice. Equivalently, shifting the wavefunction by a lattice vector multiplies it by a pure phase: ψ_**k**(**r** + **R**) = e^(i**k**·**R**)ψ_**k**(**r**). The probability density |ψ|² is therefore perfectly periodic, as it must be in a crystal where every unit cell is equivalent, while the phase advances from cell to cell like a travelling wave.

The proof idea is short: lattice translations commute with the Hamiltonian, so eigenstates can be chosen as translation eigenstates, and the eigenvalue must be a phase e^(i**k**·**R**) for some real **k**. Ordinary momentum is not conserved, but **k** is a good quantum number.

ħ**k** is the **crystal momentum**, not the true momentum expectation (the periodic part u_**k** also contributes), but it obeys conservation laws up to additions of ħ**G**, a reciprocal lattice vector: the lattice can absorb momentum in discrete units.

## The Brillouin zone: k is only defined modulo G

A reciprocal lattice vector **G** satisfies e^(i**G**·**R**) = 1 for every lattice vector **R**. In one dimension with lattice spacing a, G = 2πm/a for integer m. Now compare Bloch states with wavevectors **k** and **k** + **G**: the phase factor per lattice step is identical, since e^(i(**k**+**G**)·**R**) = e^(i**k**·**R**). The two labels describe the same physical state, with the difference absorbed into a redefinition of u. Wavevectors differing by a reciprocal lattice vector are equivalent.

It is therefore enough to consider **k** in one primitive cell of reciprocal space, conventionally the **first Brillouin zone**: the set of points closer to the origin than to any other reciprocal lattice point. In one dimension the zone is the interval −π/a ≤ k ≤ π/a. In three dimensions it is a polyhedron whose shape depends on the lattice: a truncated octahedron for the face-centred cubic lattice, a rhombic dodecahedron for body-centred cubic. Every Bloch state has a representative **k** in the first zone. This folding of k-space into a finite zone is what turns one free-electron parabola into many bands.

For a crystal of N unit cells, there are N distinct allowed **k** values in the zone. Each band therefore holds exactly N orbital states, 2N including spin, independent of potential strength. Two valence electrons per cell exactly fill one band; whether the solid conducts then depends on band overlap (Topic 6).

## Bands: E as a function of k

For each **k** in the zone, the Schrödinger equation with Bloch boundary conditions has a discrete set of solutions with energies E₁(**k**) ≤ E₂(**k**) ≤ E₃(**k**) ≤ …, labelled by a **band index** n. As **k** varies continuously across the zone, each E_n(**k**) traces a continuous surface: an **energy band**. Bands are separated, at a given **k**, by gaps where no states exist. Plotting E_n(**k**) along paths through the zone gives the familiar band diagram, the single most informative picture in solid-state physics.

Two properties follow from symmetry: E_n(**k** + **G**) = E_n(**k**), since **k** + **G** labels the same state, and E_n(−**k**) = E_n(**k**) without magnetic field or order. In one dimension these force dE/dk = 0 at k = 0 and k = π/a, with consequences for density of states and effective mass.

The **group velocity** of a Bloch electron — the velocity of a wavepacket built from states near **k**, and the velocity that enters current calculations — is

$$ v = (1/ħ) ∇_k E_n(k) $$

This generalises v = ħk/m for free electrons, since there ∇_k E = ħ²**k**/m. Note that at a band maximum or minimum the group velocity vanishes even though k may be large. An electron at the top of a band, with crystal momentum ħπ/a, carries no current on average: the wave is a standing wave, Bragg-reflected back and forth by the lattice. Topic 7 develops the dynamics fully.

## Reduced, extended, and repeated zone schemes

Three drawing conventions are common. In the **extended zone scheme** k runs over all values and bands join into one distorted parabola with gaps at k = ±π/a, ±2π/a, …. In the **reduced zone scheme** every state is folded into −π/a ≤ k ≤ π/a, giving a stack of bands over the whole zone; this is standard for real materials. The **repeated zone scheme** tiles the reduced picture periodically. They describe identical physics, so always ask which scheme a diagram uses.

A numerical anchor: for a = 0.36 nm the zone boundary is k = π/a ≈ 8.73 × 10⁹ m⁻¹, where the free-electron energy is about 2.90 eV. Fermi energies of several eV therefore mean band effects shape the Fermi surface; they are not small corrections.

## Why a perfect crystal does not scatter

Bloch states are exact stationary states of the perfect crystal: no decay, no resistance, no scattering from ions, however strong the potential. Resistance comes only from departures from periodicity — phonons, impurities, defects, surfaces, and interactions beyond mean field. Hence the long mean free paths of Topic 1, and why cooling a pure metal leaves only a small impurity-limited residual resistivity.

Real electrons interact strongly with each other. Band theory replaces that interaction by an effective periodic potential determined self-consistently from the average charge distribution, as in Hartree–Fock and density functional theory. Where that mean-field picture fails, as in some transition-metal oxides, the failure points to strong-correlation physics beyond bands.

> **Misconception:** Crystal momentum ħ**k** is the electron's momentum, so a zone-boundary electron moves fast. It does not: group velocity vanishes there in one dimension and the state is a standing wave. Crystal momentum is a symmetry label, conserved only modulo ħ**G**. Nor is the Brillouin zone a region of the real crystal; it lives in reciprocal space, its size fixed by the lattice spacing alone.

## Worked examples

**Example 1 — Zone boundary energy.** A one-dimensional lattice has a = 0.30 nm. The zone boundary is k = π/a ≈ 1.05 × 10¹⁰ m⁻¹ = 1.05 Å⁻¹. The free-electron energy there is E = 3.81 × 1.05² ≈ 4.18 eV. If the periodic potential opens a gap of 0.60 eV at the boundary, the lower band ends near 3.88 eV and the upper band begins near 4.48 eV at that k, assuming the gap is centred on the free-electron value.

**Example 2 — Folding a wavevector.** With a = 0.40 nm, G = 2π/a ≈ 1.57 × 10¹⁰ m⁻¹ and the zone is |k| ≤ 7.85 × 10⁹ m⁻¹. A free-electron-like state with k = 1.20 × 10¹⁰ m⁻¹ folds back by subtracting G: k − G ≈ −3.7 × 10⁹ m⁻¹, inside the zone, and belongs to the second band in the reduced scheme. Its energy, before gap corrections, is 3.81 × 1.20² ≈ 5.49 eV with k in Å⁻¹.

**Example 3 — Counting states in a band.** A crystal contains N = 10²³ unit cells. Each band holds 2N = 2 × 10²³ electrons including spin. If each cell contributes 2 valence electrons, they exactly fill the lowest band. If each contributes 1, the lowest band is half full. If each contributes 3, the lowest band is full and the second is half full. The filling fractions, not the total electron count, decide metallic behaviour when bands do not overlap.

## Exercises

1. For a = 0.25 nm, compute the zone boundary wavevector and the free-electron energy there. Repeat for a = 0.50 nm and state the scaling.
2. A state has k = 2.6π/a in one dimension. Fold it into the first Brillouin zone, state which band it belongs to in the reduced scheme (counting from the lowest), and give the equivalent k in the extended scheme.
3. Show from E(−k) = E(k) and E(k + 2π/a) = E(k) that dE/dk = 0 at k = π/a in one dimension, assuming E(k) is smooth there.
4. A crystal has 5 × 10²² unit cells, each contributing 4 valence electrons. How many bands are exactly filled if bands do not overlap? What changes if the second and third bands overlap in energy?
5. Estimate the number of allowed k points along one edge of the Brillouin zone for a crystal 1.0 mm across with a = 0.36 nm. Why is it safe to treat k as continuous?
6. An electron wavepacket is centred at k where dE/dk = 4.0 eV·Å (that is, 4.0 eV per inverse ångström). Compute its group velocity. Compare with a free electron at k = 1.0 Å⁻¹.

### Solutions

1. k = π/a: for a = 0.25 nm, k ≈ 1.26 × 10¹⁰ m⁻¹ = 1.26 Å⁻¹, E = 3.81 × 1.26² ≈ 6.03 eV. For a = 0.50 nm, k ≈ 6.28 × 10⁹ m⁻¹, E ≈ 1.51 eV. Doubling a halves the boundary k and quarters the energy: E scales as 1/a².
2. Subtract G = 2π/a once: 2.6π/a − 2π/a = 0.6π/a, inside the zone. In the extended scheme it lies in the second zone segment, so in the reduced scheme it is a second-band state at k = 0.6π/a. The extended-scheme label remains 2.6π/a.
3. Periodicity gives E(π/a + δ) = E(π/a + δ − 2π/a) = E(−π/a + δ). Time reversal gives E(−π/a + δ) = E(π/a − δ). Hence E(π/a + δ) = E(π/a − δ): the function is symmetric about π/a, so its derivative there is zero.
4. Total valence electrons: 4 × 5 × 10²² = 2 × 10²³. Each band holds 2 × 5 × 10²² = 10²³ electrons, so exactly two bands are filled. With no overlap the solid would be an insulator or semiconductor. If bands two and three overlap, electrons spill from the top of band two into the bottom of band three, leaving both partially filled: a metal, despite the even electron count per cell.
5. The number of cells along the edge is 10⁻³ m / 0.36 × 10⁻⁹ m ≈ 2.8 × 10⁶, so there are about 2.8 × 10⁶ allowed k values across the zone in that direction. The spacing in k is about a millionth of the zone width, so sums over k are integrals for any practical purpose.
6. v = (1/ħ)dE/dk. Convert: dE/dk = 4.0 eV·Å = 4.0 × 1.602 × 10⁻¹⁹ J × 10⁻¹⁰ m = 6.41 × 10⁻²⁹ J·m. Dividing by ħ = 1.055 × 10⁻³⁴ J·s gives v ≈ 6.1 × 10⁵ m/s. A free electron at k = 1.0 Å⁻¹ has v = ħk/m ≈ 1.16 × 10⁶ m/s, roughly twice as fast, because the band in question is flatter than the free parabola there.

## Essay prompts

1. The Bloch theorem says electrons in a perfect crystal never scatter, yet real metals have resistance. Resolve the apparent contradiction, listing the physical ingredients that produce resistivity and explaining why each is absent from the perfect-crystal Hamiltonian.
2. Crystal momentum is conserved only modulo ħ**G**. Explain, with the example of Bragg reflection at a zone boundary, how the lattice can absorb momentum, and why this does not violate overall momentum conservation.
