# Topic 7 — Bohr's Limits and de Broglie's Matter Waves

Bohr's model worked beautifully for hydrogen and failed almost everywhere else. It could not predict spectra of helium, the simplest multi-electron atom. It gave no rule for line intensities, why some transitions are bright and others faint or absent. It could not explain chemical bonding. Its elliptical-orbit extensions patched some gaps and created others. A model that fits one atom by postulates is a clue, not a theory. The next clue came from symmetry: if waves behave as particles, perhaps particles behave as waves.

## Where Bohr fails, precisely

List failures as an engineer lists test results. Helium ground-state energy: measured −79.0 eV total for both electrons; naive Bohr-style estimates miss by several eV because electron-electron repulsion and indistinguishability are not handled. Intensities: Bohr says which frequencies may appear, not how strongly. Fine structure: hydrogen lines are close doublets, split by about 10^-4 eV, beyond the model. Zeeman splitting in magnetic fields: partially explained by extensions, not generally. Molecules: no bonding theory. Angular momentum: ground state predicted h/(2π), measured orbital angular momentum zero. Each failure points the same way. Orbits are the wrong picture. Levels are real; trajectories are not.

None of this erases Topic 6. Energies E_n = −13.6/n^2 eV remain correct to high accuracy, a0 remains the atomic length scale, and scaling laws remain useful estimates. Superseded models keep their valid domain. Newtonian gravity after Einstein is the same pattern.

## De Broglie's hypothesis

Louis de Broglie, in his 1924 thesis, proposed that a particle with momentum p has an associated wavelength

$$ λ = h/p $$

the same relation as the photon, p = h/λ, now applied to matter. For a slow particle, p = m v, so λ = h/(m v). The proposal was symmetry plus Bohr: if the electron in an orbit is a wave, the orbit circumference must contain a whole number of wavelengths, otherwise the wave interferes destructively with itself and cannot persist. Standing-wave condition: 2π r = n λ = n h/(m v). Rearranged: m v r = n h/(2π). Bohr's quantisation rule falls out of a wave fitting around a circle. That reinterpretation, quantisation as a standing-wave condition, is the conceptual bridge to full quantum mechanics, where bound states are standing waves in three dimensions.

Compute scales. An electron accelerated through 100 V has kinetic energy 100 eV, momentum p = sqrt(2 m_e K) = sqrt(2 × 9.11 × 10^-31 × 100 × 1.602 × 10^-19) = sqrt(2.92 × 10^-47) = 5.40 × 10^-24 kg m/s. Wavelength: 6.626 × 10^-34/5.40 × 10^-24 = 1.23 × 10^-10 m = 0.123 nm. That is atomic spacing scale. Electron diffraction from crystals should occur, exactly as X-ray diffraction does. A convenient formula: for electrons, λ(nm) = 1.227/sqrt(K in eV). At 54 eV, λ = 0.167 nm. At 10,000 eV, λ = 0.0123 nm.

A thrown stone: m = 0.10 kg, v = 10 m/s, p = 1.0 kg m/s, λ = 6.6 × 10^-34 m. No aperture, grating, or crystal has structure anywhere near that scale, so no diffraction is observable. Matter waves are universal in principle and negligible for macroscopic objects in practice. The dividing line is again h: tiny. Claims that macroscopic objects will show quantum interference under ordinary conditions must confront this number. Demonstrated interference reaches large molecules, thousands of atoms, under extreme isolation. It does not reach stones, people, or consumer products.

## Davisson and Germer

In 1927 Clinton Davisson and Lester Germer scattered electrons from a nickel crystal and found strong reflected intensity at specific angles, varying with electron energy as diffraction requires. For 54 eV electrons, λ = 0.167 nm, the diffraction peak matched Bragg's law with nickel plane spacing. G. P. Thomson independently obtained electron diffraction rings through thin foils. Matter waves were demonstrated within three years of the hypothesis. De Broglie received the Nobel Prize in 1929, unusually fast, because the prediction was sharp and the confirmation clean.

Electron diffraction is now routine technology. Transmission electron microscopes use electrons at 100 to 300 keV, wavelengths of a few picometres, to image atomic structure. Resolution is limited by lens aberrations and sample damage, not by wavelength alone; do not let a wavelength calculation oversell an instrument. Low-energy electron diffraction, LEED, probes surface structure in materials science. Neutron diffraction, with thermal neutrons λ near 0.18 nm, probes bulk structure and magnetism, because neutrons penetrate and interact weakly. Each probe is chosen by wavelength, interaction strength, and damage. De Broglie's formula is the selection chart.

