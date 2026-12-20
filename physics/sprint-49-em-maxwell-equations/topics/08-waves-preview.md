# Topic 8 — What Maxwell Predicts: Electromagnetic Waves

In 1865 Maxwell computed a speed from two constants measured in tabletop experiments with charges and currents — ε₀ from electrostatics, μ₀ from magnetostatics — and got a number he recognised: the measured speed of light. His conclusion deserves its fame: light is an electromagnetic wave, and the equations that describe capacitors and motors also describe optics, radio, and every wireless signal in your life. This topic previews that result: the wave equation hiding in the source-free Maxwell equations, the speed c, the structure of a plane wave, and what the next sprint (em-electromagnetic-waves) will do with it. Derivations here are sketches with the key steps shown; full treatment comes next sprint.

## Source-free equations and the wave equation

In a region with no charge and no current, ρ = 0 and J = 0, Maxwell's equations in differential form are

$$ ∇·E = 0 , ∇·B = 0 $$
$$ ∇×E = −∂B/∂t , ∇×B = μ₀ε₀∂E/∂t $$

Take the curl of Faraday's law: ∇×(∇×E) = −∂(∇×B)/∂t. Use the identity ∇×(∇×E) = ∇(∇·E) − ∇²E, with ∇·E = 0, and substitute Ampère–Maxwell for ∇×B. The result is

$$ ∇²E = μ₀ε₀ ∂²E/∂t² $$

and the identical calculation starting from Ampère–Maxwell gives ∇²B = μ₀ε₀∂²B/∂t². Each component of E and B obeys the wave equation of PHYS-028, ∇²f = (1/v²)∂²f/∂t², with

$$ v = 1/√(μ₀ε₀) $$

Insert the constants: μ₀ε₀ = (4π × 10⁻⁷)(8.854 × 10⁻¹²) ≈ 1.113 × 10⁻¹⁷ s²/m², and 1/√(that) ≈ 2.998 × 10⁸ m/s. That is c, the speed of light in vacuum, now defined exactly as 299 792 458 m/s in the SI. No optical measurement went into ε₀ or μ₀ as Maxwell knew them; the agreement was a prediction, and it unified electricity, magnetism, and optics into one theory. Hertz generated and detected radio waves in 1887, confirming that waves at other frequencies exist with the same speed and behaviour. Every radio, television, phone, and Wi-Fi signal since is applied Maxwell.

Notice the mechanism. A changing B curls E; a changing E curls B. In source-free space each field regenerates the other, and the disturbance propagates. Remove the displacement term and Ampère's law in empty space reads ∇×B = 0; the derivation collapses, no wave equation appears, and light needs a separate theory. The term added to fix a capacitor paradox is the term that makes light possible. That is the strongest argument that Maxwell's fix was not cosmetic.

## Structure of a plane wave

The simplest solution is a **plane wave**: E and B depend only on position along the propagation direction and on time, for example E = E₀cos(kz − ωt) x-hat, travelling in +z direction, with wave number k = 2π/λ and angular frequency ω = 2πf, satisfying ω = ck. Maxwell's equations then force a rigid structure:

- E, B, and the propagation direction are mutually perpendicular: the wave is **transverse**. This follows from ∇·E = 0 and ∇·B = 0; a component along propagation would need sources to begin and end on.
- E and B are in phase, reaching maxima together.
- Their magnitudes satisfy E = cB at every instant. A wave with E₀ = 300 V/m has B₀ = E₀/c = 1.0 × 10⁻⁶ T, a microtesla — small B, which is why antennas usually couple to E, though loop antennas couple to B.
- The direction of travel is given by E × B.

Energy travels with the wave. The **Poynting vector** S = (1/μ₀)E × B, in W/m², gives energy flux: power per unit area crossing a surface. For a plane wave, S points along propagation with magnitude S = EB/μ₀ = E²/(μ₀c) = ε₀cE². The ratio E/H for a plane wave in vacuum is the **impedance of free space**, Z₀ = √(μ₀/ε₀) ≈ 377 Ω, a number antenna engineers meet constantly. Sunlight at Earth's surface, roughly 1000 W/m² in clear conditions, corresponds to E_rms = √(S × Z₀) ≈ √(1000 × 377) ≈ 610 V/m, with B_rms ≈ 2.0 × 10⁻⁶ T. Large E by household standards, oscillating at 5 × 10¹⁴ Hz, which is why it heats and illuminates but does not shock.

