# Topic 8 — Band Structure in Real Materials

This topic assembles the machinery — free electrons, Bloch states, gaps, density of states, Fermi surfaces, filling, effective mass — into the working picture for real materials: how band diagrams are read, computed, and measured, and how a few parameters (gap, masses, valley degeneracy, Fermi surface shape) decide whether a material becomes a wire, transistor channel, solar absorber, or magnet.

## Reading a band diagram

A band diagram plots E_n(**k**) along straight paths between high-symmetry points of the Brillouin zone, conventionally labelled Γ (zone centre), X, L, K, W, and others depending on lattice. The horizontal axis is not a single variable but a path through three-dimensional k-space, stitched together; distances along it are meaningful within each segment. The Fermi level is drawn as a horizontal line. Bands crossing it indicate a metal, and the crossing points are where the path pierces the Fermi surface. A gap between the highest occupied and lowest unoccupied states, with E_F inside it, indicates a semiconductor or insulator.

Silicon's diagram shows the valence band maximum at Γ and six conduction band minima along the Γ–X directions, about 85 percent of the way to X: an indirect gap of 1.12 eV with six equivalent valleys. Gallium arsenide has both extrema at Γ: a direct gap of 1.42 eV, with a steep conduction band reflecting m* = 0.067m. Copper's diagram shows a broad s-like band crossing E_F and flat d bands a few eV below, the source of its colour through interband absorption of blue-green light. Graphene, a single atomic layer, has valence and conduction bands touching at points K and K′ with linear dispersion E = ±ħv_F|**k**|, v_F ≈ 1.0 × 10⁶ m/s: a zero-gap semiconductor whose carriers behave like massless relativistic particles, with density of states vanishing linearly at the touching point.

Slopes give velocities, curvatures effective masses, flat regions density-of-states peaks. A band diagram plus a density-of-states plot usually predicts conductivity type, optical edge, and thermopower sign. It does not show lifetimes: mobility needs scattering physics beyond perfect-crystal bands.

## Computing bands: density functional theory

Modern band structures come mostly from **density functional theory** (DFT), which replaces the interacting many-electron problem by an effective single-electron problem in a potential determined by the electron density, solved self-consistently. With standard approximations (local density or generalised gradient functionals), DFT predicts lattice constants to about 1 percent, band dispersions and Fermi surfaces well, and effective masses usefully — but systematically underestimates band gaps, famously giving silicon about 0.5–0.6 eV instead of 1.12 eV. The gap error arises because the Kohn–Sham eigenvalues of DFT are not, strictly, excitation energies. Corrections such as GW many-body perturbation theory or hybrid functionals restore gaps at higher computational cost. Knowing which level of theory produced a diagram, and its known biases, is part of reading it responsibly.

Spin-orbit coupling splits bands in heavy-element materials and underlies topological insulators, where band inversion creates protected Dirac-like surface states inside a bulk gap (about 0.3 eV in bismuth selenide). Bands carry a topological invariant, and boundaries between different invariants must host conducting states.

## Measuring bands

Experiment confronts calculation through several windows. **ARPES** (Topic 5) maps occupied E(**k**) directly. **Optical spectroscopy** measures gaps and interband transitions: absorption edges, reflectivity, and ellipsometry give E_g and its direct or indirect character, while photoluminescence measures emission near the gap. **Quantum oscillations** give Fermi surface areas and cyclotron masses. **Cyclotron resonance** gives effective masses. **Transport** — Hall effect, resistivity, thermopower — gives carrier densities, signs, and mobilities. **Scanning tunnelling spectroscopy** measures the local density of states with atomic spatial resolution, imaging standing-wave patterns of surface electrons that encode dispersion. Agreement among these independent probes is what makes a band structure trustworthy.

## Band engineering

