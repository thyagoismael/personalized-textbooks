# Topic 1 — The Free Electron Model

A metal conducts electricity, reflects light, and has a heat capacity that refuses classical behaviour at low temperature. One crude model explains much of this: valence electrons as a gas of free particles in a uniform positive background, ignoring ion positions. This **free electron model**, made quantum mechanical by Sommerfeld, is wrong in detail — the periodic potential returns in Topic 2 — but it gets the energy scale, speed scale, and counting right.

## Electrons in a box with periodic boundary conditions

Take N electrons in a cube of side L and volume V = L³. Inside, the potential energy is taken as constant, set to zero. Each electron is then a free particle with momentum **p** and energy E = p²/2m, where m is the electron mass. Quantum mechanics labels a free particle by its wavevector **k**, with **p** = ħ**k**, so the energy is

$$ E(k) = ħ²k² / 2m $$

To count states, impose **periodic boundary conditions**: the wavefunction must repeat after a shift by L in any direction. This is a mathematical convenience, not a claim that the sample is a ring. It removes surface effects from the counting while keeping the bulk physics, which is what we want when L is macroscopic and surface atoms are a negligible fraction. Periodicity forces each component of **k** to be an integer multiple of 2π/L:

$$ k_x = 2πn_x / L, \quad k_y = 2πn_y / L, \quad k_z = 2πn_z / L $$

with integers n_x, n_y, n_z running over positive, negative, and zero values. The allowed **k** points therefore form a cubic grid in k-space with spacing 2π/L along each axis. Each grid point occupies a k-space volume of (2π/L)³ = (2π)³/V. Equivalently, the density of allowed k points is V/(2π)³ per unit k-space volume. This counting rule — one orbital state per (2π)³/V of k-space, times two for spin — will be used in every topic of this sprint.

## Filling the states: the Fermi sphere

Electrons are fermions. The Pauli exclusion principle allows at most one electron per quantum state, counting spin: each k point holds at most two electrons, one of each spin. At zero temperature the system minimises its total energy by filling the lowest-energy states first. Since energy depends only on |**k**|, the filled region is a sphere in k-space, the **Fermi sphere**, with radius k_F, the **Fermi wavevector**. Its surface is the **Fermi surface**, in this model a perfect sphere. The energy at the surface is the **Fermi energy** E_F = ħ²k_F²/2m.

Counting fixes k_F from the electron density n = N/V. The number of electrons equals twice (for spin) the number of k points inside the sphere:

$$ N = 2 × (4πk_F³/3) / ((2π)³/V) $$

Simplifying gives the central relation of the free electron model:

$$ n = k_F³ / 3π², \quad k_F = (3π²n)^(1/3) $$

Note what is absent: the sample size, the sample shape, and any property of the ions. Only the density matters. For copper, with roughly one conduction electron per atom, n ≈ 8.47 × 10²⁸ m⁻³. Then k_F ≈ 1.36 × 10¹⁰ m⁻¹, E_F ≈ 7.0 eV, and the speed of an electron at the Fermi surface, v_F = ħk_F/m, is about 1.57 × 10⁶ m/s. That is roughly half a percent of the speed of light, and it is the speed of the electrons that carry current even in a wire carrying no current at all: they move fast in all directions, and a current is only a slight imbalance.

The de Broglie wavelength at the Fermi surface, λ_F = 2π/k_F, is about 0.46 nm for copper — comparable to the atomic spacing. Electron waves therefore diffract strongly from the lattice, which is why the periodic potential of Topic 2 matters.

## The Fermi temperature and why classical intuition fails

Divide the Fermi energy by Boltzmann's constant to get the **Fermi temperature**, T_F = E_F/k_B. For copper, E_F ≈ 7.0 eV gives T_F ≈ 81,000 K. Room temperature, 300 K, is less than half a percent of T_F. In the language of statistical mechanics the electron gas is deeply **degenerate**: thermal energy k_BT ≈ 0.026 eV at 300 K is a small perturbation on a distribution set almost entirely by the Pauli principle.

