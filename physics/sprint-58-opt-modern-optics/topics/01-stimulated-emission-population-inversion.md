# Topic 1 — Stimulated Emission and Population Inversion

A cheap red pointer and a red LED can emit light of almost the same colour. The LED spreads its light in all directions and over many wavelengths. The pointer sends a narrow, nearly single-colour beam across a room. The difference is not the colour. It is how the atoms or electrons give up their energy. In the LED they mostly act independently. In the laser, one photon persuades excited systems to emit copies of itself. That copying process is the subject of this topic, and it is the physical core of every laser in this sprint.

## Energy levels and photons

An atom, ion, molecule, or semiconductor can occupy states with definite energies. Call the lower state energy E₁ and the upper state energy E₂. A transition between them exchanges one photon whose energy equals the difference:

$$ E₂ − E₁ = h f = h c / λ $$

Here h = 6.626 × 10⁻³⁴ J·s is Planck's constant, f is frequency, c = 3.00 × 10⁸ m/s, and λ is vacuum wavelength. A useful shortcut is h c ≈ 1240 eV·nm, so a photon energy in electron-volts is about 1240 divided by λ in nanometres. Green light at 532 nm carries 1240/532 = 2.33 eV per photon. Telecom light at 1550 nm carries 0.80 eV. A carbon-dioxide laser at 10.6 µm carries only 0.117 eV per photon, but it can deliver kilowatts because the photon rate is enormous.

Check the direction of the relation before using it: shorter wavelength means higher frequency and higher photon energy. Doubling λ halves the energy. This one check prevents a large fraction of sign and factor errors in modern optics.

## Three ways light and matter interact

**Absorption** is the upward transition. A photon of the right energy arrives, disappears, and raises the system from E₁ to E₂. The photon energy becomes internal energy of the material. This is how a solar cell, a photodiode, and your retina begin their work.

**Spontaneous emission** is the downward transition with no incoming photon required. An excited system falls from E₂ to E₁ at a random time and emits a photon in a random direction, with random phase. Fluorescent lamps, LEDs, and hot filaments rely mainly on spontaneous emission. The randomness is why their light is incoherent: the many emitted waves do not keep a fixed phase relation.

**Stimulated emission** is the downward transition triggered by an incoming photon of exactly the transition energy. The incoming photon is not absorbed. The system falls to E₁ and emits a second photon with the same frequency, direction, phase, and polarisation as the incoming one. One photon enters the interaction; two identical photons leave. This is amplification of light by copying.

The word LASER is an acronym: Light Amplification by Stimulated Emission of Radiation. The essential word is amplification. A laser is not primarily a device for making light from nothing. It is a device for copying photons faster than they are lost, then letting a controlled fraction escape as the beam.

## Why ordinary matter absorbs instead of amplifying

In thermal equilibrium at temperature T, the populations N₁ and N₂ of the two levels obey the Boltzmann ratio:

$$ N₂ / N₁ = exp(−(E₂ − E₁) / (k T)) $$

with k = 1.38 × 10⁻²³ J/K. At room temperature k T ≈ 0.0257 eV. For a green transition of 2.33 eV, the exponent is −2.33/0.0257 ≈ −91, so N₂/N₁ ≈ 4 × 10⁻⁴⁰. Practically every system sits in the lower level. Incoming green photons therefore meet absorbers, not emitters. The material is opaque or absorbing at that wavelength, not amplifying.

A **population inversion** is the non-equilibrium condition N₂ > N₁, more systems in the upper level than the lower, after accounting for level degeneracies in careful treatments. Only then can stimulated emission beat absorption, because more systems are ready to copy photons than to swallow them. Inversion is not a temperature in the ordinary sense. Formally inserting N₂ > N₁ into the Boltzmann formula gives a negative temperature, which is a bookkeeping signal that the distribution is inverted, not that the material is colder than absolute zero.

Creating inversion requires **pumping**: supplying energy by electrical current, a flash lamp, another laser, a chemical reaction, or an electrical discharge. Pumping must also avoid simply heating the material into equilibrium, because equilibrium always favours the lower level for a positive energy gap. Real lasers therefore use level schemes with three or four levels, where pumping raises systems to a short-lived level that quickly falls into a long-lived upper laser level. The long lifetime lets population accumulate there. Ruby, the first laser material, is a three-level system and is hard to pump. Nd:YAG and helium-neon are effectively four-level systems and invert far more easily.

## Rates, lifetimes, and gain

Einstein described the three processes with coefficients. Spontaneous emission rate from N₂ excited systems is A₂₁ N₂, where A₂₁ is the probability per second that one excited system emits spontaneously. The **spontaneous lifetime** is τ = 1/A₂₁. A lifetime of 10 ns means A₂₁ = 1.0 × 10⁸ s⁻¹. Stimulated emission and absorption rates are proportional to the radiation energy density at the transition frequency: more photons present, more copying and more absorption. The competition is therefore between populations. Net stimulated rate is proportional to N₂ − N₁.

In a material with inversion, a beam grows as it travels. For small signals, intensity follows exponential growth:

$$ I(x) = I₀ exp(g x) $$

where g is the **gain coefficient**, in units of m⁻¹. If g = 20 m⁻¹, then after 0.10 m the factor is exp(2.0) = 7.4. If N₂ < N₁, g is negative and the same formula describes absorption. Gain cannot grow without limit. As the beam strengthens it empties the upper level, reducing N₂ − N₁. This is **gain saturation**. Every real laser output is set by a balance between pumping, saturation, and losses, not by exponential growth forever.