Band parameters are designed, not just measured. **Alloying** tunes gaps: AlGaAs from GaAs 1.42 eV toward AlAs near 2.16 eV; InGaN from about 0.7 to 3.4 eV, the basis of blue and white diodes. **Quantum confinement** raises subband energies: a 10 nm GaAs well puts the electron ground subband about 56 meV above the bulk edge, shifting laser emission. **Strain** splits valleys and changes mobilities, as in strained-silicon transistor channels. **Heterostructures** align bands to make wells and two-dimensional electron gases with mobilities over 100 m²/V·s at low temperature.

## Limits of the band picture

Band theory assumes a perfect periodic crystal and independent electrons in a mean field. Its known failure modes map the frontier. Strong correlations produce Mott insulators and heavy-fermion metals where effective masses reach hundreds of times m. Disorder localises states and smears band edges into tails, important in amorphous semiconductors used in thin-film solar cells and displays. Electron–phonon coupling renormalises masses and gaps with temperature — silicon's gap shrinks from about 1.17 eV at low temperature to 1.12 eV at 300 K — and drives conventional superconductivity. Excitons, bound electron–hole pairs, shift optical edges by meV in bulk semiconductors and by hundreds of meV in two-dimensional materials. None of this invalidates the band framework; it defines the corrections a specialist adds, in order of importance for the material at hand.

The enduring achievement is compression. A crystal contains of order 10²³ interacting electrons, yet its electronic behaviour is captured, to useful accuracy, by a set of functions E_n(**k**) over one Brillouin zone and a chemical potential. Every topic in this sprint was a facet of that compression: counting states, folding by periodicity, gaps from diffraction, occupation from Fermi–Dirac statistics, dynamics from curvature. When you meet a new material, the productive questions are now automatic: What is the electron count per cell? Where are the band extrema, and what is the gap? What are the masses and degeneracies? Where does E_F sit, and what does the Fermi surface look like? Answer those, and the material's electronic personality is largely known.

> **Misconception:** A computed band diagram is exact. It comes from approximations — chosen functional, perfect crystal, usually zero temperature — and standard DFT gaps are systematically too small. Treat diagrams as maps with known distortions, cross-checked against spectroscopy and transport. The horizontal axis is a path through momentum space, not a spatial coordinate.

## Worked examples

**Example 1 — Quantum well shift.** An electron in a GaAs well of width L = 10 nm, m* = 0.067m, treated as a particle in an infinite box, has ground energy E₁ = h²/(8m*L²). For a free electron in a 10 nm box this is 3.76 meV; dividing by 0.067 gives about 56 meV. The emitted photon energy rises by roughly this amount plus the smaller hole confinement, shifting wavelength from 873 nm (bulk GaAs) to about 1240/(1.42 + 0.06) ≈ 838 nm. Real wells have finite barriers, reducing the shift somewhat.

**Example 2 — Dirac carriers in graphene.** Near the K point, E = ħv_Fk with v_F = 1.0 × 10⁶ m/s. At k = 1.0 × 10⁸ m⁻¹, E = 1.055 × 10⁻³⁴ × 10⁶ × 10⁸ = 1.055 × 10⁻²⁰ J ≈ 66 meV. The velocity is v_F regardless of energy, unlike a parabolic band. If graphene is doped to E_F = 0.20 eV, the carrier density is n = k_F²/π with k_F = E_F/(ħv_F) ≈ 3.0 × 10⁸ m⁻¹, giving n ≈ 2.9 × 10¹⁶ m⁻² = 2.9 × 10¹² cm⁻², a typical gate-induced density.

**Example 3 — Choosing a detector material.** A detector must respond at wavelength 1,550 nm, photon energy 1240/1550 = 0.80 eV, but reject visible light above 2.0 eV as little as possible — in practice one chooses a gap just below 0.80 eV so absorption is strong at the target and the thermal dark current, scaling with exp(−E_g/2k_BT), is as small as possible. Indium gallium arsenide alloys with E_g ≈ 0.75 eV are the standard choice, lattice-matched to indium phosphide substrates. Silicon, with E_g = 1.12 eV, is transparent at 1,550 nm and useless here despite its excellence elsewhere.

