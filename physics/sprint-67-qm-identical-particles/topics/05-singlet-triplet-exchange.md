# Topic 5 — Two Electrons: Singlet, Triplet, and Exchange Splitting

Helium gas in a discharge tube glows with two families of spectral lines that never mix. Nineteenth-century spectroscopists thought there were two kinds of helium, parahelium and orthohelium. There is one helium. The two families are two symmetry classes of two-electron states, singlet and triplet, and transitions between them are strongly suppressed. The same splitting, in solid iron, aligns electron spins into ferromagnetism. One mechanism, two technologies: lamps and magnets.

## Spin states of two electrons

Each electron has spin projections up and down along a chosen axis. Two electrons give four product spin states: up-up, up-down, down-up, down-down. Exchange symmetry reorganises them. The **triplet** states are symmetric under exchange:

$$ |↑↑⟩,   (1/√2)(|↑↓⟩ + |↓↑⟩),   |↓↓⟩ $$

These have total spin S = 1, with projections +1, 0, −1 in units of h/(2π). Three states, hence triplet. The **singlet** state is antisymmetric:

$$ (1/√2)(|↑↓⟩ − |↓↑⟩) $$

It has total spin S = 0, one state. Check the exchange: swapping the two electrons in the singlet turns |↑↓⟩ into |↓↑⟩ and vice versa, so the difference flips sign. In the triplet middle state, the sum is unchanged. Up-up and down-down are obviously symmetric.

Electrons are fermions, so the total wavefunction, spatial times spin, must be antisymmetric. Therefore singlet spin, antisymmetric, pairs with symmetric spatial wavefunction. Triplet spin, symmetric, pairs with antisymmetric spatial wavefunction. This pairing is rigid. You cannot choose spin and spatial symmetry independently for identical fermions.

Recall from Topic 2 what spatial symmetry does. Symmetric spatial: electrons bunch, higher probability of being close, higher Coulomb repulsion energy. Antisymmetric spatial: electrons avoid each other, zero probability at coincidence, lower repulsion energy. So for two electrons in different orbitals a and b, the triplet state, with antisymmetric spatial part, has lower energy than the singlet. The energy difference is the **exchange splitting**, written 2J where J is the **exchange integral**:

$$ E_singlet = E₀ + J,    E_triplet = E₀ − J $$

Here E₀ contains the orbital energies and the direct Coulomb repulsion, the average repulsion both states share. J is positive for the usual atomic case. It measures the repulsion saved by antisymmetric avoidance. Typical atomic exchange splittings are of order 0.1 to 1 eV, enormous compared with magnetic dipole interactions between electron spins, which are near 10^-4 eV. Exchange is electrostatic energy filtered by symmetry. It only looks magnetic because it depends on relative spin orientation.

## Hund's first rule

**Hund's first rule** states: for electrons in degenerate orbitals, the lowest-energy arrangement maximises total spin. Now you see why. Parallel spins mean triplet-like symmetric spin, antisymmetric spatial, electrons avoiding each other, lower repulsion. The rule is exchange physics, not magnetism. Carbon's ground state, with two unpaired electrons in separate p orbitals with parallel spins, follows it. Oxygen molecules have a triplet ground state, two unpaired electrons with parallel spins, which is why liquid oxygen is attracted to a magnet, a standard demonstration. Paramagnetism of O₂ is exchange splitting made visible.

Note the condition: degenerate or near-degenerate orbitals. If one orbital is much lower in energy, both electrons may pair in it as a singlet despite the exchange penalty, because the orbital energy saving wins. Helium's ground state does exactly this, Topic 6. The competition between orbital energy gaps and exchange J decides pairing throughout chemistry and magnetism. In iron, exchange favours parallel alignment of neighbouring atomic spins with an effective coupling that survives to the Curie temperature, 1043 K, where thermal energy k_B T = 0.090 eV finally disorders the alignment. The underlying J values are larger; thermal disordering of a collective system is a separate calculation.

## Selection rules between families

