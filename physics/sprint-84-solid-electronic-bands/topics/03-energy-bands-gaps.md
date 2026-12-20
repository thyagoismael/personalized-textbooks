# Topic 3 — How Bands and Gaps Form

The Bloch theorem guarantees bands but not their widths or gaps. Two approximations answer from opposite ends. The **nearly free electron** picture treats the periodic potential as a perturbation and explains gaps as Bragg diffraction. The **tight-binding** picture starts from atomic orbitals that overlap slightly and explains bands as broadened atomic levels. Broad s and p bands suit the first, narrow d and f bands the second.

## Nearly free electrons and the origin of the gap

Write the periodic potential as a Fourier series over reciprocal lattice vectors. In one dimension,

$$ U(x) = Σ_G U_G e^(iGx), \quad G = 2πm/a $$

The constant term U₀ just shifts all energies and can be set to zero. Each Fourier component U_G couples plane-wave states whose wavevectors differ by G. Away from special points this coupling is a small perturbation. But at the zone boundary k = π/a, the states with wavevectors k and k − G = π/a − 2π/a = −π/a have exactly the same free-electron energy. Degenerate perturbation theory then applies: even a weak U_G mixes them completely into two standing waves,

$$ ψ_+ ∝ cos(πx/a), \quad ψ_− ∝ sin(πx/a) $$

with energies split by twice the Fourier component:

$$ E_± = E_0 ± |U_G|, \quad E_gap = 2|U_G| $$

where E₀ = ħ²(π/a)²/2m is the free-electron energy at the boundary. A gap opens: no states exist with energies between E₋ and E₊ at that k. This is the fundamental mechanism of band gaps.

The physics is transparent in the charge densities. The cosine state piles electron charge onto the ion sites (taking ions at x = 0, ±a, …), where the potential energy is lowest, so its energy drops. The sine state piles charge between the ions, where potential energy is highest, so its energy rises. The gap measures how much the electron energy depends on whether charge sits on or between ions — a thoroughly electrostatic statement. The standing-wave character also explains the zero group velocity at the boundary found in Topic 2: equal parts right-moving and left-moving waves carry no net current. This is Bragg reflection: at k = π/a the electron wavelength λ = 2π/k = 2a satisfies the Bragg condition for reflection from lattice planes spaced a apart, so the wave reflects back on itself and a travelling wave cannot exist.

Away from the boundary the branches bend away from the free parabola and meet the gap edges with zero slope. In three dimensions gaps open at zone faces, but bands may still overlap in energy between different directions, so a filled band does not guarantee an insulator.

## The Kronig–Penney model

The Kronig–Penney model makes this exactly solvable in one dimension: a periodic array of rectangular potential wells or delta-function barriers. For delta barriers of strength parameter P, the allowed energies satisfy

$$ cos(ka) = cos(αa) + P sin(αa)/(αa), \quad α = √(2mE)/ħ $$

The left side lies between −1 and 1, so energies for which the right side exceeds 1 in magnitude are forbidden: gaps. As P → 0 the right side becomes cos(αa) and all energies are allowed — the free electron. As P grows, allowed bands narrow and gaps widen, approaching isolated-well levels. The model is rarely used for real materials, but it proves the essential theorem in a solvable setting: any periodic potential, however weak, opens gaps at zone boundaries, and the spectrum organises into bands. It also shows band widths growing with energy in this model, because higher-energy electrons surmount barriers more easily.

## Tight binding: bands from atomic orbitals

Now start from the other end. Imagine atoms so far apart that their orbitals do not overlap. Each atom has discrete levels, say an s level at energy E_s, and with N atoms the level is N-fold degenerate. Bring the atoms together to form a crystal. Neighbouring orbitals overlap, an electron can tunnel (hop) between sites, and the degeneracy lifts: the level broadens into a band of N states spread over a finite energy width. In the simplest one-dimensional model with hopping integral t between neighbours,

$$ E(k) = E_s − 2t cos(ka) $$

The band runs from E_s − 2t at k = 0 to E_s + 2t at k = π/a, a total **bandwidth** of 4t. The sign convention takes t positive for s orbitals, so the fully symmetric combination at k = 0, with no nodes between atoms, lies lowest — the bonding combination — while the alternating-sign state at the zone boundary is antibonding and highest. This is molecular orbital theory extended to N atoms: bonding at the bottom of the band, antibonding at the top, nonbonding in the middle.

The hopping t depends exponentially on orbital overlap, so bandwidths measure orbital extent: s and p bands are typically 5–15 eV wide, d bands 2–5 eV, and f bands often under 1 eV, sometimes so narrow that electrons are almost localised. In three dimensions a simple cubic lattice gives E(**k**) = E_s − 2t[cos(k_x a) + cos(k_y a) + cos(k_z a)], of width 12t: more neighbours, broader band.

Tight binding also predicts the shape near band edges. Expanding cos(ka) ≈ 1 − (ka)²/2 near k = 0 gives E ≈ (E_s − 2t) + t a²k², a parabola. Comparing with ħ²k²/2m* gives an effective mass m* = ħ²/(2ta²), the subject of Topic 7. Narrow bands (small t) mean heavy effective masses and sluggish carriers; wide bands mean light masses. For t = 0.50 eV and a = 0.30 nm, m* ≈ 0.85m; for t = 0.10 eV at the same spacing, m* ≈ 4.2m.

## Hybridisation and real band structures