## The spectrum is one phenomenon

Frequency is the only difference between radio waves, microwaves, infrared, visible light, ultraviolet, X-rays, and gamma rays. Wavelength λ = c/f spans from kilometres for long-wave radio to picometres for gamma rays. A 60 Hz power-line field has λ ≈ 5000 km, so near a house the fields are quasi-static and circuit theory works; the radiation from house wiring is negligible. FM radio near 100 MHz has λ ≈ 3.0 m, antenna-sized. Wi-Fi at 2.4 GHz has λ ≈ 0.125 m. Visible light near 5 × 10¹⁴ Hz has λ ≈ 600 nm. Same equations, same speed, different coupling to matter because matter has resonances at particular frequencies — molecular rotations in microwaves, electronic transitions in visible and ultraviolet, nuclear processes for gamma rays. The next sprint treats propagation, polarisation, and energy transport properly; later sprints handle reflection, refraction, and radiation from antennas.

What Maxwell does not give you is the quantum picture: light also arrives in photons of energy hf, and emission and absorption are quantised. Classical Maxwell theory predicts wave propagation, interference, and energy flux correctly at engineering scales; it fails for single-photon counting and the photoelectric effect's details. Knowing a theory's boundary is part of knowing the theory. For every calculation in this sprint and the next several, classical fields are the right tool.

> **Misconception:** "Electromagnetic waves need a medium, like sound needs air." They do not. The fields sustain each other in vacuum; the nineteenth-century ether was searched for and not found, and relativity later removed the need entirely. E and B are the disturbance; there is no material being displaced, despite the name displacement current.

> **Misconception:** "E and B in a wave take turns, one peaking while the other is zero, like energy sloshing in an LC circuit." In a travelling plane wave they peak together. The LC-like quarter-cycle offset describes standing waves and near fields of antennas, not a freely propagating wave. Energy in a travelling wave moves forward; it does not slosh in place.

## Worked checks

**Check 1 — speed from constants.** c = 1/√(μ₀ε₀) = 1/√(4π × 10⁻⁷ × 8.854 × 10⁻¹²). Product: 1.113 × 10⁻¹⁷. Square root: 3.336 × 10⁻⁹. Reciprocal: 2.998 × 10⁸ m/s. Units: μ₀ε₀ is s²/m², so its reciprocal square root is m/s. Correct.

**Check 2 — wavelength and antenna scale.** A station at f = 100 MHz: λ = c/f = 3.00 × 10⁸/1.00 × 10⁸ = 3.00 m. A quarter-wave antenna is about 0.75 m, matching the telescopic rods on portable radios. At 2.4 GHz, λ = 0.125 m and a quarter wave is about 3.1 cm, the scale of Wi-Fi antenna elements inside a router.

**Check 3 — field from intensity.** A transmitter produces S = 10 W/m² at some point (a strong signal, for scale). E_rms = √(S Z₀) = √(10 × 377) ≈ 61 V/m. B_rms = E_rms/c ≈ 2.0 × 10⁻⁷ T. Check with S = E_rms B_rms/μ₀ = 61 × 2.0 × 10⁻⁷/(4π × 10⁻⁷) ≈ 9.7 W/m², matching within rounding. Energy density u = S/c ≈ 3.3 × 10⁻⁸ J/m³: even strong radio fields store very little energy per volume; their effect comes from continuous flow, not stored amount.

## Calculation exercises

