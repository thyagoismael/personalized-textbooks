# 5. Damped and driven oscillations, resonance

A car hits a pothole. The suspension compresses, rebounds, and — if the shock absorbers work — settles in one or two swings. A washing machine on spin cycle shakes hardest at one particular speed, then calms as it spins faster. A bridge or a building sways dangerously when wind or footsteps push at its natural frequency. All three are one equation:

m x'' + c x' + k x = F₀ cos(ωt).

Mass m, damping coefficient c (force proportional to velocity, from friction or a dashpot), stiffness k, driving force amplitude F₀ at angular frequency ω. This topic reads that equation like an engineer: natural frequency, damping ratio, steady response, resonance. Topic 4 solved the left side with no driving. Topic 6 systematises the right side. Here the physics leads.

## 5.1 Natural frequency and damping ratio

Divide by m: x'' + (c/m)x' + (k/m)x = (F₀/m) cos(ωt). Define the **natural angular frequency** ω₀ = √(k/m): the frequency of free undamped oscillation from Topic 4. Define the **damping ratio** ζ (zeta) by c/m = 2ζω₀, i.e. ζ = c/(2√(mk)). Then

x'' + 2ζω₀x' + ω₀²x = (F₀/m) cos(ωt).

ζ is dimensionless — check: c has units kg/s, √(mk) has units √(kg · kg/s²) = kg/s. Ratio dimensionless. Correct. ζ compares actual damping to critical damping. ζ < 1: underdamped, oscillates while decaying. ζ = 1: critically damped, fastest non-oscillatory return. ζ > 1: overdamped, slow creep back. Characteristic roots: r = −ζω₀ ± ω₀√(ζ² − 1). For ζ < 1 the square root is imaginary and the damped frequency is ω_d = ω₀√(1 − ζ²), slightly below ω₀. For light damping, ζ = 0.1, ω_d = 0.995ω₀: nearly the same frequency, envelope e^(−ζω₀t).

Worked example 1. m = 2 kg, k = 200 N/m, c = 4 kg/s. ω₀ = √(200/2) = 10 rad/s (period 0.63 s, frequency 1.59 Hz). ζ = 4/(2√(400)) = 4/40 = 0.10. Underdamped. Free motion: x = e^(−t)(A cos(9.95t) + B sin(9.95t)), since ζω₀ = 1 and ω_d = 10√(0.99) ≈ 9.95. Envelope time constant 1 s; each swing takes 0.63 s, so amplitude falls by factor e^(−0.63) ≈ 0.53 per cycle. Two or three visible swings. That is a working shock absorber. Worn absorber, c smaller, ζ = 0.02: envelope τ = 1/(0.2) = 5 s, many bounces. The parameter ζ is the diagnosis.

> **Misconception:** "More damping always settles faster." Past ζ = 1, more damping slows the return: the system creeps. Critical damping is the fastest non-oscillatory settling. Door closers, galvanometers, and control loops are tuned near ζ ≈ 0.7–1, trading a small overshoot for speed.

## 5.2 Driven response: transient plus steady state

With driving, the solution is homogeneous part (transient, decays if ζ > 0) plus a particular part at the driving frequency (steady state, persists). Guess x_p = A cos(ωt) + B sin(ωt), or equivalently amplitude X and phase lag φ: x_p = X cos(ωt − φ). Substituting and matching coefficients (Topic 6 does this generally) gives

X = (F₀/k) / √[(1 − (ω/ω₀)²)² + (2ζω/ω₀)²], tan φ = 2ζ(ω/ω₀)/(1 − (ω/ω₀)²).

Read the limits. Slow driving, ω → 0: X → F₀/k, the static deflection, φ → 0: the mass follows the force. Fast driving, ω large: X → 0 like 1/ω², φ → 180°: the mass cannot keep up and barely moves, opposite in phase. Near ω = ω₀: denominator small if ζ is small, X large, φ ≈ 90°. That peak is **resonance**.

