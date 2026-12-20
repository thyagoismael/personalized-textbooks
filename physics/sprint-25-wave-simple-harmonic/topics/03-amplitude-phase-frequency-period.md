# 3. Amplitude, Phase, Frequency, and Period

Two metronomes on a piano, set to the same tempo but started at different moments, tick at the same rate yet never together. Same frequency, different phase. Two guitar strings tuned to the same note, one plucked harder, sound the same pitch at different loudness. Same frequency, different amplitude. This topic separates the four words that describe any oscillation — amplitude, phase, frequency, period — because mixing them up produces wrong numbers with confident units. Engineers specify vibration problems in exactly these terms: a machine vibrates at 50 Hz with amplitude 0.2 mm, in phase or out of phase with a neighbouring machine. You need the vocabulary exact.

## The four quantities

Take x(t) = A cos(ωt + φ), from Topic 2.

**Amplitude A** is the maximum displacement from equilibrium, in metres (or whatever x measures: angle for a pendulum, charge for a circuit, pressure for sound). Amplitude is non-negative by definition; a negative sign is absorbed into the phase. Peak-to-peak displacement, common in machinery specifications, is 2A. Confusing amplitude with peak-to-peak is a factor-of-two error that survives casual checking because units still match. Always ask which one a specification means.

**Period T** is the time for one complete cycle, in seconds: the time after which position and velocity both repeat. For the cosine, the argument must advance by 2π, so ωT = 2π and:

$$ T = 2\pi/\omega = 2\pi\sqrt{m/k} $$

**Frequency f** is cycles per second, in hertz (Hz = 1/s): f = 1/T. Hence ω = 2πf. The factor 2π is the whole difference between angular frequency ω (radians per second) and ordinary frequency f (cycles per second). A 50 Hz mains supply has ω = 2π × 50 ≈ 314 rad/s. Using f where ω belongs, or the reverse, is the single most common numerical error in oscillation problems; it corrupts answers by a factor of about 6.28, large enough to matter, small enough to look plausible. Discipline: whenever you write ω, check whether the number came from √(k/m) (then it is ω) or from counting cycles (then it is f, multiply by 2π).

**Phase** is the argument of the cosine, θ(t) = ωt + φ, in radians. It tells you where in the cycle the oscillator is: phase 0 means maximum displacement, π/2 means passing equilibrium moving negative, π means maximum negative displacement, 3π/2 means passing equilibrium moving positive. **Phase constant φ** is the phase at t = 0. Phase difference between two oscillators of the same frequency is constant in time and physically meaningful: Δφ = 0, in phase, they move together; Δφ = π, antiphase, one is up while the other is down; Δφ = π/2, quadrature, one peaks while the other crosses zero. Noise-cancelling headphones generate sound in antiphase with incoming noise so the sum cancels. Two engines on a shared foundation in phase add their shaking forces; in antiphase they can partly cancel. Phase is not bookkeeping; it decides whether oscillations add or destroy each other. Topic 7 turns this into a calculational tool with phasors.

## Reading a graph, and the clock of the cycle

Given an x–t graph, read A from the peak, T from peak to next peak, and φ from the value and slope at t = 0: x(0) = A cos φ, and the sign of the slope gives the sign of −sin φ. If x(0) = A/2 and the curve is decreasing, cos φ = 1/2 with sin φ positive, so φ = +π/3. If increasing, φ = −π/3. Same position, opposite futures; the slope disambiguates. This is the graph version of needing both x₀ and v₀.

Useful fractions of the cycle, worth memorising: from maximum displacement, the mass reaches equilibrium after T/4, opposite extreme after T/2, equilibrium again after 3T/4, and returns after T. Speed is maximum at equilibrium crossings, zero at extremes. Time from x = A to x = A/2: cos(ωt) = 1/2 gives ωt = π/3, so t = T/6, not T/8 as linear intuition guesses. The mass lingers near the extremes, where it moves slowly, and hurries through the middle. Equal distances do not take equal times. Any problem asking "how long to get from here to there" in SHM is a phase problem: convert positions to phases, subtract, divide by ω.

