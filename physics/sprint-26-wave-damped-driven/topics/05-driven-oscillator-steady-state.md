# 5. The Driven Oscillator and Steady State

Push a child on a swing with small pushes timed to the swing's rhythm and the arc grows large from tiny effort. Push at the wrong rhythm and your pushes sometimes help, sometimes hinder, and the arc stays small. A radio receiver, a washing machine on spin, a bridge deck under marching feet, and a machine bolted to a shaking floor are all this same system: an oscillator with damping, driven by a periodic force. This topic solves it. The result — amplitude and phase as functions of driving frequency — is one of the most used formulas in all of engineering.

## Setting up

Apply F(t) = F₀ cos(ω t): force amplitude F₀, **driving angular frequency** ω, chosen by the driver, not by the system. The equation is

$$m x'' + b x' + k x = F₀ cos(ω t)$$

From the ODE sprint, the solution is a sum: a **transient** (the homogeneous solution, Topics 2–3, decaying as e^(−γ t)) plus a **particular** solution at the driving frequency. After a few time constants the transient is gone and only the driven response remains: the **steady state**. In steady state the mass oscillates at the driver's frequency ω, whatever ω₀ is, with some amplitude A(ω) and phase lag φ(ω) behind the force:

$$x(t) = A cos(ω t - φ)$$

