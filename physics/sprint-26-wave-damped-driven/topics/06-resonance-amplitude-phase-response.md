# 6. Resonance: Amplitude and Phase Response

A singer sustains one note and a wine glass shatters; the same singer, equally loud, a semitone off, and nothing happens. Soldiers break step crossing bridges — an old rule, older than the mathematics — because rhythmic footfalls near a bridge's natural frequency build dangerous amplitude from trivial force. Resonance is the most consequential phenomenon in this sprint: it is how radios select one station from thousands, how instruments amplify faint signals, and how structures that easily carry static loads are destroyed by small periodic ones. This topic makes resonance precise: where the peak is, how high, how sharp, and what the phase does.

## Where the peak actually is

Three frequencies must not be confused. The **natural frequency** ω₀ = √(k/m) is a property of the undamped system. The **damped frequency** ω_d = ω₀√(1 − ζ²) is the free ringing frequency. The **resonance peak frequency** ω_peak, where driven amplitude A(ω) is maximal, is

$$ω_peak = ω₀ √(1 - 2ζ²), \qquad valid\ for\ ζ < 1/√2$$

For light damping all three nearly coincide; for ζ = 0.02 they differ by less than 0.1%. For ζ = 0.3, ω_peak ≈ 0.91 ω₀, a real shift. For ζ ≥ 1/√2 ≈ 0.707 there is no peak at all: amplitude falls monotonically from its static value. A heavily damped system cannot resonate in the amplitude sense, which is sometimes exactly the design goal.

Peak amplitude is A_max = x_st / (2ζ√(1 − ζ²)), approximately x_st/(2ζ) for light damping. The **amplification factor** at resonance, A_res/x_st ≈ 1/(2ζ), is the number that destroys structures and enables radios. ζ = 0.02 gives 25; ζ = 0.001 (a good tuning fork, a quartz crystal far better) gives 500; structural steel buildings have ζ around 0.01–0.02, amplification 25–50 if driven exactly at a modal frequency, which is why earthquake and wind design cares so intensely about frequencies and damping.

Velocity and power resonate exactly at ω₀, for any damping: velocity amplitude v_amp = ω A(ω) peaks where the denominator's reactive part vanishes. Displacement peak sits slightly below ω₀ because A includes the 1/ω weighting. For most engineering the distinction is small, but in precision instruments and in exams it is exactly the kind of detail that separates understanding from formula recall. State which resonance you mean.

## Phase response

Phase lag φ sweeps from 0 at low frequency through exactly 90° at ω = ω₀ to 180° at high frequency. The sweep is gentle for large ζ and abrupt for small ζ: with ζ = 0.02, most of the 180° flip happens within a few percent of ω₀ (Topic 5, Exercise 2: 21° at 19 rad/s, 158° at 21 rad/s, for ω₀ = 20). Phase is measurable more precisely than amplitude near resonance because it changes fastest there; frequency-locking electronics (phase-locked loops, quartz oscillator circuits, atomic clocks) exploit exactly this steep phase slope to hold a system on resonance. A steep phase response is a sensitive frequency detector.

## Worked example 1: how sharp, how tall

Recurring system: ω₀ = 20 rad/s, ζ = 0.020, x_st = 0.010 m at F₀ = 2.0 N. Peak frequency ω_peak = 20√(1 − 0.0008) ≈ 19.992 rad/s. A_max ≈ 0.010/(0.040 × 0.9998) ≈ 0.250 m. Amplification 25. Amplitude falls to half the peak (0.125 m) at frequencies roughly ω₀ ± √3 γ = 20 ± 0.69 rad/s — a width of about 1.4 rad/s, 7% of ω₀, for half amplitude. Topic 7 defines bandwidth by half power (amplitude/√2) instead, giving the cleaner Δω = 2γ = 0.80 rad/s.

Now reduce damping tenfold, b = 0.040, ζ = 0.002: amplification 250, A_max ≈ 2.5 m from the same 2 N force — in practice the spring would yield, hit stops, or go nonlinear long before. The linear model predicts its own breakdown: always check whether predicted amplitude is physically survivable. Real resonance is limited by nonlinearity, by damping rising with amplitude, or by destruction. The mathematics tells you where to worry; materials decide what happens next.

