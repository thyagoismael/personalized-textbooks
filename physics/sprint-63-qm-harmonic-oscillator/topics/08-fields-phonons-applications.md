# Topic 8 — Oscillators Everywhere: Photons, Phonons, and Devices

A fibre-optic link carrying data between two towns sends pulses of light. Each pulse is a field mode occupied by enormous numbers of photons, each photon one quantum h f of an oscillator ladder. A silicon chip heating under load stores energy in crystal vibrations, phonons, same ladder. A superconducting quantum computer's qubit is an oscillator made slightly anharmonic on purpose. This final topic collects the applications: fields, solids, and engineered oscillators.

## Electromagnetic modes as oscillators

An electromagnetic field in a cavity, or a travelling wave mode, has energy split between electric and magnetic parts, trading back and forth at frequency f, exactly as kinetic and potential energy trade in a spring. Quantising each mode gives the ladder E_n = (n + 1/2) h f. The quantum of excitation, added by a†, removed by a, is the **photon**. A mode with n photons is not n particles rattling in a box; it is one oscillator excited n steps. Photon language is ladder language.

This resolves old puzzles. Blackbody radiation: cavity modes at frequency f have mean occupation ⟨n⟩ = 1/(exp(h f/(k_B T)) − 1), Planck distribution from Topic 2, giving the observed spectrum and cutting off the classical ultraviolet catastrophe. Laser light: one mode driven into a coherent state, Topic 6, Poisson statistics, stable phase. Single-photon sources: prepare n = 1 exactly, for quantum communication. Thermal light from a hot filament: modes occupied according to Planck distribution, fluctuating more than coherent light. Same oscillator, different states, different technologies.

Zero-point energy of field modes, (1/2) h f each, summed over all modes, diverges. Physics uses differences: Casimir force, Topic 3; spontaneous emission, which can be viewed as vacuum fluctuations stimulating decay; and the Lamb shift in hydrogen spectra, measured to high precision and confirming quantum electrodynamics. The vacuum is the ground state of infinitely many oscillators, quiet but not nothing.

## Phonons and heat capacity of solids

Atoms in a crystal vibrate in collective normal modes, like molecular modes extended over the whole solid. Each mode is an oscillator; its quantum is a **phonon**. Sound is low-frequency phonons in coherent superposition; heat is phonons in thermal occupation. Einstein's 1907 model took all modes at one frequency f_E. Heat capacity per mole then follows from mean oscillator energy:

$$ C = 3R (T_E/T)² exp(T_E/T)/(exp(T_E/T) − 1)² $$

where R = 8.314 J/(mol·K) and T_E = h f_E/k_B is the **Einstein temperature**. At high T, C approaches 3R ≈ 24.9 J/(mol·K), the classical Dulong-Petit value, because every mode is classical, ⟨E⟩ = k_B T per mode. At low T, C falls exponentially as modes freeze out. Real solids have a spectrum of frequencies, Debye model, giving C proportional to T³ at low temperature, but Einstein's version already explained why diamond, stiff bonds, high f_E, T_E above 1,000 K, has low heat capacity at room temperature while lead, soft and heavy, is fully classical. One oscillator ladder, summed, becomes thermodynamics.

Thermal conduction, thermal expansion, and electrical resistance in metals all involve phonons scattering electrons or each other. Engineering thermal design of electronics is, microscopically, phonon management, even when done with classical heat equations.

## Engineered oscillators

**Trapped ions.** An ion in radio-frequency or optical traps oscillates at f near 1 MHz, Topic 2. Laser cooling reaches n near 0; pulses add or remove single quanta; motion couples to internal electronic states for quantum gates. Motional ground-state cooling is routine in the best laboratories.

**Superconducting qubits.** A Josephson junction with a capacitor forms an oscillator at f near 5 GHz, h f ≈ 2.1 × 10⁻⁵ eV, T* = h f/k_B ≈ 0.24 K. Operation at 0.01 K keeps thermal occupation negligible. The junction makes the potential slightly anharmonic, level spacing shrinking by about 200 MHz per step, so the lowest two levels form an addressable qubit distinct from higher levels. Pure harmonic would be useless as a qubit: all transitions at one frequency, impossible to isolate two levels. Controlled anharmonicity, Topic 7's correction, is the design feature.

