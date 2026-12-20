# 4. Beats and Energy Exchange Between Oscillators

Displace one of the coupled pendulums and let go, and the energy walks across to the other pendulum, then walks back, over and over. It looks like the pendulums are taking turns, or politely passing something. Nothing is passed. Two normal modes, excited equally, drift in and out of phase because their frequencies differ slightly, and their interference alternately reinforces one bob and cancels the other. This is the same mathematics as acoustic beats between two slightly mistuned strings, and it gives a practical tool: measuring a tiny frequency difference by timing a slow, easy-to-count envelope instead of a fast oscillation.

## From modes to beats

Topic 2, Worked check 1: bench system, mass 1 displaced 0.040 m, mass 2 at rest, released. The motion was

$$x_1 = 0.020[\cos(\omega_s t) + \cos(\omega_a t)], \qquad x_2 = 0.020[\cos(\omega_s t) - \cos(\omega_a t)]$$

Use the identity cos P + cos Q = 2 cos((P+Q)/2) cos((P−Q)/2). Define the average frequency ω_avg = (ω_s + ω_a)/2 and the splitting Δω = ω_a − ω_s. Then

$$x_1 = 0.040 \cos(\omega_{avg} t) \cos(\Delta\omega\, t/2)$$
$$x_2 = 0.040 \sin(\omega_{avg} t) \sin(\Delta\omega\, t/2)$$

(up to an irrelevant overall sign on x₂). Read x₁ as a fast oscillation at ω_avg whose amplitude is slowly modulated by the **envelope** cos(Δω t/2). Definitions: **beats** are this periodic swelling and fading of amplitude when two close frequencies superpose; the **beat frequency** is f_beat = |f_a − f_s| = Δω/(2π), the rate at which the envelope maxima repeat. Note the factor care: the envelope cos(Δω t/2) has period 4π/Δω, but amplitude is its absolute value, maxima occur twice per envelope period, so beats repeat every T_beat = 2π/Δω = 1/f_beat. Confusing these two periods is the standard factor-of-two error in this topic.

## Energy exchange timing

At t = 0, x₁ has full amplitude 0.040 m, x₂ has none. The envelope of x₁ first reaches zero when Δω t/2 = π/2, i.e. at

$$t_{swap} = \pi/\Delta\omega$$

At that moment x₂'s envelope is maximal: the energy has (nearly) fully transferred. It returns to mass 1 at t = 2π/Δω = T_beat. So swap time is half the beat period. Bench system: Δω = 0.95 rad/s, t_swap = π/0.95 ≈ 3.3 s, T_beat ≈ 6.6 s. Meanwhile each mass oscillates at f_avg = ω_avg/(2π) = 10.48/6.28 ≈ 1.67 Hz, about 5.5 fast cycles per swap. Weak coupling (small Δω) means many fast cycles per swap — the graceful pendulum demonstration. For the L = 0.50 m pendulums of Topic 1, Δω = 0.22 rad/s, t_swap ≈ 14 s.

Why "nearly" fully? The transfer of *displacement amplitude* is complete in this ideal identical case, but at the swap instant a little energy sits in the coupling spring and in the small residual motion, and mass 2's amplitude is 0.040 m only in the envelope sense. With damping, each swap returns slightly less. With detuning (Topic 3), transfer is genuinely incomplete: if the mode shapes are (1, −0.26) and (0.26, 1), no superposition can cancel mass 1 completely while maximising mass 2, because neither mode has much of both. Maximum transferred fraction falls off roughly as 1/(1 + (detuning/splitting)²)-style; the practical rule from Topic 1 stands: mismatch must be small compared with splitting for a clean swap.

## Where the energy is, mode by mode

Each normal mode conserves its own energy. For the symmetric mode with amplitude A_s in q_s, energy is E_s = m ω_s² A_s² (both masses, kinetic plus spring potential; check: two masses each (1/2)mω²A² at max speed gives mω²A²). Similarly E_a = m ω_a² A_a². In Worked check 1, A_s = A_a = 0.020 m: E_s = 0.50 × 100 × 0.0004 = 0.020 J; E_a = 0.50 × 120 × 0.0004 = 0.024 J; total 0.044 J, matching Topic 2's spring-energy count. The modes hold fixed shares (45% and 55%) forever. The *masses* trade energy because at some instants the modes reinforce on mass 1 and cancel on mass 2, and half a beat later the reverse. Energy exchange is interference bookkeeping, not a substance flowing through the spring — although instant by instant the spring does do work on each mass, which is how the bookkeeping is enforced.

## Worked check 1: tuning by beats

A piano tuner strikes a 440 Hz fork and a string together and hears 3 beats per second. Then |f_string − 440| = 3 Hz: the string is at 437 or 443 Hz. Tightening the string slightly: if beats slow to 2 per second, it was flat and is approaching; if they speed to 4, it was sharp. Beats turn an unmeasurable 0.7% frequency difference into countable pulses. Same trick in electronics: heterodyne mixing, and in metrology, comparing oscillators. For coupled (not just superposed) oscillators the beat rate measures the splitting, hence the coupling: Δω = 2π/T_beat, and κ ≈ ω₀Δω for weak coupling. Timing swaps is thus a way to measure a coupling spring you cannot reach.

