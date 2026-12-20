# Topic 4 — Energy Levels, the Bohr Radius, and Spectral Series

In 1885 Johann Balmer, a Swiss schoolteacher, found that four visible hydrogen wavelengths fit one formula with integers. He had no theory of the atom. The formula worked anyway. Forty years later the Schrödinger equation explained why: energies go as −1/n^2, and photon energy is the difference between two levels. This topic turns that into calculation you can do on paper and check against a real spectrum. If you can predict the red line at 656 nm from 13.6 eV, you understand the sprint's core.

## The energy formula and its constant

Solving the radial equation gives bound energies

$$ E_n = − (m_e e^4/(2 (4π ε₀)^2 (h/(2π))^2)) (1/n^2) = − 13.6 eV / n^2 $$

The constant 13.6 eV is the **ionization energy** of hydrogen from the ground state: supply at least that much, by photon or collision, and the electron leaves. More precisely 13.598 eV with the reduced-mass correction, Topic 1's fixed-proton approximation repaired. The **Bohr radius** is the length built from the same constants,

$$ a₀ = 4π ε₀ (h/(2π))^2/(m_e e^2) = 5.29 × 10^-11 m = 0.0529 nm $$

It sets the size scale of the ground state and appears in every radial function. Note the combination: stronger charge e shrinks the atom, heavier electron shrinks it, larger h/(2π) inflates it. If Planck's constant were twice as large, atoms would be four times wider and four times more weakly bound, and chemistry would run at different temperatures. The constants are not decoration. They are why matter has the size and energy scale it does.

Levels crowd as n rises: −13.6, −3.40, −1.51, −0.85, −0.544 eV for n = 1 to 5, approaching zero. The gap from n = 1 to n = 2 is 10.2 eV, most of the binding. An atom in n = 2 is already three quarters of the way to ionization in energy terms. High-n states, called **Rydberg states**, are enormous, radius scaling as n^2 a₀, weakly bound, and easily disturbed by stray fields. At n = 100, radius is about 0.53 micrometres, the size of a small bacterium, and binding energy is 1.36 meV, below room-temperature kT. Laboratories make such atoms deliberately for precision measurement and quantum computing research. Nature makes them in interstellar gas, where radio telescopes detect transitions between n near 100 levels at centimetre wavelengths.

## Photons and transitions

When an electron drops from level n_i to lower level n_f, the atom emits a photon with energy equal to the difference:

$$ E_photon = E_i − E_f = 13.6 eV (1/n_f^2 − 1/n_i^2) = h c/λ $$

Absorption is the reverse: a photon is absorbed only if its energy matches a level difference, within the line width. That selectivity is why gases absorb at exactly the wavelengths they emit, and why a spectroscope identifies elements in stars, furnace gases, and pollution plumes. The **Rydberg formula** writes the same fact in wavelength form:

$$ 1/λ = R_H (1/n_f^2 − 1/n_i^2) $$

with **Rydberg constant** R_H = 1.097 × 10^7 m^-1 for hydrogen. Check consistency: h c R_H = 13.6 eV. Two forms, one physics. Use energy form for electronvolt arithmetic, wavelength form for spectra.

Series are named by final level. Drops to n_f = 1 form the **Lyman series**, ultraviolet, starting at 121.6 nm for 2 → 1. Drops to n_f = 2 form the **Balmer series**, visible and near ultraviolet: 656.3 nm red (3 → 2), 486.1 nm blue-green (4 → 2), 434.0 nm violet (5 → 2), converging to 364.6 nm at the series limit, n_i = ∞. Drops to n_f = 3 form the **Paschen series**, infrared, 1875 nm for 4 → 3. Higher series go further infrared and radio. Each series limit corresponds to ionization from that level: 13.6 eV from n = 1, 3.40 eV from n = 2. Beyond the limit lies a continuum, capture and ionization photons of any higher energy, as in Topic 1.

Selection rules restrict which transitions emit strongly by electric dipole radiation: l must change by exactly one, Δl = ±1, and m changes by 0 or ±1. So 2p → 1s is allowed and fast, lifetime near 1.6 ns. The 2s → 1s transition has Δl = 0 and is forbidden as a single-photon process. The 2s state lives about 0.12 s, roughly 10^8 times longer, decaying by emitting two photons. Metastable states like this store energy in lasers and in astrophysical gas. A level diagram without selection rules overpromises lines. Always ask whether the transition is allowed.

## Hydrogen-like ions

One electron around a nucleus of charge Z e obeys the same solution with e^2 replaced by Z e^2. Energies scale as Z^2, radius shrinks as 1/Z:

$$ E_n = − 13.6 Z^2 eV / n^2 $$

Helium ion He+, Z = 2: ground energy −54.4 eV. Lithium ion Li2+, Z = 3: −122 eV. X-ray lines from highly charged ions in hot plasma follow this scaling, shifted into the X-ray range. This is also a first estimate for inner electrons in heavy atoms, which see nearly the full nuclear charge because they sit inside the screening cloud. Topic 8 uses that. The scaling fails when Z is large enough that electron speed approaches light speed, roughly Z above a few tens for ground states, and relativistic corrections stop being small. Uranium inner electrons move at a large fraction of c. Chemistry of heavy elements carries relativistic fingerprints for this reason.

> **Misconception:** "The electron falls to a lower orbit and radiates the energy difference as it spirals, like a braking charge." Wrong. Emission is a transition between stationary states. The atom is in one state, then in another, and a photon carries the difference. There is no spiral, no intermediate energy, and no radiation from a stationary state at all, which is precisely what classical electromagnetism could not explain.