Thermal particles have wavelengths too. A neutron at room temperature, kinetic energy about 0.025 eV, mass 1.675 × 10^-27 kg: p = sqrt(2 × 1.675 × 10^-27 × 0.025 × 1.602 × 10^-19) = sqrt(1.34 × 10^-47) = 3.66 × 10^-24 kg m/s. λ = 6.626 × 10^-34/3.66 × 10^-24 = 1.81 × 10^-10 m = 0.181 nm. Perfect for crystal diffraction, which is why research reactors and spallation sources moderate neutrons to thermal energies. Helium atoms, protons, and molecules all diffract when prepared suitably. The hypothesis generalised without exception so far.

> **Misconception:** "The electron wave is the electron smeared out like butter, charge spread over the orbit." Detection always finds a whole electron, full charge, at one place. The wave governs probabilities of detection, a point full quantum mechanics makes precise. Diffraction patterns build up one electron at a time, each landing as a point, the pattern emerging statistically. Smeared-charge pictures predict fractional detections that never occur.

## What the wave picture explains

Standing waves explain quantisation naturally: only certain wavelengths fit boundary conditions, so only certain energies occur. A guitar string is the honest analogy: fixed ends, discrete harmonics, frequencies set by length and tension. An atom is a three-dimensional version with Coulomb potential instead of string tension. Energy levels, nodes, and selection rules follow from wave mathematics, Schrödinger's equation, next node. Bohr's integers become mode numbers. The analogy has limits: strings displace in space, quantum waves are probability amplitudes, complex-valued. Use the analogy for discreteness, not for substance.

Uncertainty begins here qualitatively. A wave confined to a small region needs a spread of wavelengths, hence a spread of momenta. Confining an electron to atomic size, about 10^-10 m, forces momentum spread of order h/(2π × 10^-10) ≈ 10^-24 kg m/s, kinetic energy of order p^2/(2 m_e) ≈ 3 eV. Atoms do not collapse because confinement costs kinetic energy. That estimate, made precise as the uncertainty principle in the next node, replaces Bohr's non-radiation postulate with a mechanism. Stability is wave mechanics, not a rule against radiating.

## Worked examples

**Example 1 — electron microscope wavelength.** Electrons at 200 keV, relativistic. Momentum from E_total^2 = (p c)^2 + (m_e c^2)^2. Kinetic 200 keV, rest 511 keV, total 711 keV. p c = sqrt(711^2 − 511^2) keV = sqrt(505,521 − 261,121) = sqrt(244,400) = 494 keV. λ = h c/(p c) = 1240 eV nm/494,000 eV = 0.00251 nm = 2.51 pm. Non-relativistic formula would give 1.227/sqrt(200,000) = 0.00274 nm, about 9 percent high. At microscope energies, use relativity.

**Example 2 — proton against electron.** Proton and electron each have kinetic energy 100 eV. Wavelength ratio: λ proportional to 1/sqrt(m) at fixed K. m_p/m_e = 1836, sqrt = 42.8. Electron λ = 0.123 nm, proton λ = 0.123/42.8 = 0.00287 nm = 2.87 pm. Same energy, heavier particle, shorter wavelength. Same momentum would give same wavelength; state which is held fixed.

**Example 3 — standing wave in Bohr orbit.** n = 3 orbit: r = 9 a0 = 4.76 × 10^-10 m, circumference 2π r = 2.99 × 10^-9 m. Electron speed v = 2.19 × 10^6/3 = 7.30 × 10^5 m/s, momentum 6.65 × 10^-25 kg m/s, λ = 6.626 × 10^-34/6.65 × 10^-25 = 9.96 × 10^-10 m. Circumference divided by λ: 2.99 × 10^-9/9.96 × 10^-10 = 3.00. Three wavelengths fit. The condition is exact by construction; its value is conceptual, pointing to waves.

## Calculation exercises

