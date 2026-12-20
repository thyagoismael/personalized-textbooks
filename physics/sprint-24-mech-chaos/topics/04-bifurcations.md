# 4. Bifurcations

Load a thin ruler end-on and push slowly. Nothing much happens, then at a definite load it bows sideways — suddenly, and to one side or the other. Turn up a faucet slowly and the drip pattern changes character at definite flow rates. Heat a fluid layer and still conduction gives way to rolling convection cells at a definite temperature difference. In each case a parameter crossed a threshold and the qualitative behaviour changed: equilibria appeared, vanished, or swapped stability. That event is a **bifurcation**, and recognizing its three standard types lets you predict thresholds instead of being surprised by them.

## Setup: families of systems

Write the system with a parameter: x' = f(x, r). For each r, find fixed points and stability (Topic 2). A **bifurcation point** is a parameter value where the number or stability of fixed points (or limit cycles) changes. The **bifurcation diagram** plots fixed-point position against r, solid for stable, dashed for unstable. Three one-dimensional types cover most of practice; a fourth, Hopf, needs two dimensions.

## Saddle-node: equilibria collide and vanish

Normal form: x' = r + x². For r < 0: two fixed points, x* = ±√(−r). f' = 2x, so x* = −√(−r) is stable, x* = +√(−r) unstable. At r = 0 they collide at 0 (semi-stable). For r > 0: none; flow is rightward everywhere, x runs away (in a real system, to some other attractor far away — the normal form is local). This is the generic way equilibria die: not by fading, but by annihilating with an unstable partner. Consequences: **hysteresis** and sudden jumps. A system resting on the stable branch as r increases slowly reaches r = 0, loses its equilibrium, and jumps to whatever distant state exists. Decreasing r afterward does not retrace the path; the return jump happens at a different parameter value, wherever the distant state's own saddle-node sits. Thermostats, snap-action switches, and tipping points in climate and circuits are saddle-node physics. Near the threshold, recovery from perturbations slows as f' → 0 — **critical slowing down**, an early-warning signal you can measure before the jump.

Worked check: x' = r + x² with r = −0.25. Fixed points ±0.5; stable at −0.5 with f' = −1, time constant 1. At r = −0.01: fixed points ±0.1, stable f' = −0.2, time constant 5. Same system, five times slower recovery, purely because the threshold is near. If your machine's recovery from bumps keeps getting slower as you raise a load, believe it.

## Transcritical and pitchfork: stability exchange and symmetry

**Transcritical**: x' = r x − x². Fixed points x* = 0 and x* = r exist for all r and exchange stability at r = 0: for r < 0, 0 is stable; for r > 0, x* = r is stable. This is the logistic model's transcritical at r = 0 (Topic 2, with K rescaled): extinction and carrying capacity trade roles.

**Pitchfork**: x' = r x − x³, the symmetric case. For r < 0: only x* = 0, stable. For r > 0: x* = 0 unstable, plus x* = ±√r, both stable (f' = r − 3x² = r − 3r = −2r < 0). The ruler buckling is this: straight state loses stability, two symmetric bowed states appear. This is the **supercritical** pitchfork — new stable states grow continuously from the threshold, amplitude √r. The **subcritical** version x' = r x + x³ − x⁵ (quintic term needed to bound growth) is the dangerous one: unstable branches exist for r < 0 and fold back at saddle-nodes, so a finite disturbance can kick the system to a large-amplitude state *before* the linear threshold, and hysteresis appears. If a structure can jump early under a bump, suspect subcriticality.

Worked check: x' = r x − x³ at r = 0.09. Stable states ±0.3, f' = −0.18, time constant about 5.6. Amplitude grows as √r: quadrupling r only doubles amplitude. Near threshold everything is slow and small — which is why detecting the exact threshold experimentally is hard, and why operating just past it gives a weak, easily disturbed state.

## Hopf: a fixed point gives birth to a limit cycle

In two dimensions, a stable spiral can lose stability when its eigenvalues cross the imaginary axis: τ passes through 0 with Δ > 0 (Topic 2's classification). Generically a small limit cycle is born around it. Normal form in polar coordinates: r' = μ r − r³, θ' = ω. For μ < 0: origin stable, no cycle. For μ > 0: origin unstable, stable limit cycle of radius √μ (supercritical Hopf). Amplitude again grows as a square root; frequency is near ω at birth. This is the onset of oscillation in electronic oscillators, aeroelastic flutter, chemical oscillators, and heartbeat models. The subcritical Hopf (r' = μ r + r³ − r⁵) again gives early jumps and hysteresis: large oscillations triggered by finite disturbances while the fixed point is still linearly stable.

Worked check: μ = 0.04, ω = 6 rad/s. Limit cycle radius √0.04 = 0.2, period ≈ 2π/6 ≈ 1.05 s. At μ = 0.25: radius 0.5, same approximate period. Amplitude is the sensitive readout of distance past threshold; frequency barely moves. In flutter testing, growing oscillation amplitude at nearly constant frequency as speed rises is exactly this signature, and the safe response is to back off before amplitude, not frequency, tells you too late.

## Imperfections unfold pitchforks

Perfect symmetry is a modelling fiction. Add a small constant imperfection: x' = r x − x³ + ε. The pitchfork breaks into a smooth branch plus a saddle-node pair. One bowed direction is now preferred, the transition in that direction is gradual, and the other direction is reachable only by a jump with hysteresis. Real rulers have slight initial curvature; real columns have load eccentricity. The lesson generalizes: symmetric bifurcation diagrams are organizing centres, and small imperfections select which branch reality takes. When a system "should" bifurcate symmetrically but always chooses one side, look for the imperfection, not for a mistake in the theory.

