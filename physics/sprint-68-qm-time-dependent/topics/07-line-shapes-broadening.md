# Topic 7 — Line Shapes: Lifetimes, Collisions, and Doppler Broadening

No spectral line is infinitely sharp. Measure a laser's absorption in a gas cell with enough resolution and the line has a profile: a peak with wings, a width, a shape that encodes the physics of the sample. Astronomers read temperatures and pressures from line shapes of stars they will never touch. Engineers fight broadening when they want selectivity and exploit it when they want to absorb sunlight across a band. This topic separates the broadening mechanisms and gives each a number.

## Natural broadening: lifetime sets a floor

An excited state with lifetime τ does not emit a pure sine wave; it emits a wave train that decays as exp(−t/(2τ)) in amplitude. Fourier analysis of a decaying wave train gives a spread of frequencies: a **Lorentzian** profile centred at ω₀ with full width at half maximum, in angular frequency, Δω = 1/τ (for a stable lower state; generally the sum of both levels' decay rates). In ordinary frequency, Δf = 1/(2πτ). This **natural linewidth** is the floor no instrument can beat for that transition, another face of energy-time uncertainty: ΔE · τ is of order h/(2π).

Numbers: τ = 10 ns gives Δf ≈ 16 MHz. Against an optical frequency near 5×10¹⁴ Hz, the relative width is 3×10⁻⁸ — sharp, but enormously wider than a clock transition with τ = 1 s, whose natural width is near 0.16 Hz. That contrast is why clocks use forbidden transitions (Topic 6) and why allowed lines, for all their brightness, make poor frequency references.

The Lorentzian shape matters in its wings: intensity falls only as 1/(Δω)² far from centre. Lorentzian wings from strong lines contaminate neighbouring weak lines in dense spectra and limit filter isolation in optical communications.

## Collisional (pressure) broadening

Collisions interrupt the phase of emission and shift levels during encounters. Each interruption shortens the coherent wave train, widening the Lorentzian: width grows in proportion to collision rate, hence to pressure. At atmospheric pressure, typical optical lines broaden to gigahertz scale, roughly 10⁹–10¹⁰ Hz, dwarfing natural widths. Reduce pressure in a discharge lamp and lines sharpen; raise it in a high-pressure sodium lamp and the yellow line broadens into a band, improving colour rendering at the cost of spectral purity. Pressure broadening is homogeneous: every atom experiences the same statistical environment, so the whole line widens uniformly and saturates uniformly.

## Doppler broadening: motion spreads the centre

Atoms in a gas move with a Maxwell distribution of velocities. An atom moving toward the light sees it Doppler-shifted; resonance occurs at a shifted laboratory frequency. Each velocity class absorbs at its own frequency, so the line becomes a map of the velocity distribution: a **Gaussian** profile with width set by temperature and mass. The full width at half maximum in frequency is:

$$ Δf_D = (f₀/c) √(8 ln2 · kT/m) $$

For sodium vapour at 500 K, f₀ = 5.09×10¹⁴ Hz, m = 23 atomic mass units: the thermal speed factor √(kT/m) ≈ 425 m/s, giving Δf_D near 1.7 GHz. Doppler width usually dominates natural width in gases at moderate temperature — by a factor near 100 in this example. It is **inhomogeneous** broadening: different atoms contribute to different parts of the line, so a narrow laser burns a hole in the profile by saturating only one velocity class. **Hole burning** and saturated-absorption spectroscopy exploit exactly this to recover sub-Doppler resolution.

Cooling attacks Doppler width directly. Laser-cooled atoms at 100 μK have thermal speeds near centimetres per second and Doppler widths in kilohertz. Cold-atom clocks and interferometers exist because broadening was engineered away.

## Other broadenings and the Voigt profile

Real lines combine mechanisms. Convolution of Gaussian (Doppler) and Lorentzian (natural plus collisional) gives the **Voigt profile**, the workhorse of spectroscopy fitting: Gaussian core, Lorentzian wings. Additional contributions include transit-time broadening (atoms crossing a finite beam), power broadening from Topic 3, and inhomogeneous broadening in solids from site-to-site variation — the reason rare-earth lines in glass are broad bands while the same ions in a good crystal are sharp. Instrumental broadening from the spectrometer itself must be deconvolved before any physics is claimed; a measured width is an upper bound on the true width until the instrument function is removed.

Line shape is also a diagnostic. Width gives temperature (Doppler) or pressure (collisional). Shape distinguishes homogeneous from inhomogeneous. Shifts give density and fields. A spectrum is a remote sensor reading, and this topic is its calibration theory.

> **Misconception:** A broader line means a stronger transition. No. Integrated area measures strength; width measures lifetime, collisions, or motion. Broadening spreads the same area thinner and lowers peak absorption.

## Measuring a line shape honestly

A measured profile is the true profile convolved with the instrument function. Extracting physics therefore requires either an instrument much narrower than the line or a careful deconvolution with a measured instrument response. Fitting a Voigt profile returns Gaussian and Lorentzian widths separately; their ratio tells whether Doppler or collisional broadening dominates, and their values give temperature and pressure. Systematic errors hide in baselines, neighbouring lines' wings, and saturation of strong lines, whose flat-topped cores mimic broadening. Good spectroscopy is as much bookkeeping as physics: record pressure, temperature, path length, and instrument settings with every spectrum, or the numbers cannot be trusted later. The same discipline applies to any measurement in this course — a width without conditions is an anecdote.

## Check yourself

Give the natural width formula and its origin in the decaying wave train. Contrast homogeneous and inhomogeneous broadening with one example each. Why does Doppler width dominate in a hot gas, and how is it beaten?

## Worked examples

**Example 1 — Natural width.** τ = 16 ns (sodium). Δf = 1/(2πτ) ≈ 1.0×10⁷ Hz = 10 MHz. Relative to f₀ = 5.09×10¹⁴ Hz, that is 2×10⁻⁸.

**Example 2 — Doppler width scaling.** Same sodium line at 500 K has Δf_D ≈ 1.7 GHz. Cooling to 5 K (factor 100 in T) cuts width by √100 = 10, to 170 MHz. Cooling to 50 mK cuts by 100 from the 500 K value, to 17 MHz, comparable to natural width. Temperature is a width knob with square-root leverage.

**Example 3 — Pressure estimate.** If collision rate at 1 atm is near 10¹⁰ /s, collisional width is of order rate/(2π) ≈ 1.6 GHz. At 0.01 atm it falls to 16 MHz, near natural width. Low-pressure lamps are spectrally pure for this reason.

## Calculation exercises

1. τ = 5.0 ns. Natural linewidth in Hz and relative to f₀ = 6.0×10¹⁴ Hz?
2. A clock transition has τ = 0.50 s. Natural width? Why is this attractive despite weak emission?
3. Hydrogen at 300 K, Lyman-alpha f₀ = 2.47×10¹⁵ Hz, m = 1 u. Estimate Doppler FWHM using the given formula.
4. A line's Doppler width is 2.0 GHz at 400 K. At what temperature is it 1.0 GHz, same gas?
5. Collisional width is 3.0 GHz at 2.0 atm. Estimate width at 0.10 atm and state the assumption.
6. Both levels decay: τ_upper = 10 ns, τ_lower = 20 ns. Estimate total natural width using Δω = 1/τ_upper + 1/τ_lower.
7. Peak absorption halves when a line broadens at constant area. What happens to width, roughly, for a fixed shape?
8. An instrument has resolution 50 MHz; measured width is 52 MHz. Can you claim a natural width near 10 MHz? What must be done?

## Essay prompts

1. Explain natural broadening from the decaying wave train, and connect it to energy-time uncertainty without invoking measurement disturbance.
2. Homogeneous versus inhomogeneous broadening: definitions, examples, and how hole burning distinguishes them experimentally.
3. A spectrum as remote sensing: how line width and shape yield temperature and pressure of a distant gas.

## Solutions

1. Δf = 1/(2π × 5.0×10⁻⁹) ≈ 32 MHz; relative width ≈ 5.3×10⁻⁸.
2. Δf ≈ 0.32 Hz. Extreme narrowness gives precise frequency definition; weak signal is the price, paid with many atoms and long interrogation.
3. √(8 ln2 · kT/m): kT = 4.14×10⁻²¹ J, m = 1.67×10⁻²⁷ kg, √(kT/m) ≈ 1575 m/s; times √(8 ln2) ≈ 2.355 gives 3710 m/s. Δf = f₀ × 3710/3.00×10⁸ ≈ 3.1×10¹⁰ Hz = 31 GHz.
4. Width ∝ √T, so halving width needs T/4 = 100 K.
5. Width ∝ pressure: 0.15 GHz, assuming binary collisions and no other broadening.
6. Δω = 1.0×10⁸ + 5.0×10⁷ = 1.5×10⁸ rad/s; Δf = Δω/(2π) ≈ 24 MHz.
7. Area fixed and shape fixed: width roughly doubles.
8. No. Deconvolve the instrument function first; measured width is dominated by the instrument.

Essay guidance: (1) Finite wave train Fourier-transforms to Lorentzian width 1/τ. (2) Homogeneous: all atoms same width, saturates uniformly; inhomogeneous: velocity or site classes, hole burning possible. (3) Doppler width gives T and mass, collisional width gives pressure, Voigt fit separates them.

## Numbers to remember

Natural width: 16 MHz for a 10 ns lifetime, 0.16 Hz for a 1 s lifetime. Doppler width: gigahertz for visible lines in room-temperature gases, kilohertz for laser-cooled atoms. Collisional width: gigahertz near atmospheric pressure, megahertz at a hundredth of an atmosphere. Instrument widths must be smaller than the line or deconvolved. With these anchors you can look at any quoted linewidth and immediately ask which mechanism owns it — the first question of competent spectroscopy.

## Summary

Every line has a shape. Lifetime imposes a Lorentzian natural width Δf = 1/(2πτ). Collisions widen the Lorentzian with pressure. Thermal motion imposes a Gaussian Doppler width, usually dominant in gases and removable by cooling or sub-Doppler methods. The Voigt profile combines them, and line shape doubles as a diagnostic of temperature and pressure.

**What you can now do:** estimate natural, collisional, and Doppler widths and choose conditions for sharp or broad lines. Next, Topic 8 assembles rates, inversion, and saturation into working devices: lasers, amplifiers, and driven qubits.
