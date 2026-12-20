# 2. Fixed Points and Stability

Balance a broom on your palm and you are fighting an equilibrium that exists but will not keep itself. Hang the same broom from a hook and the equilibrium keeps itself against every bump. Both are states where nothing moves; only one is usable. Finding equilibria is algebra. Deciding whether nearby motion returns, drifts, or runs away is stability analysis, and it is the single most reused tool in this sprint: bifurcations are stability changes, limit cycles are stable closed orbits, and chaos is instability everywhere along a trajectory.

## Definitions

For a one-dimensional autonomous equation x' = f(x), a **fixed point** (equilibrium) x* satisfies f(x*) = 0. Start exactly there and you stay there forever. Start nearby and three things can happen. The fixed point is **stable** if trajectories starting close stay close; **asymptotically stable** if they also converge to x* as t → ∞; **unstable** if some arbitrarily close starting points move away. In one dimension the picture is a flow on a line: arrows point right where f > 0, left where f < 0, and stability is read off the arrow pattern — arrows toward x* from both sides means asymptotically stable; away on both sides, unstable; toward on one side and away on the other, **semi-stable**.

The derivative test compresses this: linearize by writing x = x* + η with η small. Then η' ≈ f'(x*)η, so η(t) ≈ η(0) e^(f'(x*)t). If f'(x*) < 0, perturbations decay exponentially with time constant 1/|f'(x*)|: asymptotically stable. If f'(x*) > 0, they grow: unstable. If f'(x*) = 0, linearization says nothing and you must look at higher terms — the semi-stable and bifurcation cases live exactly there.

## Worked check 1: logistic growth in continuous time

Population (or a discharging market, or a chemical concentration) with carrying capacity: x' = r x (1 − x/K). Take r = 0.5 per year, K = 1000. Fixed points: x* = 0 and x* = 1000. f'(x) = r − 2rx/K. At 0: f' = 0.5 > 0, unstable — any seed population grows. At 1000: f' = 0.5 − 1.0 = −0.5 < 0, asymptotically stable, time constant 2 years. Check with arrows: at x = 500, f = 0.5×500×0.5 = 125 > 0, growing toward 1000. At x = 1500, f = 0.5×1500×(−0.5) = −375 < 0, falling toward 1000. Consistent. Note the time constant is set by r alone here; doubling r halves the recovery time but does not move K. Parameters that move equilibria and parameters that set rates are different levers — keep them separate when you design or diagnose a system.

## Worked check 2: three fixed points

x' = x − x³ = x(1 − x²). Fixed points 0, +1, −1. f'(x) = 1 − 3x². At 0: f' = 1 > 0, unstable. At ±1: f' = −2 < 0, asymptotically stable, time constant 0.5. Arrows: at x = 0.5, f = 0.5 − 0.125 > 0, flow right toward +1. At x = 2, f = 2 − 8 < 0, flow left toward +1. At x = −0.5, f < 0, flow toward −1. The unstable point at 0 is a **basin boundary**: initial sign decides the final state, and exactly at 0 you stay, in theory. In practice noise decides. This is the one-dimensional skeleton of a buckled beam, a flip-flop circuit, and a magnetized bit: two stable states separated by an unstable one. The set of initial conditions converging to a given attractor is its **basin of attraction**.

## Two dimensions: Jacobian and eigenvalues

For x' = f(x, y), y' = g(x, y), a fixed point solves f = g = 0. Linearize: perturbations obey η' = J η, where **J**, the **Jacobian matrix**, holds the partial derivatives at the fixed point. The eigenvalues λ of J decide local stability. Both with negative real part: asymptotically stable (a node if real, a spiral if complex). Any eigenvalue with positive real part: unstable. Real eigenvalues of opposite sign: a **saddle**, stable along one direction, unstable along another — the two-dimensional basin boundary. Purely imaginary eigenvalues: a linear centre; the nonlinear terms decide, slowly, whether trajectories spiral in, out, or close.

Useful compression: with trace τ = λ₁ + λ₂ and determinant Δ = λ₁λ₂, eigenvalues satisfy λ² − τλ + Δ = 0. Δ < 0 means saddle, always. Δ > 0 with τ < 0 means stable; τ > 0 unstable; τ² − 4Δ < 0 means spiral rather than node.

## Worked check 3: damped pendulum equilibria

θ' = ω, ω' = −(g/L) sin θ − c ω, with g/L = 9.81, c = 0.4. Equilibria: (0, 0) and (π, 0). Jacobian: [[0, 1], [−9.81 cos θ, −0.4]]. At θ = 0: τ = −0.4, Δ = 9.81. τ² − 4Δ < 0, so a stable spiral: eigenvalues λ = (−0.4 ± √(0.16 − 39.24))/2 = −0.2 ± 3.13i. Decay time constant 1/0.2 = 5 s, oscillation period 2π/3.13 ≈ 2.01 s — the familiar pendulum period, recovered from linearization. At θ = π: cos θ = −1, Δ = −9.81 < 0: saddle. Eigenvalues λ = (−0.4 ± √(0.16 + 39.24))/2 = (−0.4 ± 6.28)/2, giving λ ≈ 2.94 and −3.34. A perturbation along the unstable direction grows like e^(2.94t): it multiplies by about 19 every second. That number is why balancing the broom needs constant correction at human reaction speed, and why no passive mount holds an inverted pendulum.

## What linearization cannot say

Eigenvalues describe infinitesimal neighbourhoods. They do not give basin size, do not see other attractors, and fail exactly at f' = 0 or τ = 0, Δ > 0 — which is where bifurcations happen (Topic 4). A stable fixed point with a tiny basin is operationally fragile: a finite bump, not an infinitesimal one, is what the real world delivers. Always ask the second question: stable, yes — against how large a disturbance?

> **Misconception:** "Stable means the system returns after any disturbance, and unstable means it explodes." Both halves fail. Stability is local unless proven global; the double-well system above is stable at x = 1 against small pushes and switches to x = −1 under a large one. And instability usually means leaving the neighbourhood, not diverging to infinity — the inverted pendulum falls to the hanging state and stops there. Where trajectories go after leaving is a separate, global question, answered by phase portraits (Topic 3).

## Exercises

1. Find fixed points and stability for x' = 4x − x². Give time constants where stable.
2. x' = sin x. List fixed points in −2π ≤ x ≤ 2π and classify each by f' or arrows.
3. x' = x². Classify x* = 0 using arrows. What does f'(0) tell you, and why is that insufficient?
4. For x' = x − x³, start at x = 0.01. Estimate x after t = 2 using the linearized growth near 0, and state when that estimate must break down.
5. Compute τ, Δ, eigenvalues, and type for J = [[−1, 2], [−2, −1]].
6. Same for J = [[0, 1], [−1, 0]] and J = [[1, 0], [0, −2]]. Name each type.
7. Damped pendulum with g/L = 4, c = 0.2: find eigenvalues at (0,0) and (π,0), decay/growth rates, and oscillation period at the hanging state.
8. A tank level obeys h' = 2 − 0.5√h (h in metres, t in hours). Find the equilibrium level, f' there, and the time constant. Is it stable?

## Solutions

1. x(4 − x) = 0: x* = 0, 4. f' = 4 − 2x. At 0: f' = 4 > 0 unstable. At 4: f' = −4, stable, time constant 0.25.
2. Fixed points at multiples of π: −2π, −π, 0, π, 2π. f' = cos x: at even multiples cos = 1, unstable; at odd multiples cos = −1, asymptotically stable. Arrows confirm: sin x > 0 on (0, π) pushes right, away from 0, toward π.
3. f = x² ≥ 0 always: flow right on both sides. Left of 0 it approaches 0; right of 0 it leaves. Semi-stable. f'(0) = 0, so linearization is silent; the quadratic term decides.
4. Near 0, η' ≈ η, so x ≈ 0.01 e^t. At t = 2: ≈ 0.074. Breakdown when x is no longer small compared with 1, i.e. e^t ≈ 100, t ≈ 4.6; after that the −x³ term bends the trajectory toward +1 instead of infinity.
5. τ = −2, Δ = (−1)(−1) − (2)(−2) = 5. λ = (−2 ± √(4 − 20))/2 = −1 ± 2i. Stable spiral, decay time constant 1, period 2π/2 = π.
6. First: τ = 0, Δ = 1, λ = ±i, linear centre. Second: τ = −1, Δ = −2 < 0, λ = 1, −2, saddle.
7. At (0,0): J = [[0,1],[−4,−0.2]], τ = −0.2, Δ = 4, λ = −0.1 ± i√(4 − 0.01) ≈ −0.1 ± 2.00i. Decay time constant 10 s, period ≈ 3.14 s. At (π,0): Δ = −4, λ = (−0.2 ± √(0.04 + 16))/2 ≈ 1.90 and −2.10. Saddle; unstable growth e^(1.90t).
8. 2 = 0.5√h gives √h = 4, h* = 16 m. f'(h) = −0.25/√h, at 16: −0.0625 per hour. Stable, time constant 16 h. Check arrows: below 16 inflow wins, above it outflow wins. (16 m is a tall tank; the numbers are the exercise's, the method is the point.)