Electric dipole transitions, the usual light emission and absorption, act on spatial coordinates and do not flip spin. They therefore connect singlet to singlet and triplet to triplet, but not singlet to triplet. This is the **spin selection rule**, ΔS = 0. Parahelium, singlet states, and orthohelium, triplet states, form two nearly separate spectral systems. The rule is not absolute: spin-orbit coupling mixes singlet and triplet slightly, more strongly in heavy atoms, allowing weak intercombination lines. Mercury lamps exploit exactly such a line. In helium the mixing is tiny, so the two families look like two elements. The lowest triplet state of helium, 19.82 eV above ground, is metastable, living about 8000 seconds in isolation because it cannot decay by an allowed dipole transition to the singlet ground state. Metastable helium atoms carry that stored energy into collisions, which is used in helium-neon lasers and in surface analysis.

A useful estimate of J: the exchange integral scales with the overlap of the two orbitals and the Coulomb energy e^2/(4πε₀r) at atomic distances. With e^2/(4πε₀) = 1.44 eV·nm and r ≈ 0.1 nm, the Coulomb scale is about 14 eV. Overlap factors reduce J to a fraction of this, commonly 0.1 to 2 eV in atoms. Even the low end, 0.1 eV, corresponds to a temperature of 1160 K. Exchange energies are chemical energies. Treat any explanation of magnetism based on tiny magnetic dipole forces with suspicion; the numbers do not add up, and exchange is the real mechanism.

> **Misconception:** "Parallel spins attract each other magnetically, which is why triplet states are lower and iron is magnetic." Wrong by four orders of magnitude. Magnetic dipole interaction between two electron spins at 0.1 nm is roughly 10^-4 eV. Exchange splitting is 0.1 to 1 eV. The spins do not pull each other. Antisymmetry keeps same-spin electrons apart, reducing electrostatic repulsion. Magnetism is electrostatics plus symmetry.

## Worked examples

**Example 1 — helium excited state splitting.** Helium with one electron in 1s and one in 2s has singlet energy 20.61 eV above ground and triplet energy 19.82 eV above ground. Find J and E₀ relative to ground. E_singlet − E_triplet = 2J = 20.61 − 19.82 = 0.79 eV, so J = 0.40 eV. E₀ = (20.61 + 19.82)/2 = 20.22 eV. The triplet sits lower, as predicted. Thermal energy at 300 K is 0.026 eV, far below 2J, so thermal population of the singlet from the triplet is negligible. Spectroscopy, not heat, accesses these states.

**Example 2 — magnetic dipole scale.** Estimate dipole-dipole energy between two electron magnetic moments μ_B = 9.27 × 10^-24 J/T separated by 0.1 nm. Order of magnitude: (μ₀/4π) μ_B^2/r^3 = 10^-7 × (9.27 × 10^-24)^2/(10^-10)^3 = 10^-7 × 8.6 × 10^-47/10^-30 = 8.6 × 10^-24 J = 5.4 × 10^-5 eV. Compare exchange J ≈ 0.4 eV from Example 1. Ratio about 7400. Dipole forces cannot explain atomic singlet-triplet splitting or ferromagnetism. Numbers first, stories second.

**Example 3 — pairing decision.** Two orbitals differ in energy by Δ = 0.30 eV. Exchange integral for separate occupancy is J = 0.40 eV, and pairing both electrons in the lower orbital costs extra direct repulsion U = 0.50 eV relative to separate occupancy. Compare: paired singlet energy, relative to a common zero, is −Δ + U = −0.30 + 0.50 = +0.20 eV, taking separate triplet as −J = −0.40 eV and separate singlet as +J = +0.40 eV. Lowest is the separate triplet at −0.40 eV. Parallel spins in different orbitals win, Hund's rule. If Δ were 1.5 eV, paired energy would be −1.5 + 0.5 = −1.0 eV, below the triplet, and pairing would win. The crossover is arithmetic, not taste.

## Calculation exercises

