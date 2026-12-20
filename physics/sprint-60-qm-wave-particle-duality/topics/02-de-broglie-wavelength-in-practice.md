# Topic 2 — The de Broglie Wavelength in Practice

An old television cathode-ray tube accelerated electrons through about 20,000 V and steered them with magnetic coils. Those same electrons, at that voltage, have a wavelength near 9 pm, about fifty times smaller than an atom. That is why electron microscopes, which are cathode-ray tubes with lenses and a specimen, can resolve structures no light microscope can reach. The design variable is voltage, and the formula connecting voltage to wavelength is the most used equation in this sprint.

## Electrons accelerated through a voltage

An electron starting from rest and falling through a potential difference V gains kinetic energy eV, where e = 1.602 × 10⁻¹⁹ C. Non-relativistically, (1/2) m v² = eV and p = m v = √(2 m e V). Substituting into λ = h/p:

$$ λ = h / √(2 m e V) ≈ 1.227 / √V  nm, with V in volts $$

Memorise the constant 1.227 and the square root. At V = 100 V, λ = 0.123 nm. At V = 54 V, the Davisson-Germer voltage, λ = 0.167 nm. At V = 10,000 V, λ = 12.3 pm. Quadrupling the voltage halves the wavelength. To halve λ again you must quadruple V again, which is why microscope voltages climb into the hundreds of kilovolts and then stop helping: other aberrations, and specimen damage, take over.

The formula is non-relativistic. Above roughly 50 kV the electron speed is a substantial fraction of c and the relativistic momentum must be used; at 100 kV the true wavelength is about 3.70 pm instead of the non-relativistic 3.88 pm, a 5 percent correction. State which formula you used. In this sprint, voltages at or below 10 kV use the simple form without apology.

## A table worth internalising

Electron at 1 eV: λ = 1.23 nm. At 100 eV: 0.123 nm, atomic spacing scale. At 10 keV: 12 pm, nuclear scale is still smaller, about 1 fm to 10 fm, so electrons do not resolve nuclei by wavelength alone. Thermal neutron at 2200 m/s: 0.18 nm. Proton at 1.0 × 10⁶ m/s: λ = 0.40 pm, because at equal speed the heavier particle has more momentum and shorter wavelength. Alpha particle at 5 MeV: about 6.4 fm, nuclear scale, which is why alpha scattering probed nuclear structure.

A C₆₀ fullerene molecule, mass 720 atomic mass units, moving at 200 m/s has λ ≈ 2.8 pm, yet its interference through a grating was demonstrated in 1999. The wavelength is tiny; the grating period was about 100 nm, and the Talbot self-imaging geometry made the pattern observable anyway. Lesson: small λ makes interference hard, not impossible, and clever geometry can compensate. What kills interference in practice is usually decoherence, collisions and thermal radiation leaking which-path information, not wavelength alone.

## Momentum is the input, always

λ = h/p uses total momentum. For a particle in a beam, p comes from speed or energy. For a bound electron in hydrogen, the ground-state electron has a characteristic momentum set by the atom's size: with Bohr radius 0.0529 nm and speed 2.19 × 10⁶ m/s, λ = 0.332 nm, and 2π times the Bohr radius is also 0.332 nm. That equality is the old Bohr quantisation condition in de Broglie language: an integer number of wavelengths fits the orbit. It is a useful mnemonic and a historical bridge, not the modern theory. Modern quantum mechanics does not put the electron on an orbit at all (Topic 5). Keep the mnemonic, drop the picture.

For thermal particles, use a representative speed. A gas at room temperature gives atoms speeds of hundreds of metres per second and wavelengths near 0.1 nm, again atomic scale. Cold atoms, laser-cooled to microkelvin, move at millimetres per second; their wavelengths reach micrometres, and they behave as overlapping waves, the basis of Bose-Einstein condensates and precision atom interferometers used as gravimeters.

## Resolution: why wavelength is a budget

Any imaging system resolves detail down to roughly the wavelength divided by twice the numerical aperture, the diffraction limit from wave optics. Visible light at 500 nm stops near 200 nm detail. An electron at 100 kV has λ near 3.7 pm, so the wavelength budget would allow atomic and sub-atomic detail; real electron microscopes reach about 50 pm, limited by lens aberrations and specimen stability, not by λ. The engineering point generalises: λ sets the floor, aberrations and noise set the actual performance, and money is spent closing the gap.

The same budget logic runs in reverse for probes. To measure a structure of size d, choose a probe with λ comparable to or smaller than d. Crystal spacings near 0.2 nm want 100 eV electrons, thermal neutrons, or X-rays near 6 keV. Molecular bonds want similar. A welder checking a weld for millimetre cracks uses ultrasound or X-rays; the wavelength-versus-feature comparison is the same reasoning at a different scale.

> **Misconception:** "Higher voltage always means a better electron microscope, because λ keeps shrinking." Wrong. Past a point, lens aberrations, specimen damage from the beam, vibration, and stability dominate. Wavelength is a necessary budget, not a guarantee. A 300 kV instrument with poor stability loses to a well-built 100 kV one on real specimens.

## Worked examples

**Example 1 — microscope voltage.** Electrons accelerated through 10 kV: λ = 1.227/√10000 = 1.227/100 = 0.0123 nm = 12.3 pm. Speed check: v = √(2 e V/m) = √(2 × 1.602 × 10⁻¹⁹ × 10⁴ / 9.11 × 10⁻³¹) = 5.9 × 10⁷ m/s, about 0.20 c, so the non-relativistic formula is still acceptable to a few percent.

