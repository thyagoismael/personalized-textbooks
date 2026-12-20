# Practical Project — PHYS-007 The Damped Pendulum and Its Equation

This project is optional, for interest and embodiment only: a way to watch a differential equation decay in front of you. It is not an assignment, is not evaluated or graded, does not unlock the next sprint, and is not fed back into your course unless you voluntarily choose to discuss it.

## Goal

Build a simple pendulum, film its swing as it dies away, and extract the numbers defining its equation: natural frequency, damping coefficient, and the exponential envelope bounding the motion. Fit the amplitude decay, compare period with theory, then drive it with small periodic nudges to feel resonance. The artifact is a data table and graph connecting the characteristic equation to a weight on a string.

## Physics used

Second-order linear ODEs: θ′′ + 2ζω₀θ′ + ω₀²θ = 0 for the small-angle damped pendulum. The characteristic equation and its complex roots, real part giving decay, imaginary part oscillation frequency. Exponential amplitude envelope A(t) = A₀ e^(−ζω₀t) and logarithmic decrement between peaks. The envelope itself obeys the first-order equation dA÷dt = −kA, like cooling and RC discharge. Driven oscillation and resonance: response peaks when driving matches natural frequency, sharpness set by damping.

## Materials

- String, fishing line, or thin cord, about 1.5 m, R$ 0–5.
- Compact heavy bob: large nut, padlock, small bag of coins or sand, R$ 0–10.
- Support: door frame, broom handle across two chairs, or a hook, free.
- Tape measure; protractor or phone angle app for release angle.
- Phone for video and stopwatch; slow motion helps but is not required.
- Graph paper or spreadsheet/Python for the fit. Optional cardboard vane to increase damping.

## Estimated cost and time

Cost: R$ 0–15. Time: 20 minutes building, 30 minutes filming and timing, 1 hour extracting amplitudes and fitting, plus 30 minutes exploring resonance.

## Safety limits

Gravity and string only; no electricity beyond your phone, nothing connected to mains. Keep the bob under about 500 g, swing it low and away from faces, windows, and breakables, and ensure the support cannot topple. Inspect string and knot before each run; wear closed shoes and keep feet out of the swing plane. Release, never throw, and keep amplitudes moderate so the bob cannot loop over the support or strike the frame.

## Steps

1. Tie the bob so pivot-to-centre length is exactly 1.00 m. Mark the rest position.
2. Pull aside about 20° from vertical, string taut, release from rest without pushing. Time 20 full oscillations; repeat twice.
3. Film a full run from the side, ruler or angle scale behind the swing, until amplitude has visibly shrunk — ideally several minutes.
4. From the video, record peak angle (or peak horizontal displacement) every few swings, with each peak's time.
5. Plot ln(amplitude) against time. The model predicts a straight line of slope −ζω₀; fit it and extract the damping.
6. Compare period with T = 2π√(L÷g). Shorten to 0.50 m and 0.25 m and verify period scales with √L.
7. For resonance, nudge gently once per swing in time with the motion and watch amplitude build; then push at a clearly wrong rhythm and watch it refuse to grow.

## What to observe and record

Length, release angle, timing runs, peak-amplitude table. Whether period stays constant as amplitude decays — for small angles it should; that is linearisation earning its keep. Whether the ln-amplitude plot is straight (viscous-like damping) or curved (pivot friction or speed-squared drag). With the vane, how much faster the envelope collapses.

## Expected results

At L = 1.00 m, period should measure near 2.01 s, so 20 oscillations take about 40.1 s, giving period to better than half a percent. At 0.50 m expect about 1.42 s; at 0.25 m, about 1.00 s. A compact metal bob loses a few percent of amplitude per swing, halving in roughly 1–3 minutes: decay constant ζω₀ around 0.004–0.012 per second, quality factor Q in the hundreds. With a cardboard vane, halving time may drop to 20–40 s. Correctly timed gentle pushes should build amplitude several times larger than mistimed pushes within about ten swings.

## Troubleshooting

Swing plane rotating or bob tracing ellipses: release had a sideways component; release against a fixed edge and restart cleanly. Period consistently long: measure length to the bob's centre of mass, and check the pivot is not flexing or slipping. Amplitude decaying linearly rather than exponentially: pivot friction dominates; run the string over a polished rod. Peaks hard to read: bright tape on the bob, contrasting scale behind it.

## Harder variation

Simulate your fitted equation in Python (Euler or Runge–Kutta), overlay θ(t) on measured peaks, and adjust ζ until they match; then simulate the driven equation and plot response versus driving frequency to see the resonance peak your hands felt. Couple two equal pendulums with a weak elastic band and observe normal modes and energy beating. Finally, repeat the decay analysis on a cooling cup of hot water with a kitchen thermometer: the same first-order exponential law in a different physical system.