## Worked example 2: a floor that bounces

An office floor has a vertical mode at f₀ = 6.0 Hz with ζ = 0.01. Walking footfalls apply a periodic component near 2 Hz per step, but the second and third harmonics of the footfall force reach 4 and 6 Hz. The 6 Hz harmonic, perhaps only 50 N in amplitude, drives the mode near resonance with amplification 1/(2ζ) = 50. If modal stiffness gives static deflection 0.02 mm under 50 N, resonant amplitude is about 1.0 mm at 6 Hz — acceleration amplitude ω²A = (37.7)² × 0.001 ≈ 1.42 m/s², about 0.14 g, clearly felt and enough to annoy occupants and disturb sensitive equipment. Fixes follow the formula: add damping (tuned mass damper, Topic 8), stiffen to move f₀ away from harmonics, add mass, or restrict rhythmic activity (aerobics classes are banned from some floors for exactly this reason). Note the diagnosis required harmonics: a periodic force is not a pure cosine, and Fourier analysis (earlier sprint) decomposes it into components, each driving the system at its own frequency. Resonance selects the component that matches.

> **Misconception:** "Resonance means the driving frequency exactly equals the natural frequency, and then amplitude becomes infinite." Both halves fail. Amplitude is large over a band around ω₀ whose width is set by damping, not only at a point; and amplitude is finite whenever damping is nonzero, A_max ≈ x_st/(2ζ). Infinite amplitude is the idealisation b = 0, which no real system reaches. The practical questions are always: how large, over what bandwidth, and can the structure survive it?

## Resonance in series and parallel: the electrical twin

An RLC series circuit obeys the identical equation with charge q in place of x, inductance L in place of m, resistance R in place of b, and 1/C in place of k. Resonance at ω₀ = 1/√(LC) is how every radio tuner, filter, and oscillator works. The analogy is exact, not metaphorical: solve one, you have solved both. It also runs in reverse — mechanical designers borrow electrical filter theory, and electrical engineers model loudspeaker cones and quartz crystals as mechanical oscillators. When you meet impedance, bandwidth, and Q in electronics, you are meeting this sprint again in different units.

## Avoiding and exploiting resonance

Exploit: radio and TV tuning, musical instrument bodies, laser cavities, MRI (nuclear spins resonating at radio frequency in a magnetic field), energy harvesting from vibration, resonant sensors that detect tiny mass changes as frequency shifts. Avoid: machinery mounts (keep r away from 1, isolate above √2), bridges and buildings (damping, tuned mass dampers, aerodynamic shaping against vortex shedding), aircraft flutter (a self-excited aeroelastic resonance that destroyed early prototypes), pipelines and exhausts (mufflers are anti-resonance devices). In every case the workflow is the same: find ω₀ and ζ, find the driving frequencies present including harmonics, compute amplification, compare with allowable amplitude or stress, then move a frequency, add damping, or limit the drive.

## Exercises

1. ω₀ = 100 rad/s, ζ = 0.05, x_st = 1.0 mm. Find ω_peak, A_max, amplification, and phase at ω₀.
2. Same system with ζ = 0.80. Is there an amplitude peak? What is A at ω = ω₀ in units of x_st, and what is the maximum A over all ω?
3. A structure has f₀ = 2.0 Hz, ζ = 0.015. A periodic force harmonic at 2.0 Hz gives x_st = 0.5 mm. Estimate resonant amplitude and acceleration amplitude.
4. Recurring system: at what frequencies is amplitude half its resonant value? (Use A ≈ x_st/√[(1 − r²)² + (2ζr)²] and approximate near r = 1, or solve numerically by trial.) Compare with Δω = 2γ.
5. Show that velocity amplitude peaks exactly at ω₀. Hint: v_amp = ω F₀/√[(k − mω²)² + (bω)²]; divide numerator and denominator by ω.
6. A radio tuner is an RLC circuit with f₀ = 100 MHz and ζ = 0.001. Amplification at resonance? What happens to selectivity if resistance doubles?
7. A machine runs at 1500 rpm (25 Hz) on a mount with f₀ = 25 Hz, ζ = 0.05. During start-up it sweeps through resonance and dwells there briefly. Estimate amplification at dwell, and suggest two fixes with their trade-offs.
8. Phase measurement: ζ = 0.02, ω₀ = 20 rad/s. Estimate φ at ω = 19.6 and 20.4 rad/s. Why is phase a sensitive frequency indicator here?

