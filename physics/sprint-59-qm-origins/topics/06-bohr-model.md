# Topic 6 — The Bohr Model of Hydrogen

Niels Bohr, 1913, kept Rutherford's nucleus and the orbiting electron, then added rules classical physics forbade. Electrons occupy only certain orbits. In those orbits they do not radiate. Radiation appears only when an electron jumps between orbits, carrying the energy difference as one photon. The rules were postulates, not derivations. Their justification was numerical: they predicted hydrogen's spectrum, its size, and its ionisation energy from constants measured elsewhere.

## Bohr's postulates

First, the electron moves in a circular orbit under Coulomb attraction to the nucleus, treated with Newtonian mechanics. Second, only orbits with angular momentum

$$ m_e v r = n h/(2π),   n = 1, 2, 3, ... $$

are allowed. The quantity h/(2π) = 1.055 × 10^-34 J s appears so often it gets its own symbol in most texts; here it is written out to keep glyphs safe. Third, an electron in an allowed orbit does not radiate, despite accelerating. Fourth, emission or absorption of a photon accompanies a jump between orbits, with h f = |E_initial − E_final|.

Postulate three flatly contradicts classical electrodynamics. Bohr knew it. The model is a hybrid: classical orbits, quantum selection rule. Judge it as engineers judge a model: by predictions within its domain, and by knowing where it breaks, Topic 7.

## Deriving radius and energy

Coulomb attraction supplies centripetal force. For hydrogen, nucleus charge +e, electron charge −e:

$$ m_e v^2/r = (1/(4π ε0)) e^2/r^2 $$

with 1/(4π ε0) = 8.99 × 10^9 N m^2/C^2. Combine with m_e v r = n h/(2π). Eliminate v. From the quantisation rule, v = n h/(2π m_e r). Substituting and solving for r:

$$ r_n = n^2 × (ε0 h^2/(π m_e e^2)) = n^2 a0 $$

where a0 = 5.29 × 10^-11 m is the **Bohr radius**. Check the scale: atomic size near 10^-10 m, as measured from gas kinetics and crystal spacing. The n = 1 orbit radius is 0.0529 nm. Allowed radii grow as n^2: n = 2 at 0.212 nm, n = 10 at 5.29 nm. Highly excited **Rydberg atoms** with n near 100 have radii near 0.53 micrometres, enormous for atoms, and are made and studied in laboratories today. Demonstrated, not speculation.

Energy: kinetic plus potential. For a circular Coulomb orbit, kinetic energy is half the magnitude of potential energy, a virial result. Total E = −(1/2)(1/(4π ε0)) e^2/r. Substituting r_n:

$$ E_n = −13.6 eV/n^2 $$

Compute the constant to see it is not fitted: (1/2) × 8.99 × 10^9 × (1.602 × 10^-19)^2 / 5.29 × 10^-11 = (1/2) × 8.99 × 10^9 × 2.566 × 10^-38 / 5.29 × 10^-11 = 2.18 × 10^-18 J. Divide by 1.602 × 10^-19: 13.6 eV. Every input, e, m_e, h, ε0, came from other experiments. Output: hydrogen levels, Rydberg constant, atomic size. That is why the model convinced people despite its ad hoc rules.

Electron speed in n = 1: v = h/(2π m_e a0) = 6.626 × 10^-34/(2π × 9.11 × 10^-31 × 5.29 × 10^-11) = 2.19 × 10^6 m/s, about c/137. The ratio v/c = 1/137 is the **fine-structure constant** α ≈ 1/137.04, a dimensionless number governing electromagnetic coupling strength. Non-relativistic mechanics is a good approximation here, with corrections of order α^2, about 5 × 10^-5 relative, which precision spectroscopy detects as fine structure.

## Predictions beyond hydrogen

For a hydrogen-like ion, one electron around nucleus charge Z e, such as He+ with Z = 2 or Li2+ with Z = 3, the derivation scales: r_n = n^2 a0/Z, E_n = −13.6 Z^2/n^2 eV. He+ ground energy: −54.4 eV. Its spectral lines, once attributed to a mysterious form of hydrogen in stars, matched Bohr's prediction including the small correction for nuclear mass. That episode, the Pickering lines, was a strong confirmation: the model explained lines it was not built to fit.

Reduced mass refines R_H slightly between hydrogen and deuterium, shifting lines by about 0.03 percent. Urey discovered deuterium in 1931 partly through those shifted Balmer lines. A model that predicts isotope shifts from nuclear mass is doing real work.

The **correspondence principle**, Bohr's guide, states that quantum predictions must merge into classical ones at large quantum numbers. Check it: orbital frequency for large n, and photon frequency for a jump n to n − 1, should nearly agree, since classically the radiating electron's orbital frequency sets the radiation frequency. Compute at n = 100: E_100 = −0.00136 eV, E_99 = −13.6/9801 = −0.001388 eV, difference 2.8 × 10^-5 eV, photon frequency E/h = 2.8 × 10^-5 × 1.602 × 10^-19/6.626 × 10^-34 ≈ 6.8 × 10^9 Hz. Orbital frequency: v/(2π r), with r = 100^2 a0 = 5.29 × 10^-7 m and v = 2.19 × 10^6/100 = 2.19 × 10^4 m/s, gives f = 2.19 × 10^4/(2π × 5.29 × 10^-7) = 6.6 × 10^9 Hz. Close, improving with n. Classical behaviour emerges as a limit, not a rival. Any future theory must pass this test, and full quantum mechanics does.