## Worked check 2: incomplete transfer with detuning

Topic 3's detuned system: ω₁ = 10, ω₂ = 8.0 rad/s, κ = 10 s⁻², modes at 8.45 and 10.61 rad/s with shapes (0.26, 1) and (1, −0.26) (unnormalised). Displace mass 1 only. Decomposing (1, 0) into these shapes: (1, 0) = α(0.26, 1) + β(1, −0.26). Solving, α ≈ 0.24, β ≈ 0.94 (check: x₁: 0.24×0.26 + 0.94 = 1.00; x₂: 0.24 − 0.94×0.26 ≈ 0). Mass 2's motion is 0.24 cos(8.45t) − 0.24 cos(10.61t) in units of the initial displacement: maximum amplitude about 0.49 of the initial displacement, never the full amount. Roughly a quarter of the energy (amplitude squared, same mass) reaches mass 2 at best. Detuning has throttled the exchange, exactly as the mode shapes warned.

> **Misconception:** "Beats are a third oscillation at the beat frequency, carrying energy back and forth." No physical quantity oscillates at Δω alone; the spectrum contains exactly two frequencies, ω_s and ω_a. The beat is a pattern in the envelope. A spectrum analyser on either mass shows two peaks, never one at Δω — unless a nonlinear element (your ear's envelope detection, a rectifier) manufactures the difference frequency.

One more practical consequence: because the swap time depends only on the splitting, and the splitting on coupling, a measured swap time is a measurement of coupling in systems where the coupling element is inaccessible — two resonators inside a sealed filter, two pendulums behind glass, two modes of a structure you may not dismantle. Time ten swaps with a stopwatch, divide, and you have Δω to a percent or better, because timing a slow envelope over many repetitions averages out reaction-time error. Fast quantities are often best measured through slow beats; that principle runs from piano tuning to precision metrology, where comparing two atomic clocks by their beat note is routine.

## Exercises

Calculation (solutions at the end):

1. Bench system: ω_avg, Δω, f_beat, T_beat, t_swap, fast cycles per swap.
2. Modes measured at f = 2.00 and 2.10 Hz. Find beat period and swap time.
3. Pendulums L = 1.0 m, κ = 0.49 s⁻². Find ω₀, ω_a, Δω, t_swap.
4. Weak coupling: ω₀ = 50 rad/s, desired t_swap = 2.0 s. Find required Δω and κ, and k_c if m = 0.10 kg.
5. In Worked check 1 of Topic 2, compute E_s, E_a, total, and compare with initial spring energy.
6. Two strings at 330 and 333 Hz sound together. Beat frequency? If one is tuned up by 1 Hz, new beat rate (two cases)?
7. x₁ envelope first zero at t = 5.0 s. Find Δω and f_beat. If ω₀ = 20 rad/s, estimate κ.
8. Detuned case of Worked check 2: estimate maximum fraction of energy reaching mass 2, and the beat period of the partial exchange.

Essay:

1. Explain the energy swap using only modes and interference, to someone who insists the spring must be carrying energy across like a bucket.
2. Why is beat counting more precise than directly measuring two close frequencies with a stopwatch and cycle counting? Quantify with the piano example.
3. A factory finds two identical machines on one slab alternately shaking hard. Explain with modes and beats, and give two design fixes (one coupling-based, one detuning-based).

### Solutions

1. ω_avg = 10.48 rad/s, Δω = 0.95 rad/s, f_beat = 0.152 Hz, T_beat = 6.6 s, t_swap = 3.3 s, cycles per swap ≈ 1.67 × 3.3 ≈ 5.5.
2. f_beat = 0.10 Hz, T_beat = 10 s, t_swap = 5.0 s.
3. ω₀ = √9.81 = 3.13 rad/s. ω_a = √(9.81 + 0.98) = 3.29 rad/s. Δω = 0.155 rad/s. t_swap = π/0.155 ≈ 20 s.
4. Δω = π/2.0 = 1.57 rad/s. κ ≈ ω₀Δω = 78.5 s⁻². k_c = mκ = 7.9 N/m. (Check weak: κ/ω₀² = 0.031, fine.)
5. E_s = 0.020 J, E_a = 0.024 J, total 0.044 J, equals (1/2)(50)(0.04)² + (1/2)(5)(0.04)² = 0.040 + 0.004 J.
6. 3 Hz. Tuned up: if it was 330 → 331, beat 2 Hz; if 333 → 334, beat 4 Hz. Direction of change tells which was higher.
7. Δω = π/5.0 = 0.628 rad/s; f_beat = 0.10 Hz. κ ≈ ω₀Δω = 12.6 s⁻².
8. Amplitude fraction ≈ 0.49, energy fraction ≈ 0.24. Beat period 2π/(10.61 − 8.45) = 2π/2.16 ≈ 2.9 s; partial swap every ≈1.45 s.

## Summary

Equal excitation of two close modes produces beats: fast oscillation at ω_avg inside a slow envelope, energy swapping every π/Δω, beat period 2π/Δω. Each mode keeps its own energy; detuning makes transfer incomplete by localising mode shapes. You can now predict swap times, measure coupling or mistuning from beats, and avoid the envelope factor-of-two trap. Forward: Topic 5 goes to three and more oscillators, where modes multiply and begin to resemble waves.
