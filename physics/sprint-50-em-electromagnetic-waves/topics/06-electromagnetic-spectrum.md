# Topic 6 — The Electromagnetic Spectrum

A radio dial, a microwave oven, a thermal camera, your eyes, a dental X-ray, and a gamma-ray telescope all detect the same kind of wave. They differ only in frequency, and therefore in wavelength, photon energy, interaction with matter, and technology. The **electromagnetic spectrum** is that one family ordered by frequency. This topic is a map: names, approximate boundaries, typical wavelengths and frequencies, how each band is produced and detected, and what each band does to matter. Boundaries are conventions, not walls; nature does not change behaviour at the line between "infrared" and "microwave". Interactions change gradually, and the map is useful because engineers and safety rules are organised by band.

## One relation, twenty orders of magnitude

Every band obeys c = fλ in vacuum. Frequency runs from below 1 Hz for some geophysical signals to above 10²⁰ Hz for the most energetic gamma rays. Wavelength runs correspondingly from hundreds of thousands of kilometres to below the size of an atomic nucleus. Photon energy, from quantum theory, is E_photon = hf, with Planck's constant h = 6.626 × 10⁻³⁴ J·s. In electron-volts, E in eV ≈ 1240/λ with λ in nanometres, a conversion worth memorising for visible and ultraviolet work. Classical wave theory in this sprint does not need photons, but photon energy explains why bands interact differently: a radio photon, energy near 10⁻⁶ eV, cannot break a chemical bond; an ultraviolet photon, several eV, can; an X-ray photon, thousands of eV, ionises atoms.

| Band | Wavelength range | Frequency range | Typical source / use |
|---|---|---|---|
| Radio | above 1 m | below 300 MHz | antennas, broadcasting, communication |
| Microwave | 1 m to 1 mm | 300 MHz to 300 GHz | radar, Wi-Fi, ovens, satellite links |
| Infrared | 1 mm to 700 nm | 300 GHz to 430 THz | heat radiation, remote controls, thermal imaging |
| Visible | 700 nm to 400 nm | 430 to 750 THz | eyes, lighting, cameras |
| Ultraviolet | 400 nm to 10 nm | 750 THz to 30 PHz | Sun, sterilisation, fluorescence |
| X-ray | 10 nm to 0.01 nm | 30 PHz to 30 EHz | medical imaging, crystallography |
| Gamma ray | below 0.01 nm | above 30 EHz | nuclei, astrophysics, radiotherapy |

Read the table by orders of magnitude, not by memorising edges. Radio wavelengths are metres to kilometres, comparable to buildings and terrain, so radio diffracts around obstacles and antennas are metre-scale. Visible wavelengths are hundreds of nanometres, comparable to molecules and to the surface roughness that makes objects look matte. X-ray wavelengths are comparable to atomic spacing, about 0.1 nm, so crystals diffract X-rays and reveal their structure. In every band, the ratio of wavelength to object size decides diffraction, scattering, and resolution. That ratio, λ/d, is the single most useful estimate in wave engineering.

> **Misconception:** "Infrared is heat, visible is light, and radio is something else; they are different phenomena that happen to share a formula." They are one phenomenon: oscillating E and B obeying Maxwell's equations, travelling at c in vacuum, carrying energy and momentum by the same formulas. "Heat radiation" is infrared and visible emission from warm matter; a hot iron glows visible, a warm hand glows infrared. The detector and the interaction change with frequency. The wave does not change kind.

## Band by band: production, detection, interaction

**Radio and microwave.** Produced by oscillating currents in antennas and circuits; detected by antennas feeding electronics that follow or mix down the oscillation. Long wavelengths diffract around hills and buildings; shorter microwaves travel in straight lines and suit radar and point-to-point links. The atmosphere is largely transparent in windows used for communication and astronomy, with absorption bands, notably water vapour and oxygen, that engineers avoid or exploit. Microwave heating works because water molecules, electric dipoles, absorb energy as they try to follow the alternating field; 2.45 GHz is a compromise between absorption depth and available band allocation, not a molecular resonance.

