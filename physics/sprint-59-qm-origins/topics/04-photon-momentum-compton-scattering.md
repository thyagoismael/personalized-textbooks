# Topic 4 — Photon Momentum and Compton Scattering

Sunlight pushes on things. The push is tiny: full sun on a square metre of perfect mirror exerts about 9 micronewtons, the weight of roughly one milligram. Solar sails use it anyway, because in space nothing opposes it. Radiation pressure was predicted by Maxwell's classical theory and measured by Lebedev and by Nichols and Hull around 1900. The photon picture must reproduce it, and does, with one new assignment: momentum.

## Momentum of a photon

For any particle, relativity gives E^2 = (p c)^2 + (m c^2)^2. A photon has zero rest mass, so E = p c, hence

$$ p = E/c = h f/c = h/λ $$

Unit check: h/λ is J s / m = (kg m^2/s^2) s / m = kg m/s. Correct for momentum. A 550 nm photon: p = 6.626 × 10^-34 / 5.50 × 10^-7 = 1.20 × 10^-27 kg m/s. Compare an electron moving at 5 × 10^5 m/s, from Topic 3: p = 9.11 × 10^-31 × 5 × 10^5 = 4.6 × 10^-25 kg m/s, about 380 times larger. Visible photons carry little momentum individually. Enormous numbers of them make radiation pressure.

Radiation pressure follows directly. Light of intensity I, watts per square metre, absorbed by a surface delivers momentum per second per area I/c. Reflected light reverses momentum, doubling the push to 2I/c. At I = 1360 W/m^2, the solar constant above the atmosphere, absorbing pressure is 1360/3.00 × 10^8 = 4.53 × 10^-6 Pa. Reflecting: 9.07 × 10^-6 Pa. On a 100 m^2 sail, force near 0.9 millinewtons. Over a day, impulse 78 N s, changing velocity of a 10 kg craft by 7.8 m/s per day, ignoring angle and distance changes. Small, continuous, free. That is the honest trade of solar sailing: no fuel, weak thrust, demonstrated by IKAROS and LightSail missions, not a route to fast crewed flight with present materials.

## Compton scattering

In 1923 Arthur Compton scattered X-rays from graphite and measured the wavelength of scattered X-rays at various angles. Classical wave theory predicted scattered radiation at the same wavelength, since electrons driven by the wave reradiate at the driving frequency. Compton found two peaks: one at the original wavelength, and one shifted to longer wavelength, with shift depending on scattering angle θ:

$$ Δλ = λ′ − λ = (h/(m_e c)) (1 − cos θ) $$

The quantity h/(m_e c) = 2.426 × 10^-12 m = 2.426 pm is the **Compton wavelength** of the electron. At θ = 90°, Δλ = 2.426 pm. At θ = 180°, backscattering, Δλ = 4.85 pm, the maximum. At θ = 0, no shift. The shift is independent of incident wavelength. That independence is the signature: it is a fixed length set by h, m_e, and c.

Derivation sketch, using conservation laws you already own. Treat the collision as photon plus stationary electron, elastic, relativistic. Photon: energy h f, momentum h/λ. Electron recoils with kinetic energy and momentum. Energy conservation: h f = h f′ + K_electron. Momentum conservation, vectorially: photon momentum before equals photon momentum after plus electron momentum. Eliminating the electron variables with E^2 = (p c)^2 + (m_e c^2)^2 gives the shift formula. The algebra is a few lines with the cosine law; the concept is one line: light collides, conserving energy and momentum like a particle. Wave theory had no mechanism for a wavelength shift depending only on angle.

Why X-rays and not visible light? The shift, picometres, is the same for any incident wavelength. For visible light at 550 nm = 550,000 pm, a 2.4 pm shift is a relative change of 4 × 10^-6, buried under other effects, and the photon energy, 2.25 eV, is comparable to electron binding energies, so electrons are not free targets. For X-rays at 70 pm, the shift is a few percent, easily measured, and photon energy near 18 keV dwarfs binding energies of outer electrons in graphite, so they behave as free. The unshifted peak comes from photons scattering off tightly bound electrons, where the whole atom recoils; replacing m_e by atomic mass shrinks the shift to invisibility. Both peaks are explained. A theory that explains the awkward second peak earns trust.

