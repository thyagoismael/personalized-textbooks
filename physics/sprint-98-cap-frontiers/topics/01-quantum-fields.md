# Topic 1 — Quantum Fields: Particles as Excitations

Quantum mechanics describes a fixed number of particles moving in space. Relativistic physics breaks that picture. Collide two particles hard enough and more particles come out than went in; a photon near a nucleus can become an electron–positron pair, and the pair can annihilate back into photons. Particle number is not conserved, identity is not permanent, and the vacuum — the state with no particles at all — still has structure. Quantum field theory (QFT) is the framework built for this regime. It is not a speculative frontier idea: it is the established language of particle physics, condensed matter, and much of modern optics, tested to extraordinary precision. The frontiers in this sprint begin where QFT, general relativity, and cosmology fail to fit together.

## Why fields, not particles

A classical field assigns a value to every point in space and time: temperature in a room, pressure in air, the electric and magnetic fields of electromagnetism. A quantum field promotes that value to an operator — an object whose measurements obey quantum rules, with uncertainty relations between conjugate quantities, much as position and momentum do for a particle. The electron field, the photon field (the quantized electromagnetic field), and the quark fields are the basic objects. What is called a particle is a quantized excitation of a field, the way a phonon is a quantized excitation of vibrations in a crystal, or a single ripple mode in a pond is one quantum of a wave pattern spread over the whole surface.

This reversal — fields fundamental, particles derived — solves several problems at once. Creation and annihilation are natural: an interaction can add or remove excitations. Identical particles are automatically identical, because two electrons are two excitations of one electron field, not two separately manufactured objects that happen to match. Relativity is built in, because the field equations treat space and time on the same footing and every excitation obeys the relativistic energy–momentum relation.

$$ E² = p²c² + m²c⁴ $$

Here E is energy, p is momentum magnitude, m is the particle mass, and c is the speed of light. A massless excitation such as a photon has E = pc. A particle at rest has E = mc².

## Modes, oscillators, and quanta

The cleanest route into QFT is to decompose a field into modes, each mode being a standing or travelling wave with a definite wavelength and frequency ω. Quantizing one mode gives exactly the quantum harmonic oscillator: energy levels spaced by ħω, with ħ the reduced Planck constant, ħ ≈ 1.055 × 10⁻³⁴ J·s. The lowest level is not zero but (1/2)ħω, the zero-point energy. Raising the mode by one level adds one quantum of energy ħω and, in particle language, creates one particle with that momentum. Lowering it destroys one.

A free field — one with no interactions — is therefore an infinite collection of independent oscillators, one per mode. Interactions couple the modes and allow energy to move between fields: an excited electron field can shed a quantum into the photon field, which is photon emission. Everything in particle physics is, in this language, bookkeeping of excitations moving between coupled fields, constrained by conservation of energy, momentum, angular momentum, and charges.

The characteristic length associated with a particle of mass m is its reduced Compton wavelength, ħ/(mc). For the electron this is 386 fm (1 fm = 10⁻¹⁵ m); for the proton, 0.21 fm. Probing structure below the Compton wavelength of a particle requires energies at which creating new particles becomes possible, which is one reason the single-particle picture fails there.

## Spin, statistics, and antiparticles

Fields come in types fixed by spin. Scalar fields describe spin-0 particles such as the Higgs boson. Spinor fields describe spin-1/2 particles: electrons, quarks, neutrinos. Vector fields describe spin-1 particles: the photon, the W and Z bosons, and gluons. A deep result, the spin–statistics theorem, states that integer-spin particles are bosons, which can share a quantum state without limit, while half-integer-spin particles are fermions, which obey the Pauli exclusion principle and cannot share a complete state. Chemistry, the stability of matter, lasers, and superconductivity all rest on this distinction.

Relativistic quantum fields also predict antiparticles. Every charged particle has a counterpart with the same mass and spin but opposite charges: positron for electron, antiproton for proton. This is an established experimental fact, first confirmed for the positron in 1932. When particle and antiparticle meet, they can annihilate, converting their rest energy into other excitations, typically photons. An electron and positron annihilating at rest produce two photons of 511 keV each, back to back, conserving momentum — a process used daily in positron emission tomography.

## Locality and causality

QFT is a local theory: interactions happen at points in spacetime, where fields meet. A consequence is microcausality — measurements at spacelike separation, too far apart for light to connect them in the available time, cannot influence each other. Entanglement correlations exist, but no controllable signal travels faster than light. This is not an added rule; it follows from the field structure and the spin–statistics connection. Any future theory that replaces QFT must reproduce this success in the regime already tested.

> **Misconception:** A quantum field is a material medium filling space, like an ether, and particles are lumps in it. The field is not made of anything more basic within the theory, and its vacuum state is Lorentz invariant: every inertial observer agrees on it, so it defines no preferred rest frame and no detectable wind. A second error is that virtual particles are real particles briefly borrowing energy in violation of conservation laws. Virtual particles are internal lines in calculations — terms in a mathematical expansion — not observed objects, and energy–momentum is conserved exactly in the full process. Treating the bookkeeping metaphor as literal ontology produces most popular confusion about the vacuum.

