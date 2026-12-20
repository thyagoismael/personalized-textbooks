# Topic 1 — Phase, Path Difference, and Superposition

Shine two identical red LEDs through two pinholes onto a wall and, with ordinary LEDs, you mostly get two overlapping spots. Replace them with one source split into two paths and the overlap can show bright and dark bands. The light did not change colour or power. What changed is the relation between the waves. **Interference** is the addition of two or more waves with a stable phase relation, producing places where they reinforce and places where they cancel. Geometric optics from PHYS-054 traced rays and ignored this. Here the wave nature is the whole point, and it is also a measuring tool: a shift of one band can mean a movement of a few hundred nanometres.

## Waves, phase, and optical path

A **wavefront** is a surface where the wave has the same phase, for example all crests. The **phase** of a wave at a point says where it is in its cycle: crest, zero crossing, trough, and so on. Phase is measured in radians or in cycles. One full cycle is 2π radians. A convenient model for the electric field of a light wave travelling in the x direction is:

$$ E(x, t) = E₀ cos(kx − ωt + φ₀) $$

Here E₀ is the **amplitude**, the maximum field. The **wavenumber** k = 2π ÷ λ, where λ is the **wavelength**. The **angular frequency** ω = 2πf, where f is frequency. The constant φ₀ is the initial phase. You do not need to track the electric field direction for most of this sprint. You need phase differences.

The **optical path length** of a segment is the refractive index n times the geometric length L:

$$ optical path = nL $$

It is the distance light would travel in vacuum in the same time. In glass with n = 1.50, a 10 mm slab has optical path 15 mm. Phase accumulates according to optical path, not ruler length alone. The **path difference** Δ is the difference in optical path between two routes to the same point. The resulting **phase difference** δ is:

$$ δ = 2π Δ ÷ λ₀ $$

where λ₀ is the vacuum wavelength. Check units: Δ and λ₀ are both lengths, so δ is dimensionless, as a phase in radians must be. Limiting case: Δ = 0 gives δ = 0, waves arrive in step. Δ = λ₀ gives δ = 2π, also in step, one full cycle later. Δ = λ₀ ÷ 2 gives δ = π, exactly out of step.

A useful mental picture is two ropes shaken in rhythm. The analogy is limited, because light needs no medium, but phase arithmetic is the same. What matters is not how far each wave travelled in absolute terms. Only the difference, measured in wavelengths, decides the result at the meeting point.

## Superposition and intensity

The **principle of superposition** says the total field is the sum of the individual fields, as long as the medium responds linearly, which air and glass do at ordinary intensities. Fields add. Intensities do not simply add, because intensity is proportional to the square of the total field. That square is where interference lives.

Take two waves of equal amplitude E₀ arriving with phase difference δ. Adding them gives a wave of amplitude 2E₀ cos(δ ÷ 2). If I₀ is the intensity from one wave alone, the total intensity is:

$$ I = 4 I₀ cos²(δ ÷ 2) = 2 I₀ (1 + cos δ) $$

Check the cases. δ = 0: I = 4I₀. Two waves in step give four times the intensity of one, not twice, because amplitude doubled and intensity goes as amplitude squared. δ = π: I = 0, complete cancellation. δ = π ÷ 2: I = 2I₀, the same as adding intensities. Averaged over all δ, cos δ averages to zero and the mean is 2I₀. Energy is not created or destroyed. It is redistributed: bright places get more, dark places get less, total power is conserved. This check kills many wrong explanations.

**Constructive interference** occurs when Δ = mλ₀, with m = 0, ±1, ±2, and so on. The integer m is the **order**. **Destructive interference** occurs when Δ = (m + 1/2)λ₀. Between these extremes intensity varies smoothly as cos². There is no sharp boundary between bright and dark in a two-beam pattern, only a sinusoidal variation.

If amplitudes differ, cancellation is incomplete. With amplitudes E₁ and E₂, maximum intensity is proportional to (E₁ + E₂)² and minimum to (E₁ − E₂)². Unequal beams give grey minima, not black. This matters in thin films, where the two reflections often have different strengths, and in any real instrument where one arm loses more light than the other.

## Where phase differences come from

Phase differences arise three ways in this sprint. First, different geometric path lengths, as in the double slit. Second, different refractive indices along the paths, as when one beam crosses a glass plate or a gas cell. Third, reflection itself can add a phase change of π, covered in Topic 5. Keep a ledger: for each route, sum nL over segments, add any reflection phase shifts converted to path, then subtract.

Polarisation also matters. Only the components of the electric fields along the same direction interfere. Two beams with perpendicular polarisations produce no fringes, however perfect their phase relation. The formula above assumes parallel polarisation, same frequency, and a phase difference that stays fixed during the measurement. Topic 4 examines what happens when that last condition fails.

> **Misconception:** "Dark fringes mean light was destroyed, so interference violates energy conservation." Wrong. The average intensity over a full fringe period equals the sum of the separate intensities. Dark bands are paid for by bright bands at 4I₀. If you block one beam, the pattern vanishes and the dark places light up to I₀, which looks odd until you count total power over the whole screen.

## Reading a phase ledger in practice