**Optomechanics.** Mirrors and membranes coupled to light: radiation pressure moves the mechanical oscillator, position shifts cavity frequency. Cooling mechanical modes to n below 1 was achieved in 2010s experiments with membranes and nanobeams at MHz frequencies, T* near 5 × 10⁻⁵ K, reached by laser cooling rather than refrigeration alone. Sensors approaching quantum limits, including gravitational-wave detectors with 40 kg mirrors, manage oscillator quantum noise as an engineering budget item.

**Atomic clocks and frequency standards.** Oscillator frequency stability sets timekeeping. Quartz crystal oscillators, mechanical modes at MHz, run watches and radios. Atomic transitions, effectively oscillators at 10¹⁰ to 10¹⁵ Hz, run national time standards. Higher f, finer division of time, until quantum projection noise limits.

## The pattern to keep

Every application reduces to three questions. What is f, hence step h f and temperature scale T* = h f/k_B? What is occupation n, thermal, coherent, or prepared? How harmonic is it, where does anharmonicity enter? Answer those and behaviour follows: frozen or classical, noisy or quiet, addressable or not. That is the transferable skill of this sprint, from HCl bonds to qubits.

> **Misconception:** "Photons and phonons are tiny balls, and oscillator language is just an analogy." Wrong direction. The oscillator ladder is the fundamental description; particle language is shorthand for excitations of modes. Interference, stimulated emission factor n + 1, and Poisson statistics all follow from ladder algebra, not from billiard balls.

## Worked examples

**Example 1 — thermal photons.** A microwave mode at f = 5.0 GHz at T = 300 K: h f/k_B ≈ 0.24 K, ⟨n⟩ ≈ k_B T/(h f) ≈ 1,250. Enormous thermal occupation, classical noise. At T = 0.010 K, ⟨n⟩ ≈ exp(−24) ≈ 4 × 10⁻¹¹. Same mode, quantum regime. This is why superconducting quantum computers live in dilution refrigerators.

**Example 2 — Einstein heat capacity.** Diamond, T_E ≈ 1,320 K, at T = 300 K: ratio 4.4. C = 3R × (4.4)² × exp(4.4)/(exp(4.4) − 1)². exp(4.4) ≈ 81.3. Factor: 19.4 × 81.3/6,450 ≈ 0.244. C ≈ 6.1 J/(mol·K), near observed 6.1. Lead, T_E near 105 K, ratio 0.35, factor near 0.99, C ≈ 24.7 J/(mol·K), classical. Stiffness decides.

**Example 3 — photon flux.** A 1.0 mW laser at 633 nm, f = 4.74 × 10¹⁴ Hz, photon energy 3.14 × 10⁻¹⁹ J. Photons per second: 10⁻³/3.14 × 10⁻¹⁹ ≈ 3.2 × 10¹⁵. Shot noise in one second, relative: 1/√(3.2 × 10¹⁵) ≈ 1.8 × 10⁻⁸. Classical intensity measurement is that quiet; quantum optics works at far lower flux where counting statistics dominate.

## Calculation exercises

1. A cavity mode at f = 1.0 × 10¹⁴ Hz. Find photon energy in eV and T*. Occupation at 300 K?
2. Microwave mode f = 10 GHz. Find T*. At what T is ⟨n⟩ = 0.01?
3. Einstein solid T_E = 300 K. Compute C/(3R) at T = 300 K and T = 100 K.
4. A qubit has f = 4.5 GHz, anharmonicity 220 MHz. Give transition frequencies 0→1 and 1→2. Why does the difference matter?
5. Mechanical oscillator f = 1.0 MHz cooled to ⟨n⟩ = 0.5. Effective temperature from ⟨n⟩ formula? Compare with T*.
6. Laser power 5.0 mW at 532 nm. Photons per second? Energy per photon in eV?
7. A phonon mode at 1.0 × 10¹³ Hz in silicon at 300 K: ⟨n⟩? At 30 K?
8. Quartz oscillator f = 32,768 Hz, energy 1.0 × 10⁻⁹ J. Estimate n. Why is quantum behaviour irrelevant?