Worked example 2. Same system, F₀ = 20 N. Static deflection F₀/k = 0.10 m. At ω = ω₀ = 10 rad/s with ζ = 0.10: X = 0.10/(2ζ) = 0.10/0.20 = 0.50 m. Five times static. The **quality factor** Q = 1/(2ζ) = 5 measures this amplification and also the sharpness of the peak: high Q, tall narrow resonance, long ring-down. A tuning fork Q in the thousands; a car suspension Q near 1–2 by design. At ω = 20 rad/s (twice natural): ratio ω/ω₀ = 2, denominator √[(1 − 4)² + (0.4)²] = √(9.16) ≈ 3.03, X ≈ 0.033 m. At ω = 5: ratio 0.5, denominator √[(0.75)² + (0.1)²] ≈ 0.757, X ≈ 0.132 m. So response rises from 0.10, peaks 0.50 at resonance, falls to 0.033 at double frequency. Check plausibility: yes, that is the resonance curve in three points.

Phase matters practically. At resonance displacement lags force by 90°, meaning velocity is in phase with force, so the driver pumps energy in most efficiently — which is why amplitude builds. Off resonance, part of each cycle the force fights the motion and returns energy.

## 5.3 Resonance without damping: unbounded growth

Set ζ = 0 and drive exactly at ω₀: x'' + ω₀²x = (F₀/m) cos(ω₀t). The guess A cos(ω₀t) + B sin(ω₀t) fails because it solves the homogeneous equation; Topic 6's fix multiplies by t: x_p = (F₀/(2mω₀)) t sin(ω₀t). Amplitude grows linearly with t, without bound. Check for ω₀ = 1, F₀/m = 2: x_p = t sin t. x_p' = sin t + t cos t, x_p'' = 2 cos t − t sin t, x_p'' + x_p = 2 cos t. Correct.

Real systems never reach infinity: damping, nonlinearity, or failure intervenes. But the linear model is warning you correctly: sustained driving at natural frequency with low damping accumulates energy cycle after cycle. Soldiers break step on bridges. Rotating machinery avoids dwelling at critical speeds. A washing machine passes through resonance quickly on spin-up; it must not sit there. Conversely, resonance is a tool: radios select a station by tuning ω₀, atomic clocks and quartz crystals exploit enormous Q, and energy harvesting devices aim at ambient vibration frequency.

> **Misconception:** "Resonance is when the driving frequency equals the natural frequency, and then amplitude is infinite." With any damping, amplitude at ω₀ is finite: X = (F₀/k)/(2ζ). The peak of the curve is actually slightly below ω₀ for ζ > 0. Infinity belongs only to the undamped idealisation, which is a warning sign, not a prediction.

## 5.4 Energy view