## Worked examples

Example 1. m = 0.50 kg, k = 200 N/m (Topic 2). ω = 20 rad/s. T = 2π/20 ≈ 0.314 s. f = 1/T ≈ 3.18 Hz. So about three full oscillations per second. Sanity check against experience: a stiff spring with half a kilo, three bounces a second — plausible. A car suspension, by contrast, is designed near f ≈ 1 to 1.5 Hz for comfort; much higher feels harsh, much lower feels like a boat. Human walking pace is about 2 steps per second, and bridges are designed to keep structural frequencies away from pedestrian and wind excitation — the famous failure mode is resonance, next sprint.

Example 2. An oscillator has x(t) = 0.03 cos(40πt − π/4) m. Read off: A = 0.03 m, ω = 40π ≈ 126 rad/s, f = ω/(2π) = 20 Hz, T = 0.050 s, φ = −π/4. At t = 0, x = 0.03 cos(−π/4) ≈ 0.021 m, and v = −Aω sin(φ) = −0.03 × 126 × (−0.707) ≈ +2.67 m/s, moving positive. When does it first reach maximum? Phase must reach 0 (or 2π): 40πt = π/4, t = 1/160 = 0.00625 s = T/8. Consistent: it starts one eighth of a cycle before the peak.

Example 3, phase difference in time. Two identical oscillators, f = 5 Hz, one peaks 0.03 s after the other. Δφ = ω Δt = 2π × 5 × 0.03 ≈ 0.94 rad, about 54°. Converting time delay to phase via Δφ = ωΔt (or 2π Δt/T) is routine in acoustics, electrical engineering, and vibration analysis. A delay of half a period is antiphase, whatever the frequency.

## What depends on what

Fix the system (k, m): ω, f, T are fixed. Change the start: A and φ change. Change the clock origin: φ changes, nothing physical does — phase constant is partly a choice of when you call t = 0, while phase *difference* between two oscillators is physical. Change units of x (metres to millimetres): A rescales, the rest do not. Keeping this table straight prevents a family of errors, such as claiming a harder push raises the frequency. In a linear oscillator it does not. In a real, slightly nonlinear one it does a little, and measuring that shift is a precision tool, not a contradiction.

> **Misconception:** "Frequency and angular frequency are the same thing with different names; ω = 20 means 20 oscillations per second." No. ω = 20 rad/s means the phase advances 20 radians per second; a full cycle needs 2π radians, so f = 20/(2π) ≈ 3.18 cycles per second. The 2π is not decoration. Every formula in this sprint — T = 2π/ω, v_max = Aω, a_max = Aω² — uses ω, not f. Convert first, then compute.

## Exercises

1. An oscillator has T = 0.40 s. Find f and ω. How many cycles in 10 s, and what phase advance in 0.10 s?
2. x(t) = 0.08 cos(6πt + π/3) m. Find A, f, T, φ, x(0), and the sign of v(0). When does it first cross equilibrium moving negative?
3. m = 1.2 kg, k = 480 N/m. Find ω, f, T. If the amplitude is 0.05 m, find v_max.
4. A machine vibrates at 25 Hz with amplitude 0.30 mm. Find ω, T, v_max, a_max. Express a_max in units of g.
5. Two oscillators at f = 2.0 Hz differ in phase by π/2. What time delay does that correspond to? What phase difference corresponds to a delay of 0.40 s?
6. An oscillator starts at maximum displacement A. How long, as a fraction of T, until it first reaches x = A/√2? Until x = 0? Until x = −A/2?
7. From a graph: peak displacement 6 cm, peaks at t = 0.10 s and t = 0.50 s. Find A, T, f, ω, φ, and write x(t). What are x(0) and the sign of v(0)?
8. A pendulum-like oscillator has f = 0.50 Hz. A student writes ω = 0.50 rad/s and computes T = 2π/0.50 ≈ 12.6 s. Find both errors and the correct ω and T.