This resolves an old puzzle. A classical electron gas would contribute (3/2)Nk_B to the heat capacity, easily detectable beside the lattice 3Nk_B. It is absent because almost all electrons are buried inside the Fermi sphere with no empty states nearby. Only the fraction of order T/T_F within k_BT of E_F can respond thermally, so the electronic heat capacity is smaller by roughly that factor and proportional to T (Topic 4).

The degeneracy also gives a large zero-temperature pressure. The mean electron energy at T = 0 is (3/5)E_F, so the pressure is (2/5)nE_F, about 38 GPa for copper, balanced by attraction to the ion cores. Squeezing electrons into a small volume costs real energy, a major reason solids have the densities they do.

## What the model explains, and where it breaks

Adding occasional scattering, characterised by a relaxation time τ, gives Ohm's law: a field shifts the Fermi sphere slightly, scattering limits the shift, and **J** = σ**E** with σ = ne²τ/m. For copper σ ≈ 5.96 × 10⁷ S/m implies τ ≈ 2.5 × 10⁻¹⁴ s and mean free path l = v_Fτ ≈ 39 nm, over a hundred atomic spacings. Scattering comes from vibrations, impurities, and defects, not from the perfect periodic array: a Bloch wave in a perfect crystal does not decay.

The model also predicts the Hall coefficient R_H = −1/(ne), the plasma frequency, and the linear-in-T electronic heat capacity. For alkali metals such as sodium (n ≈ 2.65 × 10²⁸ m⁻³, E_F ≈ 3.24 eV) these are quantitatively good.

The failures are equally instructive. The model cannot say why some solids are insulators: with any electron density at all, it predicts a partially filled Fermi sphere and hence a metal. It predicts the wrong sign of the Hall coefficient for some metals, meaning the charge carriers sometimes behave as if positively charged. It gives no account of why conductivity varies so enormously between materials with similar densities. All three failures trace to the same omission: the periodic potential. Restoring it turns the single parabola into bands separated by gaps, and everything else follows.

> **Misconception:** Electrons in a metal at rest are nearly stationary, and current makes them move. In fact Fermi-surface electrons move at about 10⁶ m/s with no current; velocities cancel by symmetry. Drift velocities are of order 10⁻⁴ m/s. Current is a tiny shift of a fast distribution, and the states are waves extending through the crystal, not balls bouncing between ions.

## Worked examples

**Example 1 — Fermi energy of sodium.** Sodium has n ≈ 2.65 × 10²⁸ m⁻³. Then k_F = (3π²n)^(1/3) = (3π² × 2.65 × 10²⁸)^(1/3) ≈ 9.22 × 10⁹ m⁻¹. The Fermi energy is E_F = ħ²k_F²/2m. Using ħ²/2m = 3.81 eV·Å² and k_F = 0.922 Å⁻¹ gives E_F = 3.81 × 0.922² ≈ 3.24 eV. The Fermi speed is v_F = ħk_F/m ≈ 1.07 × 10⁶ m/s, and T_F = E_F/k_B ≈ 3.24 eV / (8.617 × 10⁻⁵ eV/K) ≈ 37,600 K.

**Example 2 — Counting states in a small cube.** A metal cube of side L = 1.0 μm has volume 10⁻¹⁸ m³. With n = 8.47 × 10²⁸ m⁻³ it contains N ≈ 8.47 × 10¹⁰ conduction electrons. The k-space grid spacing is 2π/L ≈ 6.28 × 10⁶ m⁻¹, tiny compared with k_F ≈ 1.36 × 10¹⁰ m⁻¹: there are over two thousand grid points across the Fermi radius. Treating the sum over states as an integral over k-space is therefore an excellent approximation, which is why the counting formulas work.

**Example 3 — Mean free path from conductivity.** Silver has σ ≈ 6.30 × 10⁷ S/m and n ≈ 5.86 × 10²⁸ m⁻³. From σ = ne²τ/m, τ = σm/(ne²) ≈ (6.30 × 10⁷ × 9.11 × 10⁻³¹) / (5.86 × 10²⁸ × (1.602 × 10⁻¹⁹)²) ≈ 3.8 × 10⁻¹⁴ s. With E_F ≈ 5.50 eV, v_F ≈ 1.39 × 10⁶ m/s, so l = v_Fτ ≈ 53 nm. Cooling a pure sample lengthens τ dramatically; in very pure metals at low temperature mean free paths of millimetres occur.

