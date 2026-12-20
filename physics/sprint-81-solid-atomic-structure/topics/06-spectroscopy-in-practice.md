# Topic 6 — Spectroscopy in Practice

In 1868, during a total solar eclipse, astronomers saw a yellow line in the Sun's spectrum that matched no known element. They named the hypothetical element helium, after helios, the Sun. It was found on Earth only in 1895, in gas from uranium ore. Spectroscopy had identified an element 150 million kilometres away before chemists could bottle it. This topic covers how atomic spectra are produced and measured, what limits their sharpness, and how they are read — in flames, discharge tubes, stars, and analytical laboratories.

## Producing and dispersing spectra

To see emission lines, atoms must be excited: heated in a flame, struck by electrons in an electric discharge, or vaporised in a plasma. Flame tests are the simplest version — sodium gives intense yellow, potassium lilac, calcium brick-red, copper blue-green — used in fireworks and qualitative analysis. Discharge tubes (neon signs, hydrogen lamps) excite gas at low pressure with an electric field; the glow colour is the sum of the element's lines. Absorption spectra arise when white light passes through cooler gas: atoms absorb at exactly their emission wavelengths, carving dark lines. Fraunhofer's dark lines in the solar spectrum, catalogued from 1814, are absorption by atoms in the Sun's cooler outer layers, and they encode its composition: hydrogen, sodium, calcium, iron, and dozens more.

A spectrometer disperses light by wavelength — a prism, or more precisely a diffraction grating — and records intensity against wavelength. The key figure is **resolving power**, R = λ/Δλ, the smallest wavelength difference separable. A modest grating instrument reaches R of 10⁴ to 10⁵, enough to split the sodium doublet (Δλ = 0.6 nm at 589 nm needs only R ≈ 1000). High-resolution echelle spectrographs on telescopes reach R ≈ 100,000, resolving line shapes and tiny Doppler shifts.

## Line widths: natural, Doppler, collisional

No line is infinitely sharp. Three mechanisms broaden it. **Natural broadening** comes from the uncertainty principle: an excited state living τ ≈ 10 ns has an energy spread of order ħ/τ, giving a frequency width Δν ≈ 1/(2πτ) ≈ 16 MHz and, at 589 nm, Δλ ≈ 0.00002 nm — utterly negligible in most instruments. **Doppler broadening** usually dominates in hot gas: atoms moving toward or away from the observer shift the wavelength by v/c, and thermal speeds spread the line. The full width at half maximum is Δλ = λ√(8 ln 2 · kT/(mc²)). For sodium vapour at 2000 K this gives about 0.004 nm — two hundred times the natural width, yet still far below the doublet separation. **Collisional (pressure) broadening** grows with gas density: frequent collisions interrupt the radiating atom's phase, widening the line. In stellar interiors and high-pressure lamps it can reach nanometres, merging lines into bands; in low-pressure discharge tubes it is negligible, which is why their lines are sharp.

Line shape is information. Doppler width measures temperature; pressure broadening measures density; the ratio of line strengths measures excitation conditions. Astronomers read stellar temperature from which lines appear: hot O-type stars show ionised helium, Sun-like G stars show neutral metals and strong calcium H and K lines at 393.4 and 396.8 nm, cool M stars show molecular bands. The Harvard spectral sequence O B A F G K M is, underneath, a temperature sequence, and it was ordered by line patterns before the physics was understood.

## The Zeeman effect and magnetic fields

In a magnetic field, levels with different magnetic quantum numbers shift in energy by amounts of order μ(B)B, where the Bohr magneton μ(B) = 5.788 × 10⁻⁵ eV per tesla. Lines split into components — the **Zeeman effect**, observed by Pieter Zeeman in 1896 and explained by Lorentz with the newly discovered electron. At B = 1 T the splitting is about 5.8 × 10⁻⁵ eV, corresponding at 500 nm to Δλ ≈ 0.012 nm, needing R ≈ 40,000 to resolve. Zeeman splitting in sunspot spectra revealed magnetic fields of about 0.3 T on the Sun, the first extraterrestrial magnetism measured. The same effect, scaled down, underlies magnetic resonance imaging's cousin techniques and the magnetometers that map fields from laboratory to interstellar scales. A related effect, the Stark effect, splits lines in electric fields and diagnoses plasma density.