> **Misconception:** "Bifurcation means the system becomes chaotic or unpredictable." No. Most bifurcations are orderly: a new stable state or cycle appears and the system settles there predictably. Chaos typically arrives through a *cascade* of bifurcations (period doubling, Topic 7) or other routes, not from a single threshold. Equally wrong: "past the threshold, behaviour is a slightly bigger version of before." At a saddle-node the equilibrium ceases to exist; the jump is to a different state, possibly far away, possibly destructive. Thresholds are where extrapolation dies.

## Exercises

1. For x' = r − x²: find fixed points versus r, classify, state the bifurcation type and value. Sketch the bifurcation diagram in words.
2. x' = r + x², r = −1: fixed points, stability, time constant of the stable one. Repeat at r = −0.04 and comment on recovery speed.
3. Logistic x' = r x (1 − x): identify the transcritical bifurcation value and stability exchange. What is special about r = 0 physically?
4. Pitchfork x' = r x − x³ at r = 0.16: stable amplitudes, f' there, time constant. At what r is amplitude 1?
5. Subcritical pitchfork x' = r x + x³ − x⁵ at r = −0.1: show x* = 0 is stable, and find the nonzero fixed points by solving for u = x². Classify roughly by arrows or f'.
6. Hopf normal form r' = μ r − r³, θ' = 10: amplitude and period at μ = 0.09. What happens for μ < 0?
7. A system's recovery time constant grows from 1 s to 10 s as a load parameter increases toward a suspected saddle-node. Estimate how much closer to threshold (in r) it now is, using time constant scaling 1/√(−r) from the normal form.
8. Imperfect pitchfork x' = r x − x³ + 0.01 at r = 0: find the (single) fixed point approximately by solving x³ = 0.01, and say which side is preferred and why.

## Solutions

1. x* = ±√r for r > 0 (stable at +√r since f' = −2x; unstable at −√r), collide at r = 0, none for r < 0. Saddle-node at r = 0. Diagram: sideways parabola opening right, upper branch solid, lower dashed.
2. r = −1: x* = ±1, stable at −1, f' = −2, time constant 0.5. r = −0.04: x* = ±0.2, stable f' = −0.4, time constant 2.5. Five times slower near threshold: critical slowing down.
3. Fixed points 0 and 1 (for r ≠ 0). f' = r(1 − 2x): at 0, f' = r; at 1, f' = −r. For r < 0, extinction stable; for r > 0, carrying capacity stable. Transcritical at r = 0, where growth rate vanishes — population neither grows nor declines to first order.
4. Amplitude √0.16 = 0.4. f' = −2r = −0.32, time constant about 3.1. Amplitude 1 at r = 1.
5. f'(0) = r = −0.1 < 0, stable. Nonzero: −0.1 + u − u² = 0, u² − u + 0.1 = 0, u = (1 ± √0.6)/2 ≈ (1 ± 0.775)/2: u ≈ 0.113 and 0.887, x ≈ ±0.336 and ±0.942. Arrows (or f' = r + 3x² − 5x⁴): inner pair unstable (f' > 0), outer pair stable. So a bump past x ≈ 0.34 jumps to ≈ 0.94 despite linear stability of 0. That is subcritical danger, quantified.
6. Radius √0.09 = 0.3. Period 2π/10 ≈ 0.63. For μ < 0, origin is a stable spiral (in Cartesian form), trajectories decay, no cycle.
7. Time constant ∝ 1/√(−r). Ten times longer means √(−r) ten times smaller, so −r is 100 times smaller: distance to threshold shrank by factor 100. Slowing down is a sensitive proximity gauge.
8. x³ = 0.01 gives x ≈ 0.215. Positive side preferred: the imperfection ε > 0 biases flow rightward, so the surviving smooth branch sits at positive x even at r = 0, where the perfect system would sit at 0.

## Essay prompts

1. Explain hysteresis to a shopkeeper using a thermostat or a snap switch: why the turn-on and turn-off settings differ, and why that is a feature, not a defect. Name the bifurcation involved.
2. Supercritical versus subcritical: why is one a gentle onset and the other a trap? Use amplitude-versus-parameter behaviour and finite disturbances, and give one engineering example of each.
3. Critical slowing down is proposed as an early-warning signal for tipping points from ecosystems to power grids. What exactly would you measure, what scaling would you expect near a saddle-node, and what could fake the signal?

## Summary

A bifurcation is a parameter threshold where equilibria or cycles change number or stability. Saddle-node: stable and unstable fixed points collide and vanish, giving jumps and hysteresis. Transcritical: two branches exchange stability. Pitchfork: a symmetric state spawns two symmetric states, amplitude √r; subcritical versions allow early jumps under finite bumps. Hopf: a spiral's eigenvalues cross the imaginary axis and a limit cycle of radius √μ is born. Recovery slows near thresholds, and imperfections break symmetric diagrams into preferred branches.

What you can now do: identify bifurcation type from a normal form, compute branches, amplitudes, and time constants, predict hysteresis and critical slowing down, and distinguish gentle from dangerous onsets.

Forward link: Topic 5 studies the limit cycles Hopf creates, in the van der Pol oscillator; Topic 7 chains bifurcations into a cascade to chaos.