**Infrared.** Produced by thermal motion in all matter above absolute zero and by LEDs and lasers. Detected by thermal sensors, bolometers, and semiconductor photodiodes. Warm objects emit most strongly in infrared: a body at 310 K peaks near λ = 9.3 μm by Wien's law, λ_max T ≈ 2.9 × 10⁻³ m·K. Thermal cameras image that emission. Glass is transparent to visible and near-infrared but opaque to much thermal infrared, which is part of how greenhouses and insulated glazing work.

**Visible.** A narrow band, roughly 400 to 700 nm, to which eyes and silicon cameras respond. Colour is frequency: red near 650 nm, green near 532 nm, blue near 450 nm, violet near 400 nm. Optics — lenses, mirrors, coatings — is engineered for this band and its neighbours. Scattering by air molecules, stronger at short wavelengths, makes the sky blue and sunsets red; the same physics, Rayleigh scattering proportional to 1/λ⁴, explains both.

**Ultraviolet** photons of several eV break bonds, damage DNA, cause sunburn, sterilise surfaces, and excite fluorescence; ozone absorbs much solar UV, and sources need shielding because the hazard is invisible.

**X-rays and gamma rays.** Photon energies from keV to MeV and beyond ionise matter: they eject electrons, create chemical radicals, damage tissue, and also image bones, inspect welds, and treat tumours. The distinction is mainly origin: X-rays from electron processes, gamma rays from nuclei, with overlapping energies. Shielding is by dense material, lead and concrete, with attenuation exponential in thickness. Detection is by ionisation, scintillation, and semiconductor detectors, never by antennas.

> **Misconception:** "If a band is non-ionising, it is harmless at any intensity." Radio and microwave photons do not ionise, but sufficient intensity heats tissue; that is the basis of exposure limits and of microwave ovens. Conversely, a single X-ray photon ionises, but risk scales with dose, the total energy deposited per mass. Band tells you the mechanism; intensity and duration tell you the magnitude. Both are needed for a safety judgement.

## Choosing a band for a job

## Worked checks

**Check 1 — photon energy.** Green light λ = 532 nm: E ≈ 1240/532 = 2.33 eV. A 100 MHz radio photon: E = hf = 6.626 × 10⁻³⁴ × 10⁸ = 6.6 × 10⁻²⁶ J = 4.1 × 10⁻⁷ eV. Ratio about six million. Chemistry happens at eV scale, so visible and UV photons drive photochemistry and radio photons do not, however many of them there are; radio effects are collective field effects, heating and induced currents.

**Check 2 — thermal peak.** Human skin, T ≈ 310 K: λ_max = 2.9 × 10⁻³/310 = 9.4 × 10⁻⁶ m = 9.4 μm, mid-infrared. A thermal camera for people is designed around 8 to 14 μm, an atmospheric window. The Sun's surface, T ≈ 5800 K: λ_max = 2.9 × 10⁻³/5800 = 500 nm, visible. Eyes evolved in the band where sunlight peaks and atmosphere is transparent; that is not a coincidence.

**Check 3 — resolution scale.** Diffraction limits angular resolution to order λ/d for aperture d. A 10 cm camera lens at λ = 500 nm: λ/d = 5 × 10⁻⁶ rad. A radio dish of d = 10 m at λ = 0.10 m: λ/d = 0.01 rad, two thousand times coarser. Hence radio telescopes are huge and interferometers combine separated dishes. Wavelength in the numerator is the whole story.

## Calculation exercises