## Solutions

1. ω_peak = 100√(1 − 0.005) ≈ 99.7 rad/s. A_max ≈ 1.0 mm/(2 × 0.05 × √(1 − 0.0025)) ≈ 10.0 mm. Amplification ≈ 10. φ(ω₀) = 90°.
2. ζ = 0.80 > 0.707: no peak; A decreases monotonically from x_st. At ω₀, A/x_st = 1/(2ζ) = 0.625. Maximum is x_st at ω = 0. Heavy damping has abolished resonance.
3. Amplification ≈ 1/(2 × 0.015) ≈ 33. A ≈ 33 × 0.5 mm ≈ 16.7 mm. Acceleration amplitude = ω₀² A = (12.57)² × 0.0167 ≈ 2.64 m/s², about 0.27 g. Severe for occupants; this is why such modes get dampers.
4. Half of 0.25 m is 0.125 m, ratio A/x_st = 12.5. Near r = 1, (1 − r²) ≈ −2(r − 1). Solving 1/√[4(r−1)² + (0.04)²] = 12.5 gives 4(r−1)² = 0.0064 − 0.0016 = 0.0048, |r − 1| ≈ 0.0346, so ω ≈ 19.3 and 20.7 rad/s, width ≈ 1.39 rad/s. Half-power width 2γ = 0.80 rad/s is narrower, because half power means amplitude/√2 ≈ 0.707 of peak, not half.
5. v_amp = F₀/√[(k/ω − mω)² + b²]. Denominator is minimised when k/ω = mω, i.e. ω² = k/m = ω₀². So velocity (and average power, proportional to v_amp²) peak exactly at ω₀ for any b.
6. Amplification ≈ 1/(2ζ) = 500. Doubling R doubles ζ, halves amplification to 250, and doubles bandwidth: less selective, neighbouring stations bleed through. Selectivity and signal strength trade against each other through damping.
7. Amplification ≈ 1/(2 × 0.05) = 10 at dwell: ten times static deflection, likely destructive or at least violent. Fixes: soften mount to f₀ ≈ 8 Hz so running r ≈ 3.1 (isolation, but larger static sag and start-up still crosses resonance, faster); or stiffen to f₀ ≈ 60 Hz so r ≈ 0.42 (no crossing, but transmits vibration, needs rigid foundation); or add damping to cut peak while accepting worse high-frequency isolation. Real designs often combine soft mount plus damping for the crossing.
8. ω = 19.6: k − mω² = 200 − 192.1 = 7.9; bω = 7.84; φ = atan(7.84/7.9) ≈ 45°. ω = 20.4: k − mω² = 200 − 208.1 = −8.1; bω = 8.16; φ ≈ 135°. A 4% frequency span swings phase 90°. Near resonance phase slope is enormous for small ζ, so a phase detector locates ω₀ precisely even when amplitude measurement is noisy.

## Essay prompts

1. The wine glass and the bridge: explain both with amplification 1/(2ζ) and bandwidth, and why breaking step works even though the soldiers' total force is unchanged.
2. "Resonance is dangerous and should always be designed out." Refute with at least three technologies that depend on resonance, stating what ζ each wants and why.
3. A floor vibrates under walking even though step frequency is far below the floor's natural frequency. Explain using harmonics, and describe how you would diagnose which harmonic is responsible with a phone accelerometer.

## Summary

Resonance is large response over a damping-controlled band near ω₀, not infinite response at a point. Displacement peaks at ω₀√(1 − 2ζ²) with amplification about 1/(2ζ), vanishing for ζ ≥ 0.707; velocity and power peak exactly at ω₀. Phase sweeps 0° to 180°, through 90° at ω₀, most steeply when ζ is small — the basis of frequency locking and of structural danger alike.

What you can now do: locate and size a resonance peak, estimate amplification and internal forces, read phase response, and choose between exploiting resonance and designing it out.

Forward link: Topic 7 packages sharpness, bandwidth, and energy ratio into the quality factor Q, the single number that summarises a resonator (wave-damped-driven).