Compton scattering settled much of the resistance to photons. Energy quanta could be argued as a property of matter. Momentum transfer in a billiard-like collision, with the predicted angle dependence, could not. By the mid-1920s, light quanta were established physics. What remained unclear was how photons also interfere. That tension is real and is resolved only in full quantum mechanics, where probability amplitudes, not classical waves or particles, are fundamental.

## Energy transfer and applications

The recoil electron takes the energy difference. For incident λ = 70 pm, E = 1240/0.070 = 17,700 eV. Scattered at 90°, λ′ = 72.4 pm, E′ = 1240/0.0724 = 17,100 eV. Electron gains about 600 eV. At 180°, λ′ = 74.9 pm, E′ = 16,600 eV, electron gains about 1100 eV. Even backscattering transfers only a fraction when photon energy is well below m_e c^2 = 511 keV. For gamma rays near 511 keV, transfer is large, and Compton scattering dominates energy deposition in tissue and detectors over a wide energy range. Radiotherapy, radiation shielding, and gamma-ray astronomy all compute with this formula. In medical imaging, Compton-scattered photons carry wrong direction information and degrade contrast; grids and collimators exist to reject them.

Pair production, photoelectric absorption, and Compton scattering divide the photon energy ranges. Photoelectric absorption dominates at low energy and high atomic number, which is why lead shields X-rays and bone shows on radiographs. Compton dominates at intermediate energies in light materials, including tissue. Pair production needs E above 1.022 MeV, twice m_e c^2. Knowing which regime you are in is basic radiation competence.

> **Misconception:** "Compton shift grows with incident energy, like a harder hit knocking more wavelength loose." The wavelength shift depends only on angle and the electron mass. Energy transferred does grow with incident energy, because the same Δλ is a larger fraction of a shorter λ. Confusing Δλ with ΔE is the standard error. Compute both and compare.

## Worked examples

**Example 1 — shift and recoil.** X-rays λ = 0.050 nm scatter at 60°. Δλ = 2.426 pm × (1 − cos 60°) = 2.426 × 0.50 = 1.21 pm. λ′ = 50 + 1.21 = 51.21 pm. Energies: E = 1240/0.050 = 24,800 eV. E′ = 1240/0.05121 = 24,214 eV. Recoil electron: about 586 eV. Check: shift small relative to λ, energy loss a few percent. Consistent.

**Example 2 — photon momentum against electron.** A 0.10 nm X-ray photon: p = h/λ = 6.626 × 10^-34 / 1.0 × 10^-10 = 6.63 × 10^-24 kg m/s. An electron with the same momentum has speed p/m_e = 6.63 × 10^-24 / 9.11 × 10^-31 = 7.3 × 10^6 m/s, and kinetic energy p^2/(2 m_e) = 2.4 × 10^-17 J = 151 eV. The photon energy is 12,400 eV. Same momentum, vastly different energy, because photon E = p c while slow electron K = p^2/(2 m). This asymmetry is why radiation pressure is weak compared with energy delivered.

**Example 3 — laser recoil.** A 1.0 W laser beam reflects from a perfect mirror. Force = 2P/c = 2.0/3.00 × 10^8 = 6.7 × 10^-9 N. On a 1.0 g mirror in free space, acceleration 6.7 × 10^-6 m/s^2. In one hour, velocity change 0.024 m/s. Tiny, but optical tweezers and laser cooling exploit exactly this momentum, photon by photon, on atoms and microscopic beads where masses are minuscule.

## Calculation exercises

