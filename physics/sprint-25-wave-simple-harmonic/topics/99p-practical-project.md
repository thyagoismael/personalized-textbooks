# Practical Project — PHYS-025 Precision Pendulum and a Local Measurement of g

This project is optional and exists only for interest and embodiment. It is not an assignment, it is not evaluated or graded, it does not unlock the next sprint, and nothing from it is fed back into later material unless you voluntarily choose to discuss it.

## Goal

Build an adjustable pendulum metronome — a rigid rod with a sliding mass — calibrate its beat against length, and use it to measure local gravity to within about 1%. The instrument stays useful for timing exercises, study intervals, or music practice, and the measurement exposes the real content of simple harmonic motion: what sets the period, what does not, and how error propagates.

## Physics used

For small angles a simple pendulum obeys θ̈ = −(g/L)θ, giving T = 2π√(L/g), independent of mass and, to first order, amplitude. A physical pendulum has T = 2π√(I/(m g d)), where d is pivot-to-centre-of-mass distance, so sliding the bob changes both I and d. A mass on a spring obeys T = 2π√(m/k), your cross-check: measure k statically from stretch under known weights, then predict the period. Energy swaps between kinetic and potential each quarter cycle.

## Materials

- Light rigid rod or strip, 60–80 cm: wood, aluminium, or broom-handle section (R$0–15)
- Sliding bob of 100–300 g that clamps or wedges on the rod (R$5–15)
- Pivot bolt into a clamped support, or a knife-edge on a hard surface (R$2–8)
- Tape measure, kitchen scale, stopwatch or phone, protractor
- Hardware-shop spring, plus masses or filled water bottles as known weights (R$5–15)
- Notebook; optionally Python for fitting T² against L

## Estimated cost and time

About R$10–45, less with shop offcuts. Allow 45 minutes to build, 45 minutes for pendulum measurements, and 30 minutes for the spring cross-check and analysis.

## Safety limits

Mechanical only: no electricity in the build and no live mains. Clamp the support, keep the swing plane clear of people, pets, and phone, and secure the bob so it cannot fly off mid-swing. Stretch springs slowly with your face out of the recoil line; a loaded spring can sting an eye. Eye protection when drilling the rod.

## Steps

1. Mount the rod to swing freely in one plane with minimal pivot friction. Measure pivot to bob centre at each setting.
2. Set the bob at five positions spanning roughly 0.25–0.70 m. At each, release under 10° and time 30 oscillations, twice. Timing many cycles divides reaction-time error by 30.
3. Plot T² against L. Ideally a straight line through the origin, slope 4π²/g; fit the slope, extract g, and think about what any intercept means physically.
4. Test amplitude independence at one length: time 30 oscillations from 5°, 15°, and 30°, checking the last against T ≈ T0(1 + θ0²/16), θ0 in radians.
5. Test mass independence by adding a second bob at the same position. Then the spring: hang known masses, record stretch, get k from the slope, and compare the 0.50 kg oscillation period with 2π√(m/k).
6. Mark rod positions for 60, 90, and 120 beats per minute — one period holds two beats if you count each extreme — and verify each against the stopwatch for one minute.

## What to observe and record

Record lengths, raw timings, release angles, and masses. Record fitted slope, g with an honest uncertainty from scatter, and the amplitude and mass test results. For the spring, record stretch per mass and both k estimates. Note pivot friction: how long until amplitude halves.

## Expected results

In an equatorial town, latitude about 6.4° south, g should come out near 9.78 m/s², slightly below the standard 9.81. Length 0.50 m gives T ≈ 1.42 s; 0.25 m gives about 1.00 s. The T² against L slope should be near 4.04 s²/m. Amplitude 30° lengthens period by about 1.7%, clearly measurable over 30 cycles, while doubling bob mass should change T by less than timing error. A spring stretching 10 cm under 0.50 kg has k ≈ 49 N/m and period near 0.64 s with that mass, matching prediction within a few percent.

## Troubleshooting

A T² line missing the origin means length was measured to the wrong point on the bob, or rod mass matters at short settings; fit with an intercept and interpret it. Drifting periods mean a slipping pivot or creeping bob; tighten and mark positions. A disagreeing spring period suggests spring mass matters or coils close at the top of the swing; use a larger mass and smaller amplitude.

## Harder variation

Build a reversible Kater pendulum with two pivots and two masses, adjusting until periods about both pivots match; this removes centre-of-mass uncertainty and can push g toward 0.1% accuracy. Or remeasure g elsewhere in town and judge whether any difference exceeds your error bars.
