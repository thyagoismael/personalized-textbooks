# 4. Energy Loss and the Logarithmic Decrement

Watch a pendulum in a quiet room and mark its extreme positions against a ruler taped to the wall: 40 cm, 38, 36, 34.5, 33... The steps shrink. Each swing, friction and air take a cut of the energy, and the cut is proportional to what is there. That proportionality is why the decay is exponential, why a single number — the logarithmic decrement — summarises the loss, and why you can measure damping of a bridge, a string, or a machine mount with nothing but peak readings and a stopwatch. This topic does the energy accounting properly, because energy is what damping actually removes; amplitude is just its visible shadow.

## Energy of the damped oscillator

Mechanical energy is kinetic plus spring potential:

$$E = (1/2) m v² + (1/2) k x²$$

Differentiate and use the equation of motion m x'' + b x' + k x = 0:

dE/dt = m v a + k x v = v (m a + k x) = v (−b v) = −b v².

So **dE/dt = −b v²**: energy leaves at a rate set by damping coefficient times velocity squared, always negative or zero, fastest at the centre of the swing where speed peaks, zero at the turning points. The lost energy becomes heat in the damper, the air, the material. Nothing is destroyed; it is degraded from organised oscillation to random molecular motion, which is why the process does not spontaneously reverse.

For light damping, amplitude A(t) = A₀ e^(−γ t) and energy, proportional to amplitude squared, follows

$$E(t) ≈ E₀ e^(-2γ t)$$

Energy decays twice as fast as amplitude: its time constant is τ_E = 1/(2γ), half the amplitude time constant. The recurring system released from 0.100 m starts with E₀ = (1/2)(200)(0.100)² = 1.0 J. With γ = 0.40 s⁻¹, after 1.25 s (one energy time constant) E ≈ 0.37 J; after 2.5 s, E ≈ 0.135 J while amplitude is still 37% of initial. Confusing amplitude halving with energy halving is a factor-of-two error in time; keep them separate. Amplitude halves in ln 2/γ; energy halves in ln 2/(2γ).

Averaged over a cycle, the loss rate is ⟨dE/dt⟩ = −2γ E (for light damping), i.e. each cycle removes a fixed fraction of the remaining energy. That fixed-fraction property is the deep reason exponentials appear everywhere in this sprint.

## Logarithmic decrement

Measure successive peak amplitudes on the same side, A_n and A_(n+1), one full period apart. Their ratio is constant for viscous damping. The **logarithmic decrement** δ (delta) is

$$δ = ln(A_n / A_(n+1)) = γ T_d = 2πγ/ω_d ≈ 2πζ \quad (light\ damping)$$

It is dimensionless: the natural log of how much amplitude shrinks per cycle. From δ you get everything: γ = δ/T_d, ζ ≈ δ/(2π), and (Topic 7) Q ≈ π/δ. Measuring over many cycles beats measuring one: δ = (1/N) ln(A₀/A_N) averages out ruler error. This is the standard laboratory method — pluck, record peaks, take logs, fit a straight line of ln A against cycle number; slope is −δ. If the plot is not straight, damping is not viscous: a straight line in A itself means dry friction; curvature the other way suggests quadratic drag. The plot is a diagnostic, not just a measurement.

Recurring system: δ = γ T_d = 0.40 × 0.314 ≈ 0.126. Each cycle amplitude multiplies by e^(−0.126) ≈ 0.882, an 11.8% drop per cycle; energy multiplies by 0.882² ≈ 0.778, a 22.2% loss per cycle. Amplitude halves every ln 2/δ ≈ 5.5 cycles. Check against Topic 2: halving time ln 2/γ = 1.73 s, divided by period 0.314 s gives 5.5 cycles. Consistent.

## Worked example 1: measuring a string's damping