## Analytical spectroscopy

Identifying elements by their lines is quantitative industry. In **atomic absorption spectroscopy**, a sample is vaporised and its absorption at a characteristic wavelength measured against a lamp of the same element; absorbance gives concentration down to parts per billion for many metals. **Inductively coupled plasma** instruments vaporise samples in an argon plasma near 8000 K and read emission lines of many elements at once, analysing water, soil, blood, and alloys. Forensic and environmental laboratories, steel mills, and semiconductor fabs all run on the principle that each element's level structure is unique. The same uniqueness lets astronomers measure elemental abundances in stars and interstellar gas, find exoplanet atmospheres by transmission spectroscopy, and determine cosmic expansion from redshifted line patterns.

## Isotope shifts and hyperfine structure

At the highest resolution, lines reveal still finer detail. Isotopes of one element have slightly different reduced masses and nuclear sizes, shifting lines by parts in 10⁵ or less — the **isotope shift**. Deuterium's Balmer lines sit about 0.18 nm blueward of hydrogen's, and that small displacement is how deuterium was discovered in 1931. Nuclear spin adds **hyperfine structure**: coupling between electron and nuclear angular momenta splits levels by micro-electronvolts. Hydrogen's ground-state hyperfine transition, at 1420 MHz (21 cm wavelength), is the famous radio line with which astronomers map neutral hydrogen across the Galaxy; its period of about 0.7 nanoseconds defines a natural time unit engraved on the Voyager records. Precision spectroscopy of such splittings tests quantum electrodynamics and measures fundamental constants, turning the atom into the most accurate clock and ruler physics possesses.

> **Misconception:** A spectrum is a barcode that can be read off naively — every line present means the element is abundant, every absent line means it is missing. Line strength depends on how many atoms sit in the relevant level, which depends on temperature, density, and ionisation. Hydrogen is the most abundant element in the Sun yet its Balmer lines are moderate, because at 5800 K few hydrogen atoms occupy n = 2; in hotter A-type stars the same lines are at their strongest. Absence of a line is evidence about conditions as much as composition.

## Worked examples

**Example 1 — Resolving the sodium doublet.** The D lines lie at 589.0 and 589.6 nm, Δλ = 0.6 nm. Required resolving power: R = λ/Δλ = 589/0.6 ≈ 980. A school grating with 600 lines per millimetre used over 20 mm has N = 12,000 illuminated grooves and first-order resolving power R = N ≈ 12,000 — comfortably enough. The same instrument could not resolve Zeeman splitting at 1 T (needs R ≈ 40,000) or the Doppler width of the lines themselves.

**Example 2 — Doppler width and temperature.** For sodium (mass 23 atomic mass units) at T = 2000 K: kT = 8.617 × 10⁻⁵ eV/K × 2000 ≈ 0.172 eV. The rest energy mc² = 23 × 931.5 MeV ≈ 2.14 × 10¹⁰ eV. Then Δλ/λ = √(8 ln 2 × 0.172/2.14 × 10¹⁰) = √(5.545 × 8.04 × 10⁻¹²) = √(4.46 × 10⁻¹¹) ≈ 6.7 × 10⁻⁶. At 589 nm, Δλ ≈ 0.0039 nm. Inverting the measurement — width gives temperature — is routine in plasma diagnostics. Note the width scales as √T and 1/√m: hydrogen lines are far broader than iron lines at the same temperature.