## Essay prompts

1. One ladder describes photons, phonons, molecular vibration, and qubits. For each, state what a† physically does and what limits harmonic behaviour. What prediction transfers across all four?
2. Diamond and lead have very different room-temperature heat capacities per mole. Explain from mode frequencies and freeze-out, and predict behaviour of both at 10 K.
3. A pure harmonic oscillator cannot be a qubit, but a slightly anharmonic one can. Explain, using level spacing and addressability, and connect to molecular overtones.

## Solutions

1. h f = 6.63 × 10⁻²⁰ J ≈ 0.414 eV. T* = h f/k_B ≈ 4,800 K. At 300 K, ⟨n⟩ ≈ exp(−16) ≈ 1.1 × 10⁻⁷. Optical modes are thermally empty; light at room temperature is not thermal in origin unless the source is hot.
2. T* = h f/k_B = 6.626 × 10⁻²⁴/1.381 × 10⁻²³ ≈ 0.48 K. ⟨n⟩ = 0.01 requires exp(T*/T) ≈ 101, T*/T ≈ 4.62, T ≈ 0.10 K.
3. At T = 300 K, ratio 1: factor = e/(e − 1)² ≈ 2.718/2.952 ≈ 0.921. C ≈ 0.92 × 3R. At 100 K, ratio 3: 9 × exp(3)/(exp(3) − 1)² = 9 × 20.1/364 ≈ 0.497. Half classical.
4. 0→1 at 4.50 GHz; 1→2 at 4.50 − 0.22 = 4.28 GHz. A drive at 4.50 GHz addresses only the qubit transition, not leakage to level 2, provided pulse bandwidth is narrower than 220 MHz. Anharmonicity creates addressability.
5. ⟨n⟩ = 0.5 gives exp(T*/T) = 3, T = T*/ln 3. T* = h f/k_B ≈ 4.8 × 10⁻⁵ K. T ≈ 4.4 × 10⁻⁵ K effective. Laser cooling, not a refrigerator at that temperature, achieves it for the mode.
6. Photon energy h c/λ = 6.626 × 10⁻³⁴ × 3.00 × 10⁸/5.32 × 10⁻⁷ ≈ 3.74 × 10⁻¹⁹ J ≈ 2.33 eV. Flux: 5.0 × 10⁻³/3.74 × 10⁻¹⁹ ≈ 1.3 × 10¹⁶ photons/s.
7. T* = h f/k_B ≈ 480 K. At 300 K, ⟨n⟩ = 1/(exp(1.6) − 1) ≈ 0.25. At 30 K, ratio 16, ⟨n⟩ ≈ 1.1 × 10⁻⁷, frozen.
8. h f ≈ 2.17 × 10⁻²⁹ J. n ≈ 10⁻⁹/2.17 × 10⁻²⁹ ≈ 4.6 × 10¹⁹. Steps are one part in 10¹⁹ of energy; thermal occupation at 300 K is k_B T/(h f) ≈ 1.9 × 10⁸, so noise is thermal and classical, not quantum-counting.

## Summary

Field modes quantise into photons, crystal modes into phonons, each an oscillator ladder with step h f. Planck occupation explains blackbody radiation and heat-capacity freeze-out. Engineered oscillators, trapped ions, superconducting qubits, optomechanical membranes, quartz and atomic clocks, are designed by choosing f, occupation, and anharmonicity. Three questions, f, n, and harmonicity, organise every application in this sprint.

**What you can now do:** compute T* and thermal occupation for any mode, estimate Einstein heat capacity, and assess whether a device operates in classical, thermal, or quantum regime.

Forward link: the evaluation tests the whole ladder, classical to fields. Later sprints on atoms and quantum optics assume this algebra without re-deriving it.