That the response frequency equals the drive frequency is forced by linearity: substitute a cosine at any other frequency and the equation cannot balance at every instant. (Nonlinear systems can respond at harmonics and subharmonics; that is a later sprint's chaos territory.)

## Amplitude and phase

Substitute x = A cos(ω t − φ), or equivalently use complex amplitudes, and match coefficients. The result:

$$A(ω) = F₀ / √[(k - m ω²)² + (b ω)²]$$

$$tan φ = b ω / (k - m ω²), \qquad 0 ≤ φ ≤ π$$

Read the denominator as a contest. The term (k − m ω²) is the net of spring versus inertia: positive at low frequency (spring wins), negative at high frequency (inertia wins), zero at ω = ω₀. The term b ω is damping's contribution, always present, and it is the only thing limiting amplitude at ω = ω₀. Three regimes:

**Low frequency, ω far below ω₀:** A ≈ F₀/k, the static deflection, φ ≈ 0. The mass follows the force quasi-statically, spring-dominated. Push slowly, displacement tracks force.

**At ω = ω₀:** A = F₀/(b ω₀), φ = π/2 (90°). Displacement lags force by a quarter cycle, which means velocity is in phase with force: every push adds energy, none is wasted. This is **resonance** in its energy sense, Topic 6.

**High frequency, ω far above ω₀:** A ≈ F₀/(m ω²), falling as 1/ω², φ ≈ π (180°). The mass cannot keep up; it moves opposite to the force, barely moving at all. Inertia-dominated. This 1/ω² fall is why soft mounts isolate machines from high-frequency vibration: above resonance, transmitted motion drops fast.

Dividing numerator and denominator by k gives the dimensionless form engineers plot, with r = ω/ω₀ the **frequency ratio** and static deflection x_st = F₀/k:

A/x_st = 1/√[(1 − r²)² + (2ζ r)²]

One curve per ζ describes every driven oscillator ever built. Memorise its shape: flat near 1 at low r, a peak near r = 1 whose height grows as ζ shrinks, then 1/r² rolloff. Phase sweeps from 0 to 180°, passing 90° exactly at r = 1 regardless of damping.

## Worked example: recurring system driven

m = 0.50 kg, k = 200 N/m, b = 0.40 N·s/m, F₀ = 2.0 N. Static deflection x_st = 2.0/200 = 0.010 m. ω₀ = 20 rad/s, ζ = 0.020.

At ω = 10 rad/s (r = 0.5): denominator √[(200 − 0.5 × 100)² + (0.4 × 10)²] = √[150² + 4²] ≈ 150. A = 2.0/150 ≈ 0.0133 m. φ = atan(4/150) ≈ 1.5°. Slightly above static, nearly in phase.

At ω = 20 rad/s (r = 1): A = 2.0/(0.40 × 20) = 0.25 m. Twenty-five times static deflection, from the same 2 N force. φ = 90°. Peak velocity = ω A = 5.0 m/s; peak spring force = k A = 50 N, twenty-five times the driving force. Internal forces at resonance dwarf the applied force; structures fail this way, not because the push was large but because it was timed.

At ω = 40 rad/s (r = 2): denominator √[(200 − 800)² + 16²] ≈ 600. A ≈ 0.00333 m, one third of static. φ = atan2(16, −600) ≈ 178.5°. Nearly opposite phase, small motion.

Check the energy balance at resonance: average power in = (1/2) F₀ v_amp (force and velocity in phase) = 0.5 × 2.0 × 5.0 = 5.0 W. Average power dissipated = (1/2) b v_amp² = 0.5 × 0.40 × 25 = 5.0 W. Equal, as steady state demands: the drive replaces exactly what damping removes, cycle by cycle. Stored energy at peak: (1/2) k A² = 0.5 × 200 × 0.0625 = 6.25 J, sloshing between spring and mass, while only 5.0 W × 0.314 s ≈ 1.57 J is lost and replaced per cycle. Large stored energy, small throughput: that ratio is Q, Topic 7.

## Power and the role of phase

Average input power generally is P = (1/2) F₀ ω A sin φ. Only the velocity component in phase with force does net work; sin φ measures that alignment. Near φ = 0 or 180° little net power flows; at resonance sin φ = 1 and transfer is maximal. Phase is the bookkeeping of who does work on whom: a driver pushing a swing at the wrong phase literally takes energy back out.

## Base excitation: the floor shakes

Often the drive is a moving support: floor or foundation oscillating as y = Y cos(ω t). Then m x'' + b(x' − y') + k(x − y) = 0, and the ratio of mass motion to floor motion, the **transmissibility**, follows the same curve: near 1 at low r, peak at resonance, below 1 for r above √2. That crossing is a design landmark: an isolator only isolates if disturbance frequency exceeds √2 times the mount's natural frequency. Washing machine feet, engine mounts, instrument tables, and building base isolators all start from this curve and the √2 rule.

> **Misconception:** "In steady state the system oscillates at its natural frequency; the driver just supplies energy." No. In steady state it oscillates at the driving frequency, exactly. Natural frequency governs how large the response is and what phase it takes, and it appears in the transient, but the sustained motion is locked to the driver. If you see sustained motion at ω₀, either the driver is at ω₀ or something nonlinear or self-excited (feedback, friction-induced squeal, wind vortex shedding) is supplying energy at the system's own frequency — a different and important phenomenon, flagged again in Topic 8.

## Exercises

1. m = 1.0 kg, k = 100 N/m, b = 0.50 N·s/m, F₀ = 5.0 N. Find x_st, ω₀, A and φ at ω = ω₀, and A at ω = 5 and 20 rad/s.
2. For the recurring driven system, find A and φ at ω = 19 and 21 rad/s. Comment on sensitivity near resonance.
3. A system has x_st = 2.0 mm and ζ = 0.05. Estimate A at r = 0.5, 1.0, and 2.0 using the dimensionless formula.
4. Show that at very low ω, A approaches F₀/k and φ approaches 0; at very high ω, A approaches F₀/(m ω²). State the physical reason in each limit.
5. Driven at resonance, a system has F₀ = 10 N, b = 2.0 N·s/m, ω₀ = 30 rad/s, m = 1.0 kg. Find A, v_amp, average power, and stored peak energy. Verify power balance two ways.
6. A mount has f₀ = 4.0 Hz under a machine disturbing at 25 Hz. Compute r and estimate transmissibility ignoring damping. Does it isolate? What if disturbance were 5.0 Hz?
7. Phase at r = 1 is 90° for any ζ. Using tan φ formula, explain why, and why phase passes through 90° more abruptly for small ζ.
8. A driver can apply F₀ = 2.0 N to the recurring system but only at ω = 40 rad/s. To get A = 0.25 m at that frequency by changing k alone (m, b fixed), what k puts ω₀ at the drive frequency, and what is A then? (Careful: A at resonance is F₀/(b ω), with the new ω.)

## Solutions

1. x_st = 5.0/100 = 0.050 m. ω₀ = 10 rad/s. At resonance A = 5.0/(0.50 × 10) = 1.0 m, φ = 90°. ω = 5: denominator √[(100 − 25)² + 2.5²] ≈ 75.0, A ≈ 0.0667 m. ω = 20: √[(100 − 400)² + 10²] ≈ 300, A ≈ 0.0167 m.
2. ω = 19: k − mω² = 200 − 180.5 = 19.5; bω = 7.6; denominator ≈ 20.9; A ≈ 0.0956 m; φ = atan(7.6/19.5) ≈ 21°. ω = 21: k − mω² = −20.5; bω = 8.4; denominator ≈ 22.2; A ≈ 0.0903 m; φ = atan2(8.4, −20.5) ≈ 158°. A 5% frequency change near resonance cuts amplitude from 0.25 m to about 0.09 m and swings phase by over 130°. Sharp systems are sensitive systems.
3. r = 0.5: denominator √[(0.75)² + (0.05)²] ≈ 0.752; A ≈ 1.33 x_st = 2.66 mm. r = 1: denominator 2ζ = 0.10; A = 10 x_st = 20 mm. r = 2: √[9 + 0.04] ≈ 3.01; A ≈ 0.332 x_st = 0.66 mm.
4. Low ω: mω² and bω negligible against k, A ≈ F₀/k, tan φ ≈ bω/k → 0. Spring-dominated, quasi-static. High ω: mω² dominates, A ≈ F₀/(mω²), tan φ → 0 from the negative side so φ → 180°. Inertia-dominated; mass nearly stationary, spring and damper absorb the relative motion.
5. A = 10/(2.0 × 30) = 0.167 m. v_amp = ω A = 5.0 m/s. P_in = (1/2) F₀ v_amp = 25 W. P_diss = (1/2) b v_amp² = 0.5 × 2.0 × 25 = 25 W. Balanced. Stored peak energy: k = mω₀² = 900 N/m, E = 0.5 × 900 × 0.167² ≈ 12.5 J.
6. r = 25/4 = 6.25. Transmissibility ≈ 1/(r² − 1) ≈ 1/38 ≈ 0.026: strong isolation. At 5.0 Hz, r = 1.25, below √2 ≈ 1.41: transmissibility ≈ 1/|1 − 1.56| ≈ 1.8, amplification. Same mount, opposite verdict, decided by r.
7. At ω = ω₀, k − mω² = 0, so tan φ is infinite and φ = 90°, whatever b is (provided b > 0). Near r = 1 the denominator term (1 − r²) changes sign rapidly compared with 2ζr when ζ is small, so φ sweeps through 90° in a narrow frequency band of width set by ζ.
8. Need ω₀ = 40: k = mω₀² = 0.5 × 1600 = 800 N/m. Then A_res = F₀/(b ω) = 2.0/(0.40 × 40) = 0.125 m, not 0.25 m. Retuning to resonance at a higher frequency gives less amplitude because damping force bω grows with ω. To reach 0.25 m would also need b halved or F₀ doubled.

## Essay prompts

1. Explain to a shopkeeper why pushing a swing in rhythm builds a large arc from small pushes, and why pushing at double the rhythm does almost nothing. Use phase and energy, not just "resonance."
2. A machine vibrates badly on its mount. Using the r-curve and the √2 rule, list the design options (stiffen, soften, add damping, add mass) and the trade-off of each, including what happens during start-up when the machine sweeps through resonance.
3. "The response is at the driving frequency" — explain why linearity forces this, and describe one real system where sustained oscillation appears at the natural frequency instead. What supplies the energy there?

## Summary

A driven damped oscillator settles into steady oscillation at the driving frequency, amplitude A(ω) = F₀/√[(k − mω²)² + (bω)²], phase lag tan φ = bω/(k − mω²). Low frequency: static deflection, in phase. Resonance: A = F₀/(bω₀), 90° lag, velocity in phase with force, power balance exact. High frequency: A falls as 1/ω², phase near 180°, the basis of vibration isolation above r = √2.

What you can now do: compute amplitude, phase, and power at any driving frequency, sketch the response curve for any ζ, and judge isolation designs by frequency ratio.

Forward link: Topic 6 examines resonance itself — peak location, sharpness, and why internal forces explode — and Topic 7 packages sharpness as Q (wave-damped-driven).