> **Misconception:** "A laser beam is powerful because each laser photon carries more energy than an LED photon of the same colour." Wrong. Photon energy depends only on wavelength. A 650 nm laser photon and a 650 nm LED photon both carry about 1.91 eV. The laser wins by direction, spectral narrowness, coherence, and the ability to focus its power into a tiny area, not by super-energetic photons.

## Three-level and four-level schemes in detail

The level scheme decides how hard pumping must work. In a **three-level laser** such as ruby, the lower laser level is the ground state, where almost all population starts. Inversion then requires pumping more than half of all atoms out of the ground state, an enormous energy investment, which is why ruby lasers are pulsed and inefficient. In a **four-level laser** such as Nd:YAG, the lower laser level sits above the ground state and empties quickly by thermal relaxation. Almost no population accumulates there, so even a modest upper-level population is an inversion. Threshold pump power falls by orders of magnitude. Helium-neon and most diode lasers are effectively four-level in this sense.

Check your understanding with a limiting case. If the lower laser level emptied infinitely fast, N₁ would stay near zero and any pumping at all would invert the medium. Real devices approach this but never reach it, because the lower level has finite lifetime and is refilled by the laser transition itself. At high output the lower level can bottleneck, a known limit in some infrared lasers. When you read a laser datasheet, the level scheme behind it explains most of the efficiency and threshold figures before any detailed engineering begins.

## Worked examples

**Example 1 — photon energy and rate.** A 5.0 mW pointer emits at 650 nm. Photon energy: 1240/650 = 1.91 eV = 1.91 × 1.602 × 10⁻¹⁹ J = 3.06 × 10⁻¹⁹ J. Photon rate = power divided by energy per photon = 5.0 × 10⁻³ / 3.06 × 10⁻¹⁹ = 1.6 × 10¹⁶ photons per second. Check: milliwatts sound small, but the photon count is astronomical because each photon is tiny in joules.

**Example 2 — thermal population.** For a 1550 nm transition, ΔE = 0.80 eV. At 300 K, N₂/N₁ = exp(−0.80/0.0257) = exp(−31) ≈ 3 × 10⁻¹⁴. Even in the infrared, thermal excitation is negligible. Pumping is mandatory; waiting for heat to invert a laser medium is hopeless.

**Example 3 — small-signal gain.** A pumped rod has g = 15 m⁻¹ and length 0.080 m. Single-pass amplification = exp(15 × 0.080) = exp(1.2) = 3.3. If losses in the same pass transmit only 0.50 of the light, net factor = 3.3 × 0.50 = 1.66, so the beam still grows. If g fell to 5 m⁻¹, amplification = exp(0.40) = 1.49 and net factor = 0.75: the beam dies. That crossing is the threshold idea of Topic 2.

## Calculation exercises

1. Find the photon energy in eV and joules for 405 nm violet light and for 1310 nm telecom light.
2. A 1.0 W laser emits at 1064 nm. How many photons per second leave it?
3. At what wavelength is the photon energy exactly 1.00 eV? What colour region is that?
4. Compute N₂/N₁ at 300 K for ΔE = 0.10 eV, and state whether thermal inversion is plausible.
5. An excited state has lifetime 2.5 ns. Find A₂₁. What fraction remains excited after 5.0 ns, using exp(−t/τ)?
6. A gain medium has g = 8.0 m⁻¹ over length 0.25 m. Find the small-signal amplification factor.
7. A beam of 2.0 mW passes through an amplifier with net factor 12. Find output power, and the added power.
8. A material has N₂ − N₁ negative and absorption coefficient 30 m⁻¹. What fraction of a beam survives 0.050 m?

## Essay prompts

1. Explain, without equations first and then with one equation, why a hot object cannot be a laser medium in thermal equilibrium, however hot it gets.
2. An LED and a laser diode use similar semiconductor material. What changes in population and feedback turn one into the other?
3. Gain saturation is sometimes called a defect. Argue instead that it is what makes a stable laser output possible.

## Solutions

1. 405 nm: 1240/405 = 3.06 eV = 4.90 × 10⁻¹⁹ J. 1310 nm: 1240/1310 = 0.947 eV = 1.52 × 10⁻¹⁹ J.
2. Photon energy = 1240/1064 = 1.165 eV = 1.87 × 10⁻¹⁹ J. Rate = 1.0 / 1.87 × 10⁻¹⁹ = 5.4 × 10¹⁸ s⁻¹.
3. λ = 1240/1.00 = 1240 nm, near infrared, invisible.
4. exp(−0.10/0.0257) = exp(−3.89) = 0.020. Only 2% in the upper level; no inversion.
5. A₂₁ = 1/(2.5 × 10⁻⁹) = 4.0 × 10⁸ s⁻¹. Fraction = exp(−5.0/2.5) = exp(−2) = 0.135.
6. exp(8.0 × 0.25) = exp(2.0) = 7.4.
7. Output = 24 mW. Added = 22 mW, supplied by the pump through the inversion.
8. exp(−30 × 0.050) = exp(−1.5) = 0.22. About 22% survives.

## Summary

Absorption raises a system by one photon energy, spontaneous emission drops it randomly, and stimulated emission drops it while copying an incoming photon exactly. Thermal equilibrium puts almost all population in the lower level, so amplification needs a pumped population inversion, N₂ > N₁. Inverted material gives exponential small-signal gain I = I₀ exp(g x), limited by saturation when the beam empties the upper level.

**What you can now do:** compute photon energies and rates, estimate thermal populations, explain inversion and pumping, and use gain coefficients for single-pass amplification.

Forward link: Topic 2 puts mirrors around the gain medium. Feedback turns an amplifier into an oscillator, selects modes, and sets threshold, coherence, and beam shape.