1. Compute c from ε₀ = 8.854 × 10⁻¹² and μ₀ = 4π × 10⁻⁷, showing the product μ₀ε₀ and its square root.
2. Find λ for f = 60 Hz, 1.0 MHz, 100 MHz, 2.4 GHz, and 5.0 × 10¹⁴ Hz. For each, name a familiar system or band.
3. A plane wave has E₀ = 150 V/m. Find B₀ and the time-averaged intensity S_avg = E₀²/(2Z₀) with Z₀ = 377 Ω.
4. Sunlight intensity at the top of the atmosphere is about 1360 W/m². Find E_rms and B_rms.
5. A wave travels in +x direction with E along +y. State the direction of B, using E × B along propagation.
6. Show that if the displacement term were absent, the source-free equations would give ∇²E = 0 instead of a wave equation. What would that mean physically for a disturbance in empty space?
7. A laser pointer outputs 1.0 mW into a beam of cross-section 1.0 mm². Find S in the beam and E_rms. Compare E_rms with sunlight's roughly 610 V/m at ground level.
8. An antenna must be about λ/2 long for efficient radiation. Estimate the length for f = 7.0 MHz (amateur radio) and for f = 900 MHz (mobile phone band). Comment on phone antenna design.

## Essay prompts

1. Maxwell got the speed of light from constants measured with charges and currents. Why was that agreement such strong evidence that light is electromagnetic, rather than a coincidence? What further predictions did it make, and who confirmed them?
2. Trace the mechanism of wave propagation in words: how do Faraday's law and the Ampère–Maxwell law regenerate each other's fields in empty space? Where exactly does the argument fail without displacement current?
3. Radio waves and gamma rays obey the same equations. Explain why they interact so differently with matter and with the human body, using frequency, wavelength, and resonance. Why is "radiation" a misleading single word for both?

## Solutions

1. μ₀ε₀ = 4π × 10⁻⁷ × 8.854 × 10⁻¹² ≈ 1.113 × 10⁻¹⁷ s²/m². √(μ₀ε₀) ≈ 3.336 × 10⁻⁹ s/m. c = 1/(3.336 × 10⁻⁹) ≈ 2.998 × 10⁸ m/s.
2. λ = c/f: 60 Hz → 5.0 × 10⁶ m (power grid, quasi-static); 1.0 MHz → 300 m (AM radio); 100 MHz → 3.0 m (FM radio); 2.4 GHz → 0.125 m (Wi-Fi); 5.0 × 10¹⁴ Hz → 6.0 × 10⁻⁷ m = 600 nm (visible light, orange).
3. B₀ = E₀/c = 150/3.00 × 10⁸ = 5.0 × 10⁻⁷ T. S_avg = 150²/(2 × 377) = 22500/754 ≈ 30 W/m².
4. E_rms = √(1360 × 377) ≈ 716 V/m. B_rms = 716/3.00 × 10⁸ ≈ 2.4 × 10⁻⁶ T.
5. E × B must point along +x with E along +y, so B is along +z: y-hat × z-hat = x-hat.
6. Without displacement current, source-free Ampère reads ∇×B = 0. Curl of Faraday: ∇×(∇×E) = −∂(∇×B)/∂t = 0, and with ∇·E = 0 this gives ∇²E = 0, Laplace's equation — a static constraint, not propagation. A disturbance could not sustain itself or travel; fields in empty space would be frozen patterns set by distant sources, with no waves and no light as an electromagnetic phenomenon.
7. S = P/A = 1.0 × 10⁻³/1.0 × 10⁻⁶ = 1000 W/m², about full sunlight intensity, concentrated in a millimetre beam. E_rms = √(1000 × 377) ≈ 610 V/m, the same as ground-level sunlight. The laser is not stronger per area than sunshine; it is coherent and collimated, which is why it stays a spot over distance.
8. λ at 7.0 MHz ≈ 43 m, half-wave ≈ 21 m — a wire across a yard. At 900 MHz, λ ≈ 0.33 m, half-wave ≈ 0.17 m, still longer than a phone; real phone antennas use folded, loaded, and chassis-radiating designs to fit, accepting efficiency trade-offs. Antenna size is set by wavelength, not by fashion.

## Summary

Source-free Maxwell equations imply wave equations for E and B with speed c = 1/√(μ₀ε₀) ≈ 2.998 × 10⁸ m/s: light is an electromagnetic wave. Plane waves are transverse, with E and B in phase, E = cB, energy flux S = (1/μ₀)E × B, and vacuum impedance Z₀ ≈ 377 Ω. You can now derive the wave speed, convert frequency and wavelength across the spectrum, and compute field amplitudes from intensity. Forward: the next sprint, em-electromagnetic-waves, develops propagation, polarisation, energy, and momentum of these waves in detail.
