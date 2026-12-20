# Practical Project — PHYS-076 The Falling Accelerometer

Optional, for interest only: not an assignment, not evaluated or graded, does not unlock the next sprint, not fed back unless you discuss it.

## Goal

Show with your own measurements that a freely falling object is in an inertial frame — an accelerometer reads zero in free fall and 9.8 m/s² at rest — and compute the clock-rate (gravitational redshift) budget that the same physics implies for GPS satellites.

## Physics used

Weight is a normal force, not gravity itself. An accelerometer measures proper acceleration: deviation from free fall. At rest on Earth it reads g upward; in free fall, zero. Universality: the reading in free fall is zero regardless of the falling object's composition. Clock rates differ by Δτ/τ = ΔΦ/c² ≈ gh/c² near Earth, about 1.1 × 10⁻¹⁶ per metre.

## Materials

Smartphone with a free accelerometer-logging app (battery only), a padded box or thick cushion, a soft landing surface (bed, sofa, pile of blankets), tape measure, notebook. Optional: a bathroom scale and a lift/elevator in a public building. Cost R$ 0 if the phone is already owned.

## Estimated cost and time

R$ 0; about 1 hour including analysis.

## Safety limits

Battery-powered phone only; no mains equipment, no heights above about 1.5 m, drop only onto soft padding, never over people or hard floors, and secure the phone inside padding so it cannot bounce out. If there is any risk to the phone, do the simulation-only version in step 5 instead. Do not interfere with any building lift; ride it normally or skip that part.

## Procedure

1. Record the accelerometer at rest on a table for 10 s. Note the magnitude: it should read about 9.8 m/s², directed upward in the phone's coordinates, even though the phone is not moving. Explain this in your notebook before continuing.
2. Secure the phone inside the padded box, start logging, and drop the box from about 1.0–1.5 m onto the soft surface. Repeat three times. Examine the trace: during the fall (about 0.45–0.55 s) the magnitude should fall near zero; at impact it spikes.
3. Measure the drop height h and the near-zero interval duration t from the log. Check t against √(2h/g). Estimate your timing uncertainty from the sampling rate.
4. Optional lift test: stand on a bathroom scale in a lift and note readings as it starts and stops. Convert reading changes to lift acceleration: a = g(reading/rest reading − 1). Compare with the equivalence-principle expectation that starting upward feels like increased gravity.
5. Calculation part: using Δτ/τ = gh/c², compute the rate difference between clocks 1 m, 100 m, and 10 km apart in height, and reproduce the GPS budget: gravitational gain about +45.7 μs/day, kinematic loss about −7.2 μs/day, net about +38.5 μs/day. Convert the net to a ranging error per day.
6. Simulation alternative or extension: in a spreadsheet or Python, simulate two balls dropped 10 m apart horizontally near Earth, each accelerating toward Earth's centre, and plot their separation over 10 s of fall. Confirm the tidal convergence of about 1.5 × 10⁻⁵ m/s² relative acceleration.

## Observe and record

Rest reading, free-fall reading, impact spike, fall duration versus prediction, lift scale readings, and the clock-budget numbers. Note any deviation of the free-fall reading from zero and its likely cause (air drag on the box, rotation, sensor noise).

## Expected results

Rest: about 9.8 m/s². Free fall: near 0, typically within a few tenths of m/s² for a light padded box because of air drag. Fall time from 1.25 m: √(2 × 1.25/9.8) ≈ 0.51 s. Clock budget as in step 5; uncorrected GPS ranging error about 11.5 km/day.

## Troubleshooting

Free-fall reading well above zero: the box is light and draggy — add mass inside the padding (a book) so gravity dominates drag, and drop from a little higher onto softer padding. No clear zero interval: increase the logging rate in the app, or drop from 1.5 m. Axes confusing: use the vector magnitude, which is orientation-independent.

## Harder variation

Estimate an upper bound on η from your own data: if two different objects (phone box versus a denser padded object with a second phone, or sequential drops) fall with durations agreeing to Δt, convert that to a bound on Δa/a ≈ 2Δt/t and compare with MICROSCOPE's 10⁻¹⁵. The gap between a kitchen-table bound (perhaps 10⁻²) and the satellite bound is the measure of three centuries of experimental art.