## What is established, what is not

Established: the field description, antiparticles, spin–statistics, particle creation and annihilation, and quantitative predictions tested across many orders of magnitude in energy. Not established: whether fields are truly fundamental or emergent from something deeper at very short distances; whether spacetime itself is a field-like object or something else. Those questions belong to quantum gravity, later in this sprint. The honest summary is that QFT is the most successful framework in physics and simultaneously, by its own internal signals, an approximation valid below some energy scale.

## Worked examples

**Example 1 — Photon energy and wavelength.** A photon of wavelength 500 nm has energy E = hc/λ. Using hc ≈ 1240 eV·nm, E ≈ 1240/500 = 2.48 eV. In field language, this is one quantum of a mode with that wavelength. A beam of power 1 mW at this wavelength carries 10⁻³ J/s divided by 2.48 eV × 1.602 × 10⁻¹⁹ J/eV ≈ 3.97 × 10⁻¹⁹ J per photon, giving about 2.5 × 10¹⁵ photons per second. Classical brightness is enormous occupation number of a mode.

**Example 2 — Pair creation threshold.** Creating an electron–positron pair requires at least 2mₑc² = 2 × 0.511 MeV = 1.022 MeV of available energy, plus a nearby nucleus or another photon to conserve momentum. A single photon in empty space cannot convert into a pair, however energetic, because energy and momentum cannot both be conserved: the pair has a rest frame, the photon does not. Thresholds like this are exact consequences of the field kinematics.

**Example 3 — Compton wavelength and localization.** Confining an electron to a region of size Δx ≈ 386 fm, its reduced Compton wavelength, implies momentum uncertainty of order ħ/Δx ≈ mₑc, hence energy uncertainty of order mₑc² = 511 keV — comparable to the pair-creation threshold. Localizing more tightly makes the particle number itself uncertain. This estimate shows why single-particle quantum mechanics must give way to fields at such scales.

## Exercises

1. A photon has wavelength 0.10 nm (an X-ray). Compute its energy in eV and keV using hc ≈ 1240 eV·nm.
2. An electron and positron annihilate in flight, each with total energy 2.0 MeV, moving oppositely. Two photons emerge. Find each photon energy and explain the geometry.
3. Compute the reduced Compton wavelength ħ/(mc) for a muon (mass 105.7 MeV/c²) using ħc ≈ 197.3 MeV·fm. Compare with the electron value of 386 fm.
4. A mode of frequency 5.0 × 10¹⁴ Hz is in its ground state. Compute its zero-point energy in eV. How does it compare with thermal energy kT at 300 K, where kT ≈ 0.0259 eV?
5. State whether each is a boson or fermion and give the spin: photon, electron, Higgs boson, proton, helium-4 nucleus (two protons, two neutrons). Explain the last case.
6. A particle of mass 1.0 GeV/c² is produced at rest and decays into two photons. Find the photon energies. What changes if the particle instead decays into an electron and positron?

### Solutions

1. λ = 0.10 nm, so E ≈ 1240/0.10 = 12,400 eV = 12.4 keV.
2. Total energy is 4.0 MeV and total momentum is zero, so the photons share energy equally: 2.0 MeV each, emitted in opposite directions to conserve momentum. Any axis is allowed; the pair is back to back.
3. ħ/(mc) = ħc/(mc²) = 197.3/105.7 ≈ 1.87 fm, about 207 times smaller than the electron value, reflecting the mass ratio 105.7/0.511 ≈ 207.
4. Zero-point energy is (1/2)ħω = (1/2)hf. With h ≈ 4.136 × 10⁻¹⁵ eV·s, hf ≈ 4.136 × 10⁻¹⁵ × 5.0 × 10¹⁴ ≈ 2.07 eV, so the zero-point energy is about 1.03 eV, roughly 40 times kT at room temperature. Optical modes are therefore essentially unexcited thermally; thermal light at 300 K peaks in the infrared.
5. Photon: boson, spin 1. Electron: fermion, spin 1/2. Higgs: boson, spin 0. Proton: fermion, spin 1/2. Helium-4 nucleus contains four spin-1/2 constituents, total spin integer (0 in the ground state), so it is a boson — the basis of superfluidity in liquid helium-4.
6. Each photon takes half the rest energy: 0.50 GeV, back to back. For electron–positron, each gets total energy 0.50 GeV, of which 0.511 MeV is rest energy and the rest kinetic; they also emerge back to back if the parent is at rest.

## Essay prompts

1. "Particles are excitations of fields, not the other way round." Explain what this reversal explains — identical particles, creation and annihilation, antiparticles — and what it leaves unexplained.
2. QFT is simultaneously the most precisely tested framework in physics and known to be an approximation. Explain both halves, identifying the internal signals that mark its limits.