1. Compute momentum of photons at 700 nm, 400 nm, and 0.020 nm.
2. Sunlight intensity at ground, clear noon, about 1000 W/m^2. Find radiation pressure on a perfect absorber and a perfect reflector.
3. X-rays λ = 0.080 nm scatter at 90° and 180°. Find λ′ and recoil energy in each case.
4. At what angle is Δλ = 1.00 pm? At what angle is Δλ half its maximum?
5. A gamma photon of 511 keV backscatters from a free electron. Find λ, λ′, E′, and recoil energy. Note the special result.
6. A solar sail of area 200 m^2, perfect reflector, faces the Sun at Earth's distance, I = 1360 W/m^2. Find force and acceleration of a 20 kg craft.
7. An electron recoils with 1000 eV after Compton scattering. Find its speed and momentum, non-relativistically, and check the approximation.
8. Show numerically that Compton shift at 90° is unmeasurable as a fraction for 600 nm light, and compute the recoil energy a free electron would gain.

## Essay prompts

1. Why did Compton scattering convince physicists who had resisted Einstein's photon for eighteen years? Compare what photoelectric and Compton evidence each forced.
2. Explain the unshifted peak in Compton's data. What does its presence teach about checking which mass recoils?
3. Solar sails are demonstrated technology and also oversold. Use pressure numbers to separate what they can do from what marketing implies.

## Solutions

1. p = h/λ. 700 nm: 9.47 × 10^-28 kg m/s. 400 nm: 1.66 × 10^-27. 0.020 nm: 3.31 × 10^-23 kg m/s.
2. Absorber: I/c = 1000/3.00 × 10^8 = 3.33 × 10^-6 Pa. Reflector: double, 6.67 × 10^-6 Pa.
3. 90°: λ′ = 80 + 2.43 = 82.43 pm. E = 1240/0.080 = 15,500 eV. E′ = 1240/0.08243 = 15,043 eV. Recoil about 457 eV. 180°: λ′ = 84.85 pm, E′ = 14,614 eV, recoil about 886 eV.
4. 1 − cos θ = 1.00/2.426 = 0.412, cos θ = 0.588, θ ≈ 54°. Half maximum Δλ = 2.426 pm needs 1 − cos θ = 1, θ = 90°.
5. λ = 1240/511,000 nm = 0.002427 nm = 2.427 pm, equal to the Compton wavelength. Backscatter: λ′ = 2.427 + 4.853 = 7.280 pm. E′ = 1240/0.007280 = 170,300 eV, about 170 keV, one third of incident. Recoil: about 341 keV, relativistic, so do not use (1/2) m v^2 for the electron here.
6. Force = 2 I A/c = 2 × 1360 × 200 / 3.00 × 10^8 = 1.81 × 10^-3 N. Acceleration: 1.81 × 10^-3/20 = 9.1 × 10^-5 m/s^2, about 7.8 m/s per day of velocity change.
7. K = 1000 eV = 1.602 × 10^-16 J. v = sqrt(2K/m_e) = sqrt(3.52 × 10^14) = 1.88 × 10^7 m/s, 0.063 c. Non-relativistic error near 0.2 percent, acceptable. p = m_e v = 1.71 × 10^-23 kg m/s.
8. Δλ/λ = 2.426 pm / 600,000 pm = 4.0 × 10^-6. Photon energy 2.07 eV; fractional energy loss about 4.0 × 10^-6, recoil about 8 × 10^-6 eV, far below binding and thermal energies. Visible Compton scattering from free electrons is negligible in practice.

## Summary

Photons carry momentum p = h/λ and energy E = h f, with E = p c. Radiation pressure I/c, or 2I/c on reflection, follows and is measured. Compton scattering, Δλ = (h/(m_e c))(1 − cos θ), shows photons colliding with electrons under energy and momentum conservation. The shift depends on angle alone; energy transfer grows as wavelength shrinks. Photoelectric absorption, Compton scattering, and pair production divide photon interactions by energy.

**What you can now do:** compute photon momentum, radiation pressure, Compton shifts, scattered energies, and recoil energies, and judge which photon interaction regime applies.

Forward link: Topic 5 turns from light to matter. Atomic spectra show that atoms, too, exchange energy only at specific frequencies.