## Exercises

1. Potassium has n ≈ 1.40 × 10²⁸ m⁻³. Compute k_F, E_F in eV, v_F, and T_F. Compare with sodium and explain the trend.
2. Show that the average energy per electron at T = 0 is (3/5)E_F. Hint: integrate E times the density of states, which is proportional to √E, from 0 to E_F, and divide by the integral of the density of states alone.
3. A hypothetical metal has E_F = 5.0 eV. Find n, k_F, and λ_F. How does λ_F compare with a typical lattice spacing of 0.36 nm?
4. Estimate the Fermi pressure for sodium (E_F = 3.24 eV, n = 2.65 × 10²⁸ m⁻³) and compare with atmospheric pressure, 1.01 × 10⁵ Pa.
5. A copper wire of cross-section 1.0 mm² carries 10 A. The drift velocity is v_d = J/(ne). Compute v_d and compare with v_F = 1.57 × 10⁶ m/s. How long does an average electron take to drift 1.0 m?
6. The plasma frequency is ω_p = √(ne²/ε₀m). Compute ħω_p in eV for copper and the corresponding wavelength. Why are metals reflective below this frequency and increasingly transparent above it?

### Solutions

1. k_F = (3π² × 1.40 × 10²⁸)^(1/3) ≈ 7.46 × 10⁹ m⁻¹ = 0.746 Å⁻¹. E_F = 3.81 × 0.746² ≈ 2.12 eV. v_F = ħk_F/m ≈ 8.6 × 10⁵ m/s. T_F ≈ 2.12 / 8.617 × 10⁻⁵ ≈ 24,600 K. Lower density means a smaller Fermi sphere and lower E_F: E_F scales as n^(2/3).
2. With density of states g(E) = C√E, the mean energy is ∫₀^{E_F} E·C√E dE / ∫₀^{E_F} C√E dE = [(2/5)E_F^(5/2)] / [(2/3)E_F^(3/2)] = (3/5)E_F. Most electrons sit well below E_F, yet the mean is still a large fraction of it.
3. From E_F = 3.81 k_F² with k_F in Å⁻¹, k_F = √(5.0/3.81) ≈ 1.15 Å⁻¹ = 1.15 × 10¹⁰ m⁻¹. Then n = k_F³/3π² ≈ 5.1 × 10²⁸ m⁻³, and λ_F = 2π/k_F ≈ 0.55 nm, larger than but comparable to the lattice spacing. Diffraction by the lattice is unavoidable.
4. P = (2/5)nE_F = 0.4 × 2.65 × 10²⁸ × 3.24 × 1.602 × 10⁻¹⁹ ≈ 5.5 × 10⁹ Pa, about 54,000 atmospheres. It is balanced by attraction to the ions; the free electron model alone would expand.
5. J = 10 A / 10⁻⁶ m² = 10⁷ A/m². v_d = 10⁷ / (8.47 × 10²⁸ × 1.602 × 10⁻¹⁹) ≈ 7.4 × 10⁻⁴ m/s. This is about 2 × 10⁹ times smaller than v_F. Drifting 1.0 m takes about 1,350 s, roughly 23 minutes, although the electrical signal itself propagates at a large fraction of the speed of light.
6. ω_p = √(8.47 × 10²⁸ × (1.602 × 10⁻¹⁹)² / (8.854 × 10⁻¹² × 9.11 × 10⁻³¹)) ≈ 1.64 × 10¹⁶ rad/s, so ħω_p ≈ 10.8 eV and λ = 2πc/ω_p ≈ 115 nm, in the ultraviolet. Below ω_p the electron gas can oscillate fast enough to screen and reflect the field; above ω_p it cannot follow, and the metal becomes more transparent. Real copper also has interband absorption in the visible, which gives it its colour.

## Essay prompts

1. The free electron model ignores the ion cores almost completely, yet predicts Fermi energies, heat capacities, and conductivities to within tens of percent for simple metals. Explain why such a crude model works, identifying which physical facts it captures exactly and which it merely approximates.
2. "Electrons in a metal move at a million metres per second, yet a current drifts at less than a millimetre per second." Reconcile these statements, and discuss what actually travels quickly when a switch is closed in a circuit.