Before any calculation in this sprint, write three columns: route, optical path, extra phase. Fill one row per beam. Subtract the rows. Convert the difference to wavelengths. Only then decide bright or dark. This thirty-second habit prevents the two dominant errors: forgetting a factor of two on a round trip, and forgetting a reflection flip. It also exposes missing information. If a problem does not state the medium on each side of a film, the ledger cannot be closed, and the correct response is to state the assumption, not to guess silently. In engineering drawings the same ledger appears as an optical path budget, reviewed like a money budget, because a micrometre of unbudgeted glass is several fringes of surprise. Treat phase as accounting. The physics is exact; errors enter through bookkeeping, and bookkeeping can be checked line by line by another person. That checkability is a large part of why interferometry is trusted for calibration work.

## Worked examples

**Example 1 — phase from path.** Two beams of λ₀ = 550 nm differ in optical path by 1.65 μm. Find δ and the type of interference. Δ ÷ λ₀ = 1650 nm ÷ 550 nm = 3. So δ = 6π, equivalent to 0. Constructive, order m = 3. Check magnitude: a micrometre-scale path difference is a few wavelengths of visible light. Correct scale for interferometry.

**Example 2 — glass plate.** One beam crosses 20 μm of glass, n = 1.50, the other crosses 20 μm of air, n ≈ 1.00. Extra optical path: (1.50 − 1.00) × 20 μm = 10 μm. For λ₀ = 500 nm, that is 20 wavelengths. The pattern shifts by 20 fringes. Check: a plate only 20 μm thick, thinner than a hair, shifts the pattern by 20 whole bands. This is why interferometers measure thickness and index so well, and why dust and thermal expansion ruin naive setups.

**Example 3 — unequal beams.** Beam intensities alone are 9 units and 1 unit. Amplitudes are proportional to 3 and 1. Maximum intensity ∝ (3 + 1)² = 16. Minimum ∝ (3 − 1)² = 4. The minima are a quarter as bright as the maxima. Check limiting case: equal beams give minimum 0; one beam zero gives constant intensity, no fringes. Both match the formula.

## Calculation exercises

1. Two beams, λ₀ = 600 nm, have path difference 900 nm. Find δ in radians and state constructive, destructive, or in between.
2. What path difference gives the first destructive minimum for λ₀ = 450 nm? Give the next two as well.
3. One beam crosses 15 μm of material with n = 1.40 while the other crosses air. Find the extra optical path and the fringe shift at λ₀ = 560 nm.
4. Two equal beams each give intensity 2.0 W/m² alone. Find maximum, minimum, and average total intensity.
5. Beam amplitudes are in ratio 2:1. Find the ratio of maximum to minimum intensity.
6. A path difference changes by 0.25λ₀. By how much does δ change? If the point was at a maximum, what is the new intensity as a fraction of maximum?
7. Light of λ₀ = 633 nm travels 3.00 mm in glass, n = 1.52, and the same geometric distance in air in the other arm. Find Δ and Δ ÷ λ₀.
8. A gas cell 10 cm long changes index by 0.00030 when filled. Find the optical path change and fringe shift at λ₀ = 600 nm.

## Essay prompts

1. Explain to a sceptical technician why blocking one beam can make a dark band brighter, without violating energy conservation. Use numbers.
2. Phase is not directly visible; only intensity is. Explain how that single fact shapes the design of every interferometer in this sprint.
3. Two beams have perpendicular polarisations and a fixed path difference. Predict the screen pattern and explain using field components.

## Solutions

1. Δ ÷ λ₀ = 1.5, so δ = 3π, equivalent to π. Destructive.
2. λ₀ ÷ 2 = 225 nm; then 675 nm and 1125 nm.
3. Extra path = 0.40 × 15 μm = 6.0 μm. Shift = 6000 ÷ 560 ≈ 10.7 fringes.
4. Maximum 4 × 2.0 = 8.0 W/m². Minimum 0. Average 4.0 W/m², the sum of the separate intensities.
5. Amplitudes 2 and 1: maximum ∝ 9, minimum ∝ 1. Ratio 9:1.
6. δ changes by 2π × 0.25 = π ÷ 2. New intensity fraction cos²(π ÷ 4) = 0.50 of maximum.
7. Δ = 0.52 × 3.00 mm = 1.56 mm. Δ ÷ λ₀ = 1.56 × 10⁻³ ÷ 633 × 10⁻⁹ ≈ 2460 wavelengths.
8. Path change = 0.10 m × 0.00030 = 30 μm. Shift = 30,000 nm ÷ 600 nm = 50 fringes.

## Summary

Interference is field addition with a stable phase relation. Phase difference is set by optical path difference in units of the vacuum wavelength: δ = 2πΔ ÷ λ₀. Constructive interference needs Δ = mλ₀; destructive needs Δ = (m + 1/2)λ₀. Equal beams give I = 4I₀ cos²(δ ÷ 2), with energy redistributed, not created. Unequal beams leave grey minima. Reflection phase shifts and polarisation must enter the ledger.

**What you can now do:** convert path differences to phase, predict bright and dark conditions, compute fringe shifts from glass or gas, and check energy conservation over a pattern.

Forward link: Topic 2 applies this ledger to Young's double slit, where geometry alone creates a path difference that varies across a screen.