> **Misconception:** "Electrons orbit like planets, and Bohr proved it." Bohr assumed orbits and got energies right. Full quantum mechanics keeps the energy levels, approximately, and discards the orbit picture: the ground state has zero orbital angular momentum, not h/(2π), and no trajectory. Use Bohr for energies, sizes, and scaling. Do not use it for where the electron is at an instant. A model can be predictively excellent and pictorially wrong. Engineering is full of such models; knowing the domain is the skill.

## Worked examples

**Example 1 — He+ lines.** Find wavelength for He+ transition n = 4 to n = 2. E = 13.6 × Z^2 × (1/4 − 1/16) = 13.6 × 4 × 0.1875 = 10.2 eV. λ = 1240/10.2 = 122 nm. Note it coincides near hydrogen Lyman-alpha, because Z^2/n^2 scaling maps levels onto each other. Small mass corrections separate them in practice, which is how the Pickering lines were identified.

**Example 2 — Rydberg atom.** Hydrogen at n = 50: radius 2500 × 5.29 × 10^-11 = 1.32 × 10^-7 m = 132 nm. Energy −13.6/2500 = −0.00544 eV. Binding is weaker than k_B T at room temperature, 0.026 eV, so such atoms need cold, shielded environments. Laboratories make them with lasers in vacuum. Size and fragility both follow from n^2 and 1/n^2 scaling.

**Example 3 — jump frequency against orbit.** n = 2 to n = 1 photon: 10.2 eV, f = 10.2 × 1.602 × 10^-19/6.626 × 10^-34 = 2.47 × 10^15 Hz. Orbital frequency at n = 2: v = 1.09 × 10^6 m/s, r = 2.12 × 10^-10 m, f_orb = v/(2π r) = 8.2 × 10^14 Hz. Photon frequency is three times orbital. At small n, no classical correspondence, as expected. The principle is a large-n limit.

## Calculation exercises

1. Compute r and E for hydrogen n = 1, 2, 3, 10. Tabulate.
2. Find electron speed in hydrogen n = 1, 2, 5, using v proportional to 1/n. Express n = 1 speed as a fraction of c.
3. Li2+, Z = 3: ground-state energy and radius. Wavelength of its 2 to 1 transition.
4. How much energy, in eV and joules, ionises hydrogen from n = 2? What photon wavelength is the threshold?
5. A hydrogen atom in n = 4 emits a photon falling to n = 1, then the n = 1 atom absorbs a photon reaching n = 3. Find both photon wavelengths.
6. Estimate angular momentum in n = 1 in units of h/(2π) and in J s. Compare with action of a 1 kg mass at 1 m/s on a 1 m radius circle.
7. For n = 200 Rydberg hydrogen, find radius and binding energy. Compare binding with k_B T at 300 K and at 4 K.
8. Using E_n formula, derive R_H numerically: R_H = 13.6 eV/(h c). Compute in m^-1 and compare with 1.097 × 10^7.

## Essay prompts

1. Bohr's postulates contradict classical electrodynamics, yet the model was accepted. What evidence justified acceptance, and what would have falsified it?
2. State the correspondence principle and verify it in one more case of your choosing, with numbers.
3. The Bohr picture is wrong about trajectories but right about energies. Give an engineering analogy where a model is used the same way, with its domain stated.

## Solutions

1. r: 0.0529, 0.212, 0.476, 5.29 nm. E: −13.6, −3.40, −1.51, −0.136 eV.
2. v1 = 2.19 × 10^6 m/s = c/137. v2 = 1.09 × 10^6 m/s. v5 = 4.38 × 10^5 m/s.
3. E1 = −13.6 × 9 = −122.4 eV. r1 = a0/3 = 1.76 × 10^-11 m. Transition 2 to 1: E = 122.4 × (1 − 1/4) = 91.8 eV. λ = 1240/91.8 = 13.5 nm, extreme ultraviolet.
4. 3.40 eV = 5.45 × 10^-19 J. λ = 1240/3.40 = 365 nm, Balmer limit.
5. 4 to 1: E = 13.6 × (1 − 1/16) = 12.75 eV, λ = 97.3 nm. 1 to 3 absorption: 12.09 eV, λ = 102.6 nm.
6. Angular momentum = h/(2π) = 1.055 × 10^-34 J s. Macroscopic: m v r = 1 × 1 × 1 = 1 J s, about 10^34 times larger. Quantisation steps are invisible there.
7. r = 40,000 × 5.29 × 10^-11 = 2.12 × 10^-6 m, about 2 micrometres. Binding: 13.6/40,000 = 3.4 × 10^-4 eV. k_B T at 300 K is 0.026 eV, 76 times larger. At 4 K, k_B T = 3.4 × 10^-4 eV, comparable. Cryogenics required.
8. 13.6 eV = 2.179 × 10^-18 J. h c = 6.626 × 10^-34 × 3.00 × 10^8 = 1.988 × 10^-25 J m. Ratio: 1.096 × 10^7 m^-1, matching R_H within rounding.

## Summary

Bohr quantised angular momentum, m_e v r = n h/(2π), forbade radiation in allowed orbits, and put photon energy equal to level differences. Derivation gives r_n = n^2 a0, a0 = 5.29 × 10^-11 m, and E_n = −13.6 Z^2/n^2 eV for hydrogen-like ions. Predictions matched spectra, sizes, Pickering lines, and isotope shifts. Correspondence with classical frequencies emerges at large n.

**What you can now do:** derive Bohr radii and energies, scale to hydrogen-like ions and Rydberg atoms, and state the model's postulates and domain without pictorial overclaim.

Forward link: Topic 7 examines where Bohr fails, and how de Broglie reinterpreted the quantisation rule as a wave condition.