1. Write the four two-electron spin product states and sort them into singlet and triplet combinations. State S for each group.
2. A two-electron state has symmetric spatial wavefunction. What spin state must accompany it for electrons, and why?
3. Singlet and triplet energies are 5.40 eV and 4.60 eV above a reference. Find J and E₀.
4. Using J from Exercise 3, compute 2J/(k_B T) at T = 300 K, k_B T = 0.0259 eV. What does the ratio imply for thermal mixing?
5. Estimate e^2/(4πε₀r) in eV for r = 0.05 nm, 0.1 nm, and 0.2 nm, using 1.44 eV·nm for the numerator.
6. Iron's Curie temperature is 1043 K. Compute k_B T in eV at that temperature. Compare with a typical exchange J = 0.4 eV and comment.
7. Oxygen's triplet ground state lies about 0.98 eV below the lowest singlet state. Find the effective J. Is thermal excitation to the singlet significant at 300 K?
8. Two orbitals differ by Δ = 0.80 eV, J = 0.25 eV, pairing cost U = 0.60 eV. Using the Example 3 scheme, decide the ground arrangement.

## Essay prompts

1. Parahelium and orthohelium fooled spectroscopists into positing two elements. Explain the singlet-triplet structure, the ΔS = 0 selection rule, and why the lowest triplet is metastable with a lifetime near 8000 s.
2. Hund's first rule is usually memorised in chemistry. Derive it from antisymmetry and Coulomb repulsion, state its conditions, and give one case where pairing wins instead.
3. Ferromagnetism is often attributed to magnetic forces between spins. Refute this with numbers and replace it with the exchange mechanism. Why does the ordering survive to 1043 K in iron?

## Solutions

1. Products: up-up, up-down, down-up, down-down. Triplet, S = 1: up-up, (up-down + down-up)/√2, down-down. Singlet, S = 0: (up-down − down-up)/√2.
2. Singlet spin, because total antisymmetry requires (+1 spatial) × (−1 spin) = −1. Triplet spin with symmetric spatial would give a symmetric total, forbidden for electrons.
3. 2J = 5.40 − 4.60 = 0.80 eV, J = 0.40 eV. E₀ = (5.40 + 4.60)/2 = 5.00 eV.
4. 2J = 0.80 eV. Ratio 0.80/0.0259 ≈ 31. Boltzmann factor exp(−31) ≈ 3 × 10^-14. Thermal mixing is utterly negligible.
5. r = 0.05 nm: 1.44/0.05 = 28.8 eV. r = 0.1 nm: 14.4 eV. r = 0.2 nm: 7.2 eV. Atomic Coulomb energies are tens of eV; exchange is a fraction of this.
6. k_B T = 8.62 × 10^-5 × 1043 = 0.090 eV. This is below J = 0.4 eV, as expected: collective disordering occurs before individual exchange bonds are thermally broken one by one. Order-of-magnitude consistency, not equality, is the check.
7. 2J = 0.98 eV, J = 0.49 eV. Ratio to k_B T: 0.98/0.0259 ≈ 38. Thermal singlet population is negligible; O₂ stays triplet and paramagnetic.
8. Paired: −Δ + U = −0.80 + 0.60 = −0.20 eV. Separate triplet: −J = −0.25 eV. Separate singlet: +0.25 eV. Triplet separate occupancy wins narrowly. A slightly larger Δ would flip the result to pairing.

## Summary

Two-electron spin states split into a symmetric triplet, S = 1, three states, and an antisymmetric singlet, S = 0, one state. Fermion antisymmetry pairs triplet spin with antisymmetric spatial wavefunction and singlet spin with symmetric spatial wavefunction. Antisymmetric spatial states avoid coincidence, reducing Coulomb repulsion, so triplets usually lie lower by the exchange splitting 2J, with J of order 0.1 to 1 eV in atoms. This explains Hund's first rule, para- and orthohelium spectra, O₂ paramagnetism, and the energy scale of ferromagnetism. Magnetic dipole forces, near 10^-5 eV, explain none of it.

**What you can now do:** construct singlet and triplet states, pair spin and spatial symmetry correctly, extract J from measured splittings, and decide pairing versus parallel-spin arrangements by comparing Δ, U, and J.

Forward link: Topic 6 builds the helium atom itself: ground-state energy, screening, and why a variational effective nuclear charge near 1.69 explains the measured ionisation energy.
