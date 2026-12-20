# Practical Project — PHYS-098 Simulating Rotation Curves, Expansion, and False Alarms

Optional, for interest only: not an assignment, not evaluated or graded, does not unlock the next sprint, not fed back unless you discuss it.

## Goal

Use a battery-powered device to simulate three frontier signatures: a flat galaxy rotation curve requiring an extended dark halo, an accelerating cosmic expansion history, and the look-elsewhere effect that turns local 3σ fluctuations into expected false alarms.

## Physics used

Circular orbit speed v² = GM(r)/r, so enclosed mass M(r) = v²r/G; flat v implies M(r) growing linearly with r. Expansion: matter density dilutes as a⁻³, a cosmological constant does not dilute, and acceleration begins when matter density falls to twice the constant density. False alarms: scanning N independent windows each with false-alarm probability p gives probability 1 − (1 − p)ᴺ of at least one fluctuation.

## Materials

Battery-powered phone, tablet, or laptop with a spreadsheet or Python; notebook. No mains power, no external hardware, no purchases.

## Estimated cost and time

No cost; 1–2 hours. Run the device on battery throughout.

## Safety limits

None beyond ordinary screen use and normal battery care. Stop if the device becomes hot; do not charge while working, to keep the setup battery-only.

## Procedure

1. Rotation curve: tabulate radius r from 2 to 30 kpc. Model A, mass concentrated within 5 kpc: fix v = 220 km/s at 5 kpc and let v fall as 1/√r beyond. Model B, flat curve: v = 220 km/s at all radii. Compute enclosed mass M(r) = v²r/G for both, in solar masses, and plot v and M against r.
2. Expansion: tabulate scale factor a from 0.1 to 2.0. Compute matter density in units of today's critical density, 0.315a⁻³, and dark energy density, 0.685. Mark equality (a ≈ 0.77) and the acceleration threshold where matter density equals twice the constant (a ≈ 0.61). Convert both to redshift z = 1/a − 1.
3. False alarms: simulate 2000 windows of Gaussian noise, repeat the whole scan 200 times, and record how often at least one window exceeds 3σ in the positive direction. Compare the fraction with 1 − (1 − 0.00135)²⁰⁰⁰ ≈ 0.93.
4. Vary one input in each part — rotation speed, ΩΛ, or number of windows — and record how the conclusion changes.

## Observe and record

The mass ratio between models at 30 kpc; the redshifts of equality and acceleration; the simulated false-alarm fraction versus the formula; which conclusions are robust and which are input-sensitive.

## Expected results

Model B encloses about six times the mass of Model A at 30 kpc. Equality falls near z ≈ 0.30 and acceleration near z ≈ 0.63. Almost every 2000-window scan contains a local 3σ fluctuation somewhere, showing why global significance is the meaningful number.

## Troubleshooting

Masses off by powers of ten: check kpc-to-metres conversion (1 kpc ≈ 3.09 × 10¹⁹ m) and solar-mass conversion. False-alarm fraction far from prediction: confirm the threshold is one-sided 3σ (p ≈ 0.00135), not two-sided.

## Harder variation

Add a third rotation model with mass density falling as 1/r² (an isothermal halo) and show it also gives a flat curve. For expansion, repeat with w = −0.9, so dark energy density scales as a⁻⁰·³, and find how equality and acceleration redshifts shift. For false alarms, impose a 5σ threshold and compute how many windows are needed before a false alarm becomes likely.