A guitar string's vibration amplitude, picked up by a phone microphone app in arbitrary units, reads peak 100 at cycle 0 and 40 after 200 cycles at f = 196 Hz. Then δ = (1/200) ln(100/40) = ln 2.5 / 200 ≈ 0.916/200 ≈ 0.00458 per cycle. γ = δ/T_d = δ f ≈ 0.00458 × 196 ≈ 0.90 s⁻¹, so τ = 1.1 s. ζ ≈ δ/(2π) ≈ 7.3×10⁻⁴. Energy per cycle falls by factor e^(−2δ) ≈ 0.991, under 1% per cycle — yet at 196 cycles per second that is rapid in clock time. Per-cycle and per-second statements must not be mixed; δ is per cycle, γ per second, and frequency converts between them.

## Worked example 2: where does the energy go in a shock absorber?

Car corner from Topic 1: m = 320 kg, k = 20,000 N/m, b = 2500 N·s/m, ζ ≈ 0.49. A bump displaces the wheel so the spring compresses an extra 0.050 m. Stored extra energy ≈ (1/2) k x² = 0.5 × 20,000 × 0.0025 = 25 J. Nearly all of it ends as heat in the damper oil within a second or so. On a rough road, bumps arrive continuously; if the damper must absorb, say, 25 J twice per second, that is 50 W of heating in a small oil volume — which is why dampers get hot, why oil viscosity (and ζ) falls on long rough descents, and why rally cars use large reservoirs and cooling. Energy accounting turns "the shocks faded" into a number you can design against.

Instantaneous check: peak velocity in that event is roughly ω₀ A = 7.9 × 0.050 ≈ 0.40 m/s, so peak dissipation b v² = 2500 × 0.16 = 400 W, briefly. Average over the decay is far lower. Peak versus average matters for both heating and for force transmitted to the body: peak damper force b v ≈ 1000 N, comparable to the spring force k x = 1000 N. At ζ near 0.5, damper and spring forces are partners, not a main force and a correction.

## Dry friction contrast, quantitatively

With dry friction force F_f constant, energy lost per cycle is F_f times distance travelled, about 4 F_f A for amplitude A. Since E = (1/2) k A², working through dE gives amplitude dropping by a constant 4 F_f/k per cycle — a straight-line decay to a stop in finite time, possibly stuck off-centre. Viscous decay never truly finishes (exponential tail) and always centres. Observing whether a system stops dead off-centre or creeps asymptotically to centre tells you which friction dominates. Old clock pendulums, sliding machine parts, and structures with bolted joints (which slip microscopically) often show the dry-friction signature; that joint slip is, in fact, a major source of damping in steel structures, and it is why their effective ζ depends on amplitude.

> **Misconception:** "If amplitude halves, half the energy is gone." No: energy goes as amplitude squared, so halved amplitude means one quarter of the energy remains; three quarters was dissipated. The same square law runs through acoustics and vibration severity: a structure vibrating at half the amplitude is not half as stressed in energy terms, it carries a quarter of the energy. Conversely, to halve the energy you need only reduce amplitude to 71%.

## Exercises

1. Recurring system, E₀ = 1.0 J, γ = 0.40 s⁻¹. Find E and amplitude ratio after 1.0 s, 2.5 s, and 5.0 s.
2. Peaks of an oscillator read 60, 48, 38.4 mm on successive cycles. Find δ, the per-cycle amplitude and energy ratios, and ζ (light damping approx).
3. An oscillator at f_d = 5.0 Hz has δ = 0.20. Find γ, τ, ζ, and cycles for amplitude to fall to 10%.
4. Amplitude falls to 1/e in 30 cycles. Find δ and ζ. How many cycles for energy to fall to 1/e?
5. m = 0.50 kg, b = 0.40 N·s/m, instantaneous v = 1.5 m/s. Find instantaneous dissipation rate. If E at that moment is 0.80 J, what fraction of E is lost per second at that instant?
6. A pendulum bob (m = 2.0 kg) swings with amplitude decaying from 0.30 m to 0.29 m in one 2.0 s period, k-equivalent such that E = (1/2) m ω₀² A² with ω₀ = π rad/s. Estimate energy lost per cycle and average power dissipated.
7. Dry friction: k = 200 N/m, F_f = 0.50 N, initial amplitude 0.100 m. Amplitude drop per cycle? After how many cycles does it stop, roughly, and where can it stick?
8. A machine mount's peak readings: 10.0, 7.0, 4.9, 3.4 mm on successive cycles. Test viscous versus dry-friction decay. Estimate δ and ζ.