## Worked examples

**Example 1 — the red Balmer line.** Transition 3 → 2. E_photon = 13.6 × (1/4 − 1/9) = 13.6 × (5/36) = 1.89 eV. Wavelength: λ = 1240 eV nm / 1.89 eV = 656 nm. Red, as observed. Check: below the Balmer limit energy 3.40 eV, above the next line 4 → 2. Consistent.

**Example 2 — ionization from n = 2.** Energy needed: 0 − (−3.40) = 3.40 eV. Longest wavelength photon that can do it: λ = 1240/3.40 = 365 nm, near ultraviolet, the Balmer series limit. A red 656 nm photon cannot ionize hydrogen from n = 2, however intense the beam, in single-photon absorption. Intensity adds photons, not energy per photon. That is the photoelectric lesson returning in atomic form.

**Example 3 — He+ ground state and size.** Z = 2. E_1 = −13.6 × 4 = −54.4 eV. Characteristic radius a₀/Z = 0.026 nm. First excitation, 2 → 1 emission: ΔE = 54.4 × (1 − 1/4) = 40.8 eV, λ = 1240/40.8 = 30.4 nm, extreme ultraviolet. Doubling nuclear charge quadruples energies and halves wavelengths squared in effect. Check scaling before trusting any such number.

## Calculation exercises

1. Compute E_n for n = 1 to 6 and the ionization energy from each level.
2. Find wavelength and series for transitions 2 → 1, 4 → 2, 5 → 3, and 6 → 4. Name the spectral region of each.
3. A photon of wavelength 486 nm is absorbed by hydrogen in n = 2. To which level does the electron rise? Show the arithmetic.
4. What is the shortest wavelength in the Balmer series, and what physical process does it correspond to?
5. Hydrogen in n = 4 emits. List all possible final levels, photon energies, and state which lines are Balmer.
6. For Li2+, Z = 3, compute ground energy, ionization energy, and the 2 → 1 wavelength.
7. A Rydberg atom has n = 50. Estimate radius as n^2 a₀ and binding energy. Compare binding with kT = 0.025 eV.
8. Transition 3d → 1s: apply Δl = ±1 and state whether single-photon emission is allowed. Suggest the actual decay route in steps.

## Essay prompts

1. Balmer fit a formula with no atomic theory. What does that episode teach about the difference between a pattern, a law, and an explanation? Give one modern parallel from engineering data.
2. Why does each spectral series have a limit and a continuum beyond it? Connect your answer to bound and unbound states, and to what a spectroscopist sees at the limit.
3. Selection rules make 2s metastable. Explain why forbidden does not mean impossible, using lifetime numbers, and name one technology or observation that depends on metastable states.

## Solutions

1. E_n: −13.6, −3.40, −1.51, −0.85, −0.544, −0.378 eV. Ionization from each: 13.6, 3.40, 1.51, 0.85, 0.544, 0.378 eV.
2. 2 → 1: ΔE = 10.2 eV, λ = 122 nm, Lyman, ultraviolet. 4 → 2: ΔE = 13.6 × (1/4 − 1/16) = 2.55 eV, λ = 486 nm, Balmer, visible. 5 → 3: ΔE = 13.6 × (1/9 − 1/25) = 0.967 eV, λ = 1280 nm, Paschen, infrared. 6 → 4: ΔE = 13.6 × (1/16 − 1/36) = 0.472 eV, λ = 2630 nm, Brackett, infrared.
3. Photon energy 1240/486 = 2.55 eV. Starting at −3.40 eV, final energy −0.85 eV, which is n = 4. Absorption 2 → 4, reverse of the 486 nm emission.
4. Series limit n_i = ∞: E = 3.40 eV, λ = 365 nm. It corresponds to ionization from n = 2, electron just freed with zero kinetic energy.
5. Finals n = 3, 2, 1. Energies: 4 → 3: 0.661 eV; 4 → 2: 2.55 eV, Balmer; 4 → 1: 12.75 eV. Direct 4 → 1 and 4 → 3 depend on l for allowedness; energies do not.
6. E_1 = −13.6 × 9 = −122 eV. Ionization 122 eV. ΔE for 2 → 1: 122 × 3/4 = 91.8 eV, λ = 13.5 nm.
7. Radius ≈ 2500 × 0.0529 nm = 132 nm. Binding = 13.6/2500 = 0.00544 eV, well below kT. Room-temperature collisions and fields destroy such states quickly; experiments shield and cool them.
8. 3d has l = 2, 1s has l = 0, Δl = −2. Forbidden as single-photon dipole emission. Decay proceeds 3d → 2p → 1s, each step Δl = −1, emitting two photons in cascade.

## Summary

Hydrogen energies are E_n = −13.6 eV/n^2, size scale a₀ = 0.0529 nm. Photon energy equals level difference, equivalently 1/λ = R_H (1/n_f^2 − 1/n_i^2). Lyman, Balmer, and Paschen series end on n = 1, 2, 3, in ultraviolet, visible, and infrared, each converging to an ionization limit with continuum beyond. Dipole selection rule Δl = ±1 governs which transitions shine and which states are metastable. Hydrogen-like ions scale as Z^2 in energy and 1/Z in radius.

**What you can now do:** compute any hydrogen transition energy and wavelength, name its series and region, check against series limits, apply selection rules, and scale results to hydrogen-like ions.

Forward link: Topic 5 asks where the electron actually is: radial probability, nodes, and most probable radius.