**Example 3 — Zeeman splitting in a sunspot.** A sunspot field of 0.3 T splits a line by ΔE ≈ μ(B)B = 5.788 × 10⁻⁵ × 0.3 ≈ 1.74 × 10⁻⁵ eV. For an iron line at 630.2 nm (photon energy 1240/630.2 ≈ 1.97 eV), Δλ ≈ λ × ΔE/E = 630.2 × 1.74 × 10⁻⁵/1.97 ≈ 0.0056 nm. Measuring this requires R ≈ 630/0.0056 ≈ 110,000 — achievable with high-resolution solar spectrographs, and the basis of daily solar magnetograms that forecast space weather.

## Exercises

1. A grating spectrograph has resolving power 50,000. What is the smallest resolvable Δλ at 400 nm and at 700 nm? Could it resolve the sodium doublet and a 1 T Zeeman splitting at 500 nm (Δλ ≈ 0.012 nm)?
2. Estimate the Doppler width (FWHM) of hydrogen H-alpha (656.3 nm) in gas at 10,000 K. Hydrogen atom mass: 1 atomic mass unit, rest energy 931.5 MeV.
3. Calcium H and K lines lie at 393.4 and 396.8 nm. Compute both photon energies and the energy difference. Which is the higher-energy photon?
4. A star's sodium D lines are observed at 589.0 nm shifted to 600.8 nm. Find the redshift z = Δλ/λ and the approximate recession speed using v = zc. (This linear formula is adequate for small z.)
5. Explain why discharge tubes operate at low pressure for sharp lines, and why a high-pressure sodium street lamp gives broadened, whiter light than a low-pressure one.
6. An atomic absorption instrument measures absorbance proportional to concentration. A standard with 2.0 mg/L of lead gives absorbance 0.40; a water sample gives 0.10 after blank correction. Estimate the sample concentration and state one assumption.

### Solutions

1. Δλ = λ/R: at 400 nm, 0.008 nm; at 700 nm, 0.014 nm. The sodium doublet needs R ≈ 980, easily resolved. Zeeman at 500 nm needs Δλ = 0.012 nm against an instrument limit of 500/50000 = 0.010 nm: just resolved.
2. kT at 10,000 K is 0.862 eV. Δλ/λ = √(5.545 × 0.862/9.315 × 10⁸) = √(5.13 × 10⁻⁹) ≈ 7.16 × 10⁻⁵. Δλ ≈ 656.3 × 7.16 × 10⁻⁵ ≈ 0.047 nm. Hot, light hydrogen gives broad lines, as seen in stellar spectra.
3. E = 1240/λ: 1240/393.4 ≈ 3.152 eV; 1240/396.8 ≈ 3.125 eV. Difference ≈ 0.027 eV. The 393.4 nm K line is the higher-energy photon. (The splitting is the spin–orbit splitting of Ca⁺ 4p, the ion responsible for these lines.)
4. z = (600.8 − 589.0)/589.0 = 11.8/589.0 ≈ 0.0200. v ≈ 0.0200 × 3.00 × 10⁵ km/s ≈ 6000 km/s. The whole line pattern shifts together, which is how the identification survives the shift.
5. At low pressure collisions are rare, so collisional broadening is negligible and lines stay sharp. In a high-pressure sodium lamp, frequent collisions and self-absorption broaden the D lines into wide wings spanning much of the visible, shifting the colour from pure yellow toward white and improving colour rendering at some cost in efficiency.
6. Assuming linearity through the blank-corrected origin: concentration = 2.0 × 0.10/0.40 = 0.50 mg/L. Assumption: absorbance remains proportional to concentration over this range (no saturation or matrix interference), ideally checked with more standards.

## Essay prompts

1. Helium was discovered in the Sun before Earth, and stellar composition was known before stellar interiors were understood. Discuss what makes spectroscopy such a powerful remote probe, and what its characteristic blind spots are.
2. Line widths were once a nuisance limiting precision; they became diagnostics of temperature, density, and magnetic field. Trace one example — Doppler, pressure, or Zeeman — from nuisance to measurement tool, with numbers.