## Solutions

1. E = e^(−0.80 t) J; amplitude ratio e^(−0.40 t). t = 1.0: E = 0.449 J, ratio 0.670. t = 2.5: E = 0.135 J, ratio 0.368. t = 5.0: E = 0.0183 J, ratio 0.135. Note E ratio is amplitude ratio squared each time.
2. Ratio per cycle 48/60 = 0.80 (and 38.4/48 = 0.80, consistent). δ = ln(1/0.80) ≈ 0.223. Energy ratio 0.64 per cycle, 36% lost. ζ ≈ δ/(2π) ≈ 0.0355.
3. γ = δ f_d = 0.20 × 5.0 = 1.0 s⁻¹. τ = 1.0 s. ζ ≈ 0.20/(2π) ≈ 0.0318. Cycles to 10%: ln 10/δ = 2.303/0.20 ≈ 11.5 cycles (2.3 s; check e^(−γ t) = e^(−2.3) = 0.10).
4. δ = 1/30 ≈ 0.0333 per cycle. ζ ≈ 0.0333/(2π) ≈ 0.0053. Energy exponent is double, so energy reaches 1/e in 15 cycles.
5. dE/dt = −b v² = −0.40 × 2.25 = −0.90 W. Fraction per second at that instant: 0.90/0.80 ≈ 1.1 s⁻¹, i.e. losing at a rate of about 110% of current energy per second — possible because the rate itself falls as v falls; it does not mean energy goes negative.
6. E = 0.5 × 2.0 × π² × A² ≈ 9.87 A². At A = 0.30: 0.888 J. At 0.29: 0.830 J. Loss ≈ 0.058 J per 2.0 s cycle, average power ≈ 0.029 W. Small numbers, but they are the entire heating of the pivot and air by this pendulum.
7. Drop per cycle = 4 F_f/k = 4 × 0.50/200 = 0.010 m. From 0.100 m, about 10 cycles to stop. It can stick anywhere spring force cannot beat friction: |x| ≤ F_f/k = 0.0025 m, a 5 mm dead zone around centre.
8. Ratios: 7.0/10.0 = 0.70, 4.9/7.0 = 0.70, 3.4/4.9 ≈ 0.69. Constant ratio: viscous. Differences (3.0, 2.1, 1.5) are not constant, ruling out dry friction. δ = ln(1/0.70) ≈ 0.357, ζ ≈ 0.0568.

## Essay prompts

1. Explain why exponential decay is the fingerprint of a loss proportional to what remains, and give two non-mechanical examples (radioactive decay, cooling, capacitor discharge) where the same mathematics appears. What breaks the analogy in each?
2. You suspect a structure's damping comes from bolted joints slipping, not material viscosity. What decay plot would confirm it, and why does the distinction matter for predicting response to a much larger earthquake?
3. "Amplitude halved, so the problem is half solved." Attack this using energy, stress, and fatigue: what actually scales with amplitude, and what with its square?

## Summary

Damping drains energy at dE/dt = −b v²; for light damping E ≈ E₀ e^(−2γ t), twice as fast as amplitude. The logarithmic decrement δ = ln(A_n/A_(n+1)) = γ T_d ≈ 2πζ packages per-cycle loss into one measurable number, extracted from peak ratios over many cycles. Constant ratio per cycle means viscous; constant drop means dry friction; the decay plot tells you which physics you have.

What you can now do: compute energy loss rates and remaining energy, measure δ, γ, and ζ from peak data, and diagnose the damping mechanism from the shape of decay.

Forward link: Topic 5 adds a periodic driving force; in steady state the drive replaces exactly the energy this topic showed being lost each cycle (wave-damped-driven).