1. Compute de Broglie wavelength of an electron at 10 eV, 1000 eV, and 50 keV, non-relativistically, then note where relativity matters.
2. A neutron has λ = 0.10 nm. Find its momentum, speed, and kinetic energy in eV.
3. A helium atom, mass 6.64 × 10^-27 kg, moves at 1000 m/s. Find λ. Compare with crystal spacing 0.3 nm.
4. Baseball: m = 0.145 kg, v = 40 m/s. Find λ and state what grating spacing would diffract it, and why none exists.
5. Electron diffraction: 150 eV electrons, crystal plane spacing d = 0.20 nm. Using Bragg condition 2 d sin θ = λ for first order, estimate θ.
6. What accelerating voltage gives electrons λ = 0.050 nm? Use λ(nm) = 1.227/sqrt(V).
7. A molecule of mass 1000 atomic mass units, 1 u = 1.66 × 10^-27 kg, moves at 100 m/s. Find λ. Large-molecule interference experiments work near this scale; comment.
8. Estimate confinement kinetic energy for an electron localised to 0.10 nm, using p ≈ h/(2π Δx). Compare with hydrogen binding, 13.6 eV.

## Essay prompts

1. Bohr's model failed on helium, intensities, and angular momentum. Why did physicists keep its energy levels while discarding its orbits?
2. De Broglie's hypothesis was symmetry reasoning. What made it science rather than analogy? Include the Davisson–Germer test.
3. "Everything is waves" is a slogan. Use wavelength numbers for electrons, neutrons, molecules, and stones to state the precise, defensible version.

## Solutions

1. λ = 1.227/sqrt(K): 10 eV, 0.388 nm. 1000 eV, 0.0388 nm. 50 keV, 0.00549 nm non-relativistically; relativistic value about 0.00536 nm, correction near 2.4 percent. Above roughly 10 keV, include relativity for precision.
2. p = h/λ = 6.626 × 10^-34/1.0 × 10^-10 = 6.63 × 10^-24 kg m/s. v = p/m_n = 6.63 × 10^-24/1.675 × 10^-27 = 3960 m/s. K = p^2/(2 m_n) = 1.31 × 10^-20 J = 0.082 eV.
3. p = 6.64 × 10^-27 × 1000 = 6.64 × 10^-24 kg m/s. λ = 9.98 × 10^-11 m ≈ 0.10 nm, smaller than 0.3 nm spacing, so diffraction is feasible. Helium atom scattering from surfaces is a real technique.
4. p = 5.80 kg m/s. λ = 1.14 × 10^-34 m. Grating spacing would need to be near that scale, 24 orders below atomic spacing. No material structure exists there; diffraction is unobservable in principle with matter gratings.
5. λ = 1.227/sqrt(150) = 0.100 nm. sin θ = λ/(2 d) = 0.100/0.40 = 0.25, θ ≈ 14.5°. Reasonable diffraction geometry.
6. sqrt(V) = 1.227/0.050 = 24.54, V = 602 V. Modest voltage, atomic-scale wavelength. That is why electron diffraction is accessible equipment.
7. m = 1.66 × 10^-24 kg. p = 1.66 × 10^-22 kg m/s. λ = 4.0 × 10^-12 m = 4.0 pm. Tiny against molecular size, yet interference is demonstrated with careful gratings and isolation, because phase coherence, not wavelength alone, is the requirement. Decoherence from collisions and thermal radiation is the practical enemy.
8. p ≈ 1.055 × 10^-34/1.0 × 10^-10 = 1.06 × 10^-24 kg m/s. K = p^2/(2 m_e) = 6.1 × 10^-19 J = 3.8 eV. Same order as atomic binding. Confinement energy prevents collapse to the nucleus, where Δx smaller would cost far more.

## Summary

Bohr's model fails for multi-electron atoms, intensities, fine structure, and ground-state angular momentum, while its energies and size scale survive. De Broglie proposed λ = h/p for matter, turning Bohr quantisation into a standing-wave condition. Davisson–Germer and Thomson confirmed electron diffraction in 1927. Electron, neutron, and atom diffraction are now standard probes. Macroscopic wavelengths are absurdly small, which is why stones do not diffract.

**What you can now do:** compute matter wavelengths across particles and energies, choose diffraction probes by scale, and explain quantisation as standing waves without smeared-charge errors.

Forward link: Topic 8 synthesises wave-particle duality, states what the old quantum theory established, and marks exactly what full quantum mechanics must still supply.