## Essay prompts

1. Explain to a shopkeeper why a hanging sign settles after a bump but a broom balanced on its handle does not, using the words equilibrium and perturbation but no eigenvalues. Then add one sentence with the growth rate idea in plain language.
2. "The equilibrium is stable, so the design is safe." Give two distinct ways this can still fail in practice, one about basin size and one about parameters drifting (Topic 4 preview), with a concrete system for each.
3. Why does f'(x*) = 0 not mean "neutral, stays where put"? Use x' = x² and x' = −x³ to show two different behaviours hiding behind the same derivative.

## Summary

Fixed points satisfy f(x*) = 0; in one dimension arrows or the sign of f'(x*) classify them, with exponential approach or departure at rate |f'(x*)|. In two dimensions the Jacobian's eigenvalues classify nodes, spirals, saddles, and centres via trace and determinant. Stability is local: basins have boundaries, often set by saddles or unstable points, and linearization is silent exactly where behaviour changes character.

What you can now do: find and classify fixed points in one and two dimensions, compute decay/growth rates and oscillation periods from eigenvalues, identify basin boundaries, and state the limits of a local analysis.

Forward link: Topic 3 draws the global picture these local analyses sample; saddles and their separatrices return in Topics 4 and 8, and eigenvalue sign changes become bifurcations.