## Solutions

1. f = 1/0.40 = 2.5 Hz. ω = 2πf ≈ 15.7 rad/s. Cycles in 10 s: 25. Phase advance in 0.10 s: ωΔt ≈ 1.57 rad = π/2, a quarter cycle, as expected since 0.10 s is T/4.
2. A = 0.08 m, ω = 6π ≈ 18.8 rad/s, f = 3.0 Hz, T ≈ 0.333 s, φ = π/3. x(0) = 0.08 × 0.5 = 0.04 m. v(0) = −Aω sin(π/3) is negative. Equilibrium moving negative means phase = π/2: 6πt + π/3 = π/2, so 6πt = π/6, t = 1/36 ≈ 0.0278 s.
3. ω = √(480/1.2) = √400 = 20 rad/s. f = 20/(2π) ≈ 3.18 Hz, T ≈ 0.314 s. v_max = Aω = 0.05 × 20 = 1.0 m/s.
4. ω = 2π × 25 ≈ 157 rad/s. T = 0.040 s. v_max = Aω = 3.0×10⁻⁴ × 157 ≈ 0.047 m/s. a_max = Aω² = 3.0×10⁻⁴ × 24,649 ≈ 7.4 m/s² ≈ 0.75g. Small displacement, serious acceleration: that is why vibration loosens bolts.
5. Δt = Δφ/ω = (π/2)/(2π × 2.0) = 1/8 = 0.125 s, a quarter period. Delay 0.40 s: Δφ = ωΔt = 4π × 0.40 ≈ 5.03 rad; modulo 2π that is 5.03 − 2π ≈ −1.26 rad, equivalently 5.03 rad ahead. Phase is defined modulo 2π.
6. cos(ωt) = 1/√2 gives ωt = π/4, t = T/8. x = 0 at ωt = π/2, t = T/4. x = −A/2 at ωt = 2π/3, t = T/3. Note the uneven spacing: first half of the distance (A to A/2, passing A/√2) is not half the time to equilibrium.
7. A = 0.06 m. T = 0.50 − 0.10 = 0.40 s, f = 2.5 Hz, ω = 2π/T ≈ 15.7 rad/s. A peak at t = 0.10 s means phase zero there: φ = −ω × 0.10 ≈ −1.57 rad (−π/2). So x(t) = 0.06 cos(15.7t − π/2) m = 0.06 sin(15.7t) m. Thus x(0) = 0 and v(0) is positive (maximum): the oscillator crosses equilibrium moving positive at t = 0 and peaks a quarter period (0.10 s) later. Consistent.
8. The student used f as ω. Correct: ω = 2πf = π ≈ 3.14 rad/s, T = 1/f = 2.0 s. The student's T is too large by exactly 2π, the signature of this error.

## Essay prompts

1. Explain to a shopkeeper the difference between frequency and angular frequency using a rotating wheel and a mark on its rim. Where does the 2π come from physically?
2. "Phase constant depends on when you start the clock, so phase is meaningless." Attack this claim: distinguish φ, phase difference, and the phase of velocity relative to displacement, with one engineering example where phase difference decides success or failure.
3. A specification says a platform "vibrates 1 mm at 30 Hz." List every ambiguity in that sentence, compute v_max and a_max under the two readings of the 1 mm, and say what you would ask before designing a mount for it.

## Summary

Amplitude A is peak displacement (peak-to-peak is 2A); period T = 2π/ω = 2π√(m/k); frequency f = 1/T with ω = 2πf; phase θ = ωt + φ locates the oscillator in its cycle, and phase differences decide whether oscillations add or cancel. Times between positions are phase differences divided by ω, and the mass lingers near extremes. ω, f, T belong to the system; A and φ belong to the start.

What you can now do: read A, T, f, ω, φ from an equation or graph, convert between f and ω without the 2π error, and compute times and delays as phase differences.

Forward link: Topic 4 uses A and ω to get energy; phase returns as phasors in Topic 7 and governs interference and resonance in wave-damped-driven and wave-interference.
