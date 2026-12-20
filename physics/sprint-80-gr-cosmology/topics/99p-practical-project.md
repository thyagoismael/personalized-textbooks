# Practical Project — PHYS-080 Modelling the Expansion History

Optional, for interest only: not an assignment, not evaluated or graded, does not unlock the next sprint, not fed back unless you discuss it.

## Goal

Numerically integrate the Friedmann equation for several model universes, and compare their age, expansion history, and distance–redshift relation. See directly how matter, radiation, and dark energy each shape a(t).

## Physics used

Flat models: H² = H₀² [Ω_r a⁻⁴ + Ω_m a⁻³ + Ω_Λ], with da/dt = aH. Redshift 1 + z = 1/a. Lookback time and comoving distance are integrals over a: t = ∫ da/(aH) and χ = ∫ c da/(a²H), taken between emission and today. Battery-only computation: a phone or laptop on battery, no mains-powered equipment, no telescope required.

## Materials

Computer or phone with Python or a spreadsheet (R$ 0); notebook. Optional: graph paper.

## Estimated cost and time

R$ 0; 2–3 hours.

## Safety limits

None beyond ordinary screen use. Battery-only: charge beforehand if you want to mirror the constraint strictly; no electrical experiments of any kind.

## Procedure

1. Set H₀ = 70 km/s/Mpc. For ΛCDM (Ω_m = 0.315, Ω_Λ = 0.685, Ω_r = 9 × 10⁻⁵), integrate da/dt from a small value (say 10⁻⁶) to a = 1 in small steps, recording t(a). Confirm the age is about 13.8 Gyr.
2. Repeat for flat matter-only (Ω_m = 1) and flat radiation-only toy models. Confirm ages near 9.3 Gyr and 7.0 Gyr respectively for the same H₀, matching Topics 3–4.
3. For ΛCDM, tabulate lookback time and comoving distance at z = 0.5, 1, 2, 6, and 1090. Compare with values quoted in Topic 2 (z = 1: lookback about 7.8 Gyr, comoving distance about 3,300 Mpc).
4. Compute luminosity distance d_L = (1 + z)χ at those redshifts and the distance modulus μ = 5 log₁₀(d_L/10 pc). Plot μ against z for ΛCDM and matter-only; find where they differ by 0.3 magnitudes — the supernova acceleration signal scale.
5. Vary Ω_Λ from 0 to 0.9 (keeping flatness) and record age and q₀. How sensitive is the age to Ω_Λ?
6. Optional: add curvature Ω_k = ±0.05 and observe how distances change; relate to the CMB flatness constraint.

## Observe and record

Ages of the three models; lookback and distance tables; the μ–z plot difference; sensitivity of age to Ω_Λ; any numerical difficulties near a ≈ 0 and how step choice affects them.

## Expected results

ΛCDM age ≈ 13.8 Gyr, matter-only ≈ 9.3 Gyr; ΛCDM supernovae at z ≈ 0.5 are a few tenths of a magnitude fainter than matter-only predictions; distances at high z approach the particle-horizon limit near 14,000 Mpc comoving.

## Troubleshooting

Age far from 13.8 Gyr: check units — convert H₀ to inverse gigayears first (1/H₀ ≈ 14.0 Gyr). Integration blowing up at small a: start at larger a or use logarithmic steps in a. Distances too small: confirm the a² in the denominator of the χ integral.

## Harder variation

Implement w ≠ −1 dark energy (ρ ∝ a⁻³⁽¹⁺ʷ⁾) for w = −0.9 and −1.1, and compare μ–z curves. How precise must supernova magnitudes be to distinguish these from Λ? Relate your answer to why w measurement is hard.