**Example 2 — choosing a probe.** You must measure a crystal spacing of 0.30 nm by diffraction. Choose λ near 0.15 nm for comfortable angles. With electrons, V = (1.227/0.15)² = 67 V. With photons, E = 1240/0.15 = 8300 eV, an X-ray. With neutrons, v = h/(m λ) = 6.626 × 10⁻³⁴/(1.675 × 10⁻²⁷ × 1.5 × 10⁻¹⁰) = 2640 m/s, a thermal neutron. Three probes, same wavelength, different interactions: electrons scatter strongly from surfaces, neutrons penetrate and see nuclei and magnetism, X-rays scatter from electron clouds. Probe choice is interaction choice, not just wavelength.

**Example 3 — fullerene scale.** C₆₀ at 200 m/s: m = 720 × 1.661 × 10⁻²⁷ = 1.196 × 10⁻²⁴ kg, p = 2.39 × 10⁻²² kg·m/s, λ = 6.626 × 10⁻³⁴/2.39 × 10⁻²² = 2.8 × 10⁻¹² m = 2.8 pm. The molecule itself is about 0.7 nm across, 250 times its own wavelength. Interference was still observed. Size of the object does not forbid wave behaviour; loss of phase coherence does.

## Calculation exercises

1. Find λ for electrons accelerated through 25 V, 400 V, and 2500 V. Note the pattern.
2. An electron microscope runs at 200 kV. Estimate λ with the non-relativistic formula and state why the true value is smaller.
3. What voltage gives an electron λ = 0.050 nm? What voltage gives λ = 5.0 pm?
4. A proton is accelerated through 100 V. Find its wavelength and compare with an electron at 100 V. Use proton mass 1.673 × 10⁻²⁷ kg.
5. A neutron must have λ = 0.10 nm. Find its speed and kinetic energy in eV.
6. An alpha particle, mass 6.64 × 10⁻²⁷ kg, has kinetic energy 5.0 MeV. Find λ in femtometres.
7. A sodium atom, mass 3.82 × 10⁻²⁶ kg, is laser-cooled to 1.0 cm/s. Find λ and comment on the scale.
8. A photon of wavelength 12 pm and an electron of wavelength 12 pm: compare energies, and state which is easier to produce in a laboratory and why.

## Essay prompts

1. Explain to a microscope buyer why doubling accelerating voltage does not double resolution, using λ scaling and at least two non-wavelength limits.
2. The Bohr-orbit wavelength mnemonic gives correct hydrogen energies but a wrong picture. What exactly does it get right, and what does modern theory say instead? Keep demonstrated results separate from the mnemonic.
3. Three probes can share one wavelength (Example 2). Argue which you would choose to study (a) a surface layer, (b) hydrogen positions in a bulk crystal, (c) electron density. Justify by interaction, not wavelength.

## Solutions

1. 25 V: 1.227/5 = 0.245 nm. 400 V: 1.227/20 = 0.061 nm. 2500 V: 1.227/50 = 0.0245 nm. Sixteen times the voltage, one quarter the wavelength, as √V scaling requires.
2. λ ≈ 1.227/√200000 = 0.00274 nm = 2.74 pm. True value is smaller, about 2.51 pm, because relativistic momentum exceeds the non-relativistic √(2 m e V) at 0.70 c.
3. V = (1.227/0.050)² = 602 V. For 5.0 pm = 0.0050 nm: V = (1.227/0.0050)² = 60,200 V, where the relativistic correction already matters at the percent level.
4. p = √(2 m e V) = √(2 × 1.673 × 10⁻²⁷ × 1.602 × 10⁻¹⁹ × 100) = 2.32 × 10⁻²² kg·m/s. λ = 2.9 pm. The electron at 100 V has λ = 123 pm. Ratio about 43, which is √(m_proton/m_electron) = √1836 ≈ 42.9. At equal voltage, heavier means shorter λ.
5. v = h/(m λ) = 6.626 × 10⁻³⁴/(1.675 × 10⁻²⁷ × 1.0 × 10⁻¹⁰) = 3960 m/s. Energy = (1/2) m v² = 1.31 × 10⁻²⁰ J = 0.082 eV.
6. p = √(2 m E) with E = 5.0 × 10⁶ × 1.602 × 10⁻¹⁹ = 8.01 × 10⁻¹³ J. p = √(2 × 6.64 × 10⁻²⁷ × 8.01 × 10⁻¹³) = 1.03 × 10⁻¹⁹ kg·m/s. λ = 6.4 × 10⁻¹⁵ m = 6.4 fm.
7. p = 3.82 × 10⁻²⁸ kg·m/s, λ = 1.7 × 10⁻⁶ m = 1.7 µm, larger than the atom by four orders of magnitude. Cold atoms are waves first, particles second; condensates exploit exactly this.
8. Photon: E = 1240 eV·nm/0.012 nm = 103,000 eV. Electron: V = (1.227/0.012)² = 10,460 V, so 10.5 keV. The electron is far easier: a 10 kV supply is bench equipment, while 103 keV photons need an X-ray tube or synchrotron and heavy shielding.

## Summary

Accelerated electrons obey λ ≈ 1.227/√V nm, the working formula of electron optics, with relativistic corrections above tens of kilovolts. Wavelengths of electrons, neutrons, atoms, and molecules at practical energies land at atomic scale, which is why diffraction probes work. Wavelength sets a resolution floor; aberrations, damage, and decoherence set real performance.

**What you can now do:** compute λ from voltage, speed, or energy for any particle, choose a probe wavelength for a target structure, and state the limits of the non-relativistic formula.

Forward link: Topic 3 sends electrons through two slits one at a time, where the wave pattern builds from single localised arrivals.