Real crystals have several orbitals per atom, and bands of different character mix where they cross if symmetry allows. This **hybridisation** gives transition metals broad s–p bands overlapping narrow d bands at E_F. In covalent semiconductors, s and p orbitals form bonding valence and antibonding conduction bands with gaps of order 1 eV; in ionic crystals the valence band is mainly anion p and the conduction band cation s, with a large gap.

> **Misconception:** A band gap means electrons need that energy to move at all. Within a band electrons move freely; the gap forbids states at intermediate energies. An insulator's problem is a completely filled band, so no electron can change state under a field. Bands are also not orbits in real space: they are sets of delocalised states labelled by **k**.

## Worked examples

**Example 1 — Gap from a Fourier component.** A one-dimensional crystal with a = 0.40 nm has potential Fourier component |U_G| = 0.80 eV for G = 2π/a. The gap at the zone boundary is 2|U_G| = 1.60 eV. The free-electron energy at the boundary is E₀ = 3.81 × (π/4.0)² eV, using k = π/a = 0.785 Å⁻¹: E₀ ≈ 2.35 eV. The lower band top is near 2.35 − 0.80 = 1.55 eV and the upper band bottom near 3.15 eV at that k.

**Example 2 — Tight-binding bandwidth and velocity.** A band E(k) = E_s − 2t cos(ka) has t = 0.40 eV and a = 0.35 nm. The bandwidth is 4t = 1.60 eV. The group velocity v = (1/ħ)dE/dk = (2ta/ħ)sin(ka) is maximal at ka = π/2: v_max = 2 × 0.40 × 1.602 × 10⁻¹⁹ × 0.35 × 10⁻⁹ / 1.055 × 10⁻³⁴ ≈ 4.3 × 10⁵ m/s. At both band edges the velocity vanishes, as symmetry requires.

**Example 3 — Estimating t from a bandwidth.** A d band in a metal is measured to be 4.0 eV wide. Modelling it as a simple cubic tight-binding band of width 12t gives t ≈ 0.33 eV. The effective mass at the band bottom, m* = ħ²/(2ta²) with a = 0.30 nm, is then about 1.3m. The estimate is crude — real d bands involve several orbitals and direction-dependent hopping — but it correctly predicts carriers heavier than free electrons.

## Exercises

1. A crystal with a = 0.36 nm has |U_G| = 0.50 eV. Find the gap at the zone boundary and the energies of the two band edges there, relative to the free-electron energy.
2. In the Kronig–Penney model, explain qualitatively what happens to bands and gaps as the barrier strength P increases from 0 to very large values. What spectrum results in the limit?
3. A one-dimensional tight-binding band has E_s = −5.0 eV and t = 0.75 eV. Give the band edges, the energy at ka = π/2, and the effective mass at the bottom for a = 0.30 nm.
4. Two materials have the same lattice spacing but bandwidths 12 eV and 1.2 eV. Estimate the ratio of their effective masses at the band bottom and of their maximum group velocities, using a one-dimensional model.
5. An electron has wavelength λ = 0.72 nm in a crystal with plane spacing 0.36 nm. Show it satisfies the Bragg condition at normal incidence, and compute its free-electron energy.
6. Explain why gaps in three dimensions do not guarantee an insulator, even when the electron count exactly fills a whole number of bands. Give the condition in terms of band extrema at different k points.

### Solutions

1. Gap = 2 × 0.50 = 1.00 eV. The free-electron energy at k = π/a = 0.873 Å⁻¹ is 3.81 × 0.873² ≈ 2.90 eV, so the edges lie near 2.40 eV and 3.40 eV at the boundary.
2. At P = 0 all energies are allowed: the free-electron continuum. Small P opens narrow gaps at zone boundaries. As P grows, allowed bands shrink around the levels of an isolated well and gaps widen. In the limit of impenetrable barriers the spectrum is the discrete level spectrum of one well, each level N-fold degenerate: bands of zero width.
3. Edges: E_s − 2t = −6.5 eV and E_s + 2t = −3.5 eV. At ka = π/2, cos = 0, so E = −5.0 eV. Effective mass m* = ħ²/(2ta²): with t = 0.75 eV and a = 0.30 nm, m* ≈ 0.56m (scaling from t = 0.50 eV giving 0.85m, times 0.50/0.75).
4. In one dimension bandwidth = 4t, so t differs by a factor of 10. Effective mass m* = ħ²/(2ta²) is inversely proportional to t, so the narrow-band material has 10 times the effective mass. Maximum velocity v_max = 2ta/ħ is proportional to t, so the wide-band material's carriers move 10 times faster at mid-band.
5. Bragg reflection at normal incidence requires λ = 2d for first order: 2 × 0.36 = 0.72 nm, satisfied. The wavevector is k = 2π/λ ≈ 8.73 × 10⁹ m⁻¹, and E = ħ²k²/2m ≈ 2.90 eV. This is exactly the zone-boundary state: k = π/a with a = 0.36 nm.
6. A gap at each k does not imply a global gap in energy. If the maximum of the lower band, occurring at some k₁, lies above the minimum of the upper band at a different k₂, electrons spill into the upper band and both are partially filled: a metal. An insulator requires the global valence maximum to lie below the global conduction minimum, with a finite energy separation.

## Essay prompts

1. Compare the nearly free electron and tight-binding pictures: starting point, what each explains naturally, what each handles badly, and which real materials suit each. Why do both predict flat bands at zone boundaries?
2. "A band gap is Bragg diffraction of electron waves." Develop this statement quantitatively for a one-dimensional crystal, including the standing waves, their charge densities, and the gap size 2|U_G|. Where does the picture need modification in three dimensions?