Damping removes energy at rate c(x')², always nonnegative: a dashpot only dissipates. Driving adds or removes energy depending on phase. Steady state is the balance: energy in per cycle equals energy dissipated per cycle. At resonance velocity aligns with force, input per cycle is maximal for given amplitude, so amplitude grows until dissipation, which scales with amplitude squared, catches up. This explains both the finite peak and Q: Q is roughly 2π times stored energy divided by energy lost per cycle. High Q means little loss per cycle, so many cycles of pumping accumulate a large amplitude — and ring-down lasts many cycles. One number, three faces: amplification, sharpness, ring-down time.

Design rules follow. To reduce resonant response: add damping (raise ζ), detune (move ω₀ away from driving ω by changing k or m), or isolate (mount on soft springs so ω₀ is far below driving frequency, the ω large regime where X is small). Engine mounts, building base isolation, and optical-table legs all use the third rule. To exploit resonance: minimise damping and tune precisely. Same equation, opposite intentions.

## Exercises

1. m = 1 kg, k = 100 N/m, c = 2 kg/s. Find ω₀, ζ, regime, and damped frequency.
2. For the system in Exercise 1, find critical damping coefficient c_c (ζ = 1).
3. m = 5 kg, k = 500 N/m, c = 100 kg/s. Find ζ and describe free motion.
4. A system has ω₀ = 20 rad/s, ζ = 0.05, F₀/k = 0.02 m. Find steady amplitude at ω = ω₀, and Q.
5. Same system as Exercise 4: estimate amplitude at ω = 40 rad/s.
6. Undamped: x'' + 4x = 4 cos(2t), x(0) = 0, x'(0) = 0. Find x(t). (Guess At sin(2t).)
7. A suspension has ω₀ = 8 rad/s. Road bumps at spacing 5 m: at what car speed is driving frequency ω = ω₀? (ω = 2πv/5.)
8. ζ = 0.7, ω₀ = 10 rad/s. Write the free-response form: envelope rate and damped frequency. Why is ζ ≈ 0.7 popular in control?

## Solutions

1. ω₀ = √100 = 10 rad/s. ζ = 2/(2√100) = 2/20 = 0.10. Underdamped. ω_d = 10√(1 − 0.01) ≈ 9.95 rad/s.
2. c_c = 2√(mk) = 2√100 = 20 kg/s. Ten times the actual c, consistent with ζ = 0.1.
3. ω₀ = √(500/5) = 10 rad/s. ζ = 100/(2√2500) = 100/100 = 1. Critically damped: fastest return, no oscillation. Roots both −10. Check: c² = 10,000, 4mk = 10,000, discriminant zero. Correct.
4. X = (F₀/k)/(2ζ) = 0.02/0.10 = 0.20 m. Q = 1/(2ζ) = 10. Tenfold amplification.
5. Ratio ω/ω₀ = 2. Denominator √[(1 − 4)² + (2 × 0.05 × 2)²] = √(9 + 0.04) ≈ 3.007. X ≈ 0.02/3.007 ≈ 0.00665 m. Well below static deflection: isolation regime.
6. Try x_p = At sin(2t). x_p' = A sin(2t) + 2At cos(2t). x_p'' = 4A cos(2t) − 4At sin(2t). x_p'' + 4x_p = 4A cos(2t) = 4 cos(2t), so A = 1. General x = C cos(2t) + D sin(2t) + t sin(2t). x(0) = C = 0. x' = −2C sin(2t) + 2D cos(2t) + sin(2t) + 2t cos(2t), x'(0) = 2D = 0. x = t sin(2t). Amplitude envelope grows as t. Check by substitution above. Correct.
7. 2πv/5 = 8, v = 40/(2π) ≈ 6.37 m/s ≈ 23 km/h. At that speed bumps arrive at natural frequency; faster or slower, response drops. This is why a rough road can feel worst at one particular speed.
8. Envelope e^(−ζω₀t) = e^(−7t), τ ≈ 0.14 s. ω_d = 10√(1 − 0.49) = 10√0.51 ≈ 7.14 rad/s. ζ ≈ 0.7 gives fast settling with only about 5% overshoot: near-critical speed, minimal oscillation. A practical compromise.

## Essay prompts

1. Why does amplitude stay finite at resonance in any real system, and which term in the equation is responsible? Connect to energy per cycle.
2. A machine must run at a speed near a structural resonance. Give three design changes, state which parameter each alters, and one drawback of each.
3. Explain to a shopkeeper why his washing machine shakes violently at one speed during spin-up but is calm at full speed, and why he should not hold it at the bad speed.

## Summary

m x'' + c x' + k x = F₀ cos(ωt) is organised by ω₀ = √(k/m) and ζ = c/(2√(mk)). ζ < 1 oscillates with decaying envelope, ζ = 1 is critical, ζ > 1 creeps. Driven steady amplitude is (F₀/k) divided by √[(1 − (ω/ω₀)²)² + (2ζω/ω₀)²], peaking near ω₀ with amplification Q = 1/(2ζ). Undamped exact resonance grows like t. Detune, damp, or isolate to avoid it; tune and minimise loss to exploit it.

**What you can now do:** compute ω₀, ζ, Q, resonant amplitude, and isolation behaviour, and choose design changes from the equation.

**Used later in:** mechanical vibrations, RLC circuits (same equation, electrical names), control theory, seismology, and structural engineering (node math-ordinary-differential-equations).