## Exercises

1. A band diagram shows E_F crossing two bands, one with steep slope and one nearly flat at the crossing. Which contributes more to conductivity, which more to the electronic heat capacity, and why?
2. Standard DFT gives a material's gap as 0.60 eV while optical measurements give 1.12 eV. Is the calculation necessarily wrong about the band shapes and masses? What correction methods exist, and what would you trust DFT for?
3. Estimate the ground subband energy for electrons (m* = 0.067m) in GaAs wells of width 5 nm and 20 nm, infinite-barrier model. State the scaling and one reason real shifts are smaller.
4. Graphene is doped to n = 1.0 × 10¹⁶ m⁻². Find k_F and E_F using E = ħv_Fk, v_F = 1.0 × 10⁶ m/s, and n = k_F²/π.
5. A solar absorber should have a gap near 1.3–1.4 eV for single-junction efficiency under sunlight. Using λ = 1240/E_g, find the absorption-edge wavelength range, and explain why much smaller or larger gaps waste energy.
6. List four independent experimental probes of band structure and state, for each, one quantity it measures directly and one limitation.

### Solutions

1. The steep band has high group velocity and light mass, so it dominates conductivity. The flat band has high density of states at E_F, so it dominates the heat capacity coefficient γ ∝ g(E_F) and Pauli susceptibility. Conductivity weights velocity squared; thermodynamics weights state count.
2. Not necessarily. Standard DFT (LDA/GGA) systematically underestimates gaps because Kohn–Sham eigenvalues are not excitation energies, while dispersions, Fermi surfaces, and masses are often reliable. GW calculations and hybrid functionals correct gaps at higher cost. Trust standard DFT for band ordering, shapes, Fermi surface topology, and trends across related materials; verify absolute gaps against experiment or higher-level theory.
3. E₁ scales as 1/L². From 56 meV at 10 nm: at 5 nm, E₁ ≈ 224 meV; at 20 nm, E₁ ≈ 14 meV. Real barriers are finite, so the wavefunction leaks out, the effective width is larger, and the shift is smaller; nonparabolicity also matters at large confinement energies.
4. k_F = √(πn) = √(π × 10¹⁶) ≈ 1.77 × 10⁸ m⁻¹. E_F = ħv_Fk_F = 1.055 × 10⁻³⁴ × 10⁶ × 1.77 × 10⁸ ≈ 1.87 × 10⁻²⁰ J ≈ 0.117 eV.
5. λ ranges from 1240/1.4 ≈ 886 nm to 1240/1.3 ≈ 954 nm. Photons below the gap are not absorbed, wasting their energy if the gap is too large. Photons far above the gap create carriers that thermalise to the band edges, wasting the excess as heat if the gap is too small. The optimum near 1.34 eV balances transmission loss against thermalisation loss; silicon at 1.12 eV is close enough to dominate the industry.
6. Examples: ARPES measures occupied E(k) directly; limitation, surface sensitivity and occupied states only. Optical absorption measures gap and transition energies; limitation, momentum-integrated and exciton shifts. Quantum oscillations measure extremal Fermi surface areas and cyclotron masses; limitation, requires clean samples, low temperature, high field, and metals only. Cyclotron resonance measures effective masses; limitation, needs ω_cτ much greater than 1. Hall effect measures carrier density and sign; limitation, multi-band conduction complicates interpretation. Tunnelling spectroscopy measures local density of states; limitation, surface and tip effects.

## Essay prompts

1. A new crystalline material is reported. Describe the sequence of band-structure questions you would ask — counting, gap, extrema, masses, Fermi surface — and which measurement or calculation answers each. What would make you suspect the band picture is failing?
2. Band engineering tunes gaps by alloying, confinement, and strain. Explain each mechanism in band terms, with one device example each, and discuss what limits how far each tuning can be pushed.