1. Find f and photon energy in eV for λ = 450 nm, 650 nm, and 10 μm. Use E(eV) ≈ 1240/λ(nm).
2. A Wi-Fi signal is at 5.0 GHz. Find λ. Compare with a laptop antenna of size about 3 cm and with a doorway of width 0.9 m, for diffraction intuition.
3. An X-ray has λ = 0.10 nm. Find f and photon energy in eV and keV.
4. Using Wien's law λ_max T = 2.9 × 10⁻³ m·K, find peak wavelength for a 300 K room, a 1000 K hot plate, and a 5800 K star surface. Name the band of each.
5. A radar operates at λ = 3.0 cm with dish diameter 1.0 m. Estimate angular resolution λ/d in radians and degrees.
6. Order these by frequency, lowest first: 2.45 GHz oven, 532 nm laser, 98 MHz FM, 0.05 nm X-ray, 10 μm thermal emission. Give f for each.
7. How many 532 nm photons per second does a 1.0 mW laser emit? Use E_photon = hf.
8. A gamma ray has energy 1.0 MeV. Find f and λ. Compare λ with an atomic nucleus size, order 10⁻¹⁴ m.

## Essay prompts

1. Explain why the spectrum is one phenomenon with different interactions, using photon energy and wavelength-versus-object-size as the two organising comparisons. Give one example per band.
2. "Non-ionising means safe; ionising means dangerous." Refine this into a correct safety statement covering mechanism, intensity, dose, and shielding, with examples from microwave ovens and medical X-rays.
3. Choose a band for each job and justify by λ and interaction: communicating around hills, imaging a weld crack, seeing a person in darkness, sterilising a surface, measuring crystal atomic spacing.

## Solutions

1. 450 nm: f = c/λ = 6.66 × 10¹⁴ Hz, E = 1240/450 = 2.76 eV. 650 nm: f = 4.61 × 10¹⁴ Hz, E = 1.91 eV. 10 μm = 10,000 nm: f = 3.0 × 10¹³ Hz, E = 0.124 eV.
2. λ = c/f = 3.00 × 10⁸/(5.0 × 10⁹) = 0.060 m = 6.0 cm. Antenna 3 cm is about λ/2, efficient. Doorway 0.9 m is 15λ, so waves pass with modest diffraction; walls and metal objects of size near λ scatter strongly, hence multipath fading indoors.
3. f = c/λ = 3.00 × 10⁸/(1.0 × 10⁻¹⁰) = 3.0 × 10¹⁸ Hz. E = 1240/0.10 = 12,400 eV = 12.4 keV, since λ = 0.10 nm in the formula E(eV) = 1240/λ(nm).
4. 300 K: λ_max = 9.7 μm, infrared. 1000 K: 2.9 μm, infrared, with visible tail glowing dull red. 5800 K: 500 nm, visible.
5. λ/d = 0.030/1.0 = 0.030 rad = 1.7 degrees. Finer resolution needs larger dish or shorter wavelength.
6. FM 98 MHz: f = 9.8 × 10⁷ Hz. Oven: 2.45 × 10⁹ Hz. Thermal 10 μm: f = 3.0 × 10¹³ Hz. Laser 532 nm: f = 5.64 × 10¹⁴ Hz. X-ray 0.05 nm: f = 6.0 × 10¹⁸ Hz. Order as listed: FM, oven, thermal, laser, X-ray.
7. E_photon = hf = 6.626 × 10⁻³⁴ × 5.64 × 10¹⁴ = 3.74 × 10⁻¹⁹ J. Rate = P/E = 1.0 × 10⁻³/3.74 × 10⁻¹⁹ = 2.7 × 10¹⁵ photons per second. Enormous rate, tiny energy each: the classical wave picture is excellent here.
8. E = 1.0 MeV = 1.602 × 10⁻¹³ J. f = E/h = 2.42 × 10²⁰ Hz. λ = c/f = 1.24 × 10⁻¹² m. About one hundred times a nuclear diameter; gamma rays interact with nuclei and electrons, not by antenna-like coupling.

## Summary

The spectrum is one wave family ordered by frequency, c = fλ throughout, from radio metres to gamma-ray picometres. Photon energy hf and the ratio λ to object size explain production, detection, diffraction, chemistry, and hazard in each band. You can now place any signal on the spectrum, convert λ, f, and photon energy, estimate thermal peaks and diffraction resolution, and choose a band for a job with stated reasons. Forward: Topic 7 adds direction of oscillation within the transverse plane — polarisation.
