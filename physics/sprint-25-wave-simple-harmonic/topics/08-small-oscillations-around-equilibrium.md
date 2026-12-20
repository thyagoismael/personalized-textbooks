# 8. Small Oscillations Around Equilibrium: The General Method

A marble in a bowl, a boat bobbing at a dock, an atom in a crystal lattice, a pendulum, a spring, a floating hydrometer, a molecule vibrating. Disturb any of them slightly from a stable equilibrium and they oscillate, approximately sinusoidally, with a period you can compute by one universal recipe. This topic states that recipe. It is arguably the most useful single method in mechanics: find the potential energy U(x), locate its minimum, measure its curvature there, and read off ω = √(U''(x₀)/m). Everything in this sprint is a special case. Master this and unfamiliar oscillators stop being unfamiliar; they become exercises in writing down U.

## Why everything oscillates like a spring, near equilibrium

Consider a particle moving in one dimension under a conservative force, potential energy U(x). Force F = −dU/dx. **Equilibrium** points satisfy dU/dx = 0: force zero. Equilibrium is **stable** if U has a minimum there (displace slightly, force pushes back), **unstable** if a maximum (displace slightly, force pushes away), neutral if flat.

Expand U in a Taylor series about a stable equilibrium x₀. Let ξ = x − x₀, small displacement. Then:

U(x₀ + ξ) ≈ U(x₀) + U'(x₀)ξ + (1/2)U''(x₀)ξ² + (1/6)U'''(x₀)ξ³ + ...

At equilibrium U'(x₀) = 0. The constant U(x₀) does not affect forces. For sufficiently small ξ, the quadratic term dominates the cubic and higher terms (ξ² beats ξ³ when ξ is small, in suitable units). So:

U ≈ constant + (1/2) k_eff ξ², with k_eff = U''(x₀)

Force F = −dU/dξ ≈ −k_eff ξ. That is Hooke's law with effective spring constant equal to the **curvature** of the potential at its minimum. Equation of motion mξ'' = −k_eff ξ, hence:

$$ \omega = \sqrt{U''(x_0)/m}, \qquad T = 2\pi\sqrt{m/U''(x_0)} $$

This is why SHM is everywhere: any smooth potential looks like a parabola sufficiently close to its minimum, and a parabola is a spring. The approximation improves as amplitude shrinks; the corrections (amplitude-dependent period, harmonics) come from the cubic and higher terms you dropped. The pendulum is the worked example you already own: U(θ) = mgL(1 − cos θ) ≈ (1/2)mgL θ² for small θ, curvature mgL with respect to θ, inertia mL², ω = √(mgL/(mL²)) = √(g/L). The method reproduces Topic 5 in two lines, and tells you the correction comes from the θ⁴ term in cos.

For angular oscillation, replace m by moment of inertia I and U'' by d²U/dθ²: ω = √(U''(θ₀)/I). Physical pendulum: U = −mgd cos θ (zero at pivot height, say), U''(0) = mgd, ω = √(mgd/I). Topic 6 recovered. Torsion: U = (1/2)κθ², U'' = κ, ω = √(κ/I). One formula, every oscillator in the sprint.

## The recipe, step by step

1. Choose a coordinate (x, θ, height, volume — whatever describes the configuration) and write total potential energy U in that coordinate, including gravity, springs, buoyancy, electrostatics, whatever acts. Kinetic energy must be (1/2)m_eff (coordinate velocity)²; identify m_eff (mass, moment of inertia, or reduced mass).
2. Find equilibrium: solve U' = 0. Check stability: U'' > 0 stable, U'' < 0 unstable (no oscillation; exponential departure instead), U'' = 0 needs higher-order analysis.
3. Compute curvature k_eff = U''(x₀).
4. ω = √(k_eff/m_eff), T = 2π/ω. State the small-amplitude condition and estimate where it fails (compare cubic term with quadratic at your amplitude).

Failure modes are instructive. If U'' < 0 (inverted pendulum, ball on hilltop), the equation is ξ'' = +|k_eff/m| ξ, solutions are exponentials e^{±λt}, not oscillations: instability with growth rate λ = √(|U''|/m). Control systems exist to stabilise such equilibria actively — balancing a broom, Segway, rocket attitude. If U'' = 0 but U'''' > 0 (very flat minimum, U ∝ ξ⁴), oscillation still occurs but period depends strongly on amplitude; the linear recipe silently fails. Always check U'' is actually positive and dominant.

## Worked examples beyond springs

Example 1: floating block (buoyancy oscillator). A uniform block, cross-sectional area S (horizontal), mass m, floats in liquid density ρ. Push it down by ξ; extra submerged volume Sξ gives extra buoyant force ρgSξ upward. So k_eff = ρgS, ω = √(ρgS/m). Numbers: S = 0.010 m² (10 cm × 10 cm), m = 0.50 kg, ρ = 1000 kg/m³: k_eff = 1000 × 9.81 × 0.010 = 98.1 N/m, ω = √(98.1/0.50) ≈ 14.0 rad/s, T ≈ 0.45 s. A hydrometer or buoy bobbing at about two cycles per second: plausible. Ships heaving and rolling are this physics with geometry; naval architects compute metacentric height, which is curvature of the potential in disguise. Stability of a ship is U'' > 0 for roll angle; negative metacentric height means capsizing, an unstable equilibrium. Same mathematics, lives at stake.

Example 2: mass between two springs, or spring plus gravity, already done — the recipe returns k_eff as sum of curvatures. Potentials add, curvatures add. Two springs in parallel: U = (1/2)(k₁ + k₂)x². Gravity adds a linear term mgx, shifting equilibrium, adding zero curvature: Topic 1's cancellation, seen from above. Constant forces never change ω. That one sentence solves a family of exam and design questions.

Example 3: diatomic molecule. Two atoms, reduced mass μ, bond potential near minimum approximated by U ≈ (1/2)k_eff (r − r₀)² with k_eff ≈ 500 N/m for a stiff bond, μ ≈ 1.0×10⁻²⁶ kg (order of a light atom pair). ω = √(500/1.0×10⁻²⁶) = √(5×10²⁸) ≈ 2.2×10¹⁴ rad/s, f ≈ 3.5×10¹³ Hz, infrared. Molecular vibrations absorb infrared light at these frequencies; spectroscopy measures k_eff of chemical bonds this way. Same recipe, fourteen orders of magnitude away from the workshop spring. That reach is why this method is worth internalising.

Example 4: bead on a parabolic wire, U = (1/2)αx² effectively (height proportional to x²), gives exact SHM at any amplitude because the potential is exactly quadratic — the one geometry where the approximation is exact. Cycloidal pendulum (Huygens) similarly makes period exactly amplitude-independent. Exceptions that prove the rule: exact SHM needs exactly quadratic U.

## Coupled and multi-coordinate glimpse

Real systems have many coordinates: a building swaying in two directions, atoms in a lattice, a double pendulum. Small oscillations then decompose into **normal modes**: collective patterns each oscillating at its own frequency, found by diagonalising the curvature matrix (Hessian of U) against the inertia matrix. That is linear algebra (mech-linear-algebra in the graph) applied to this topic's idea, and it underlies structural vibration, molecular spectra, and phonons in solids. You do not need the machinery yet; know that the single-coordinate recipe generalises, and that "find the modes" is the professional form of "find ω".

> **Misconception:** "Small oscillations means the amplitude must be tiny in absolute terms, like millimetres, for SHM to apply." Small is relative to the scale over which U departs from a parabola. A pendulum of length 10 m swinging ±1 m at the bob (θ₀ = 0.1 rad) is well within SHM; a molecular bond displaced by 0.1 nm may already be strongly anharmonic. Judge smallness by the ratio of cubic to quadratic terms, or equivalently by whether period changes with amplitude in measurement — not by absolute size.

## Exercises

1. U(x) = (1/2)(200)x² + 30x (joules, x in metres), m = 0.50 kg. Find equilibrium x₀, k_eff, ω, T. What does the linear term do?
2. U(x) = −(1/2)(50)x² + (1/4)(200)x⁴, m = 1.0 kg. Find equilibria, classify stability, and find small-oscillation ω about each stable one.
3. A block S = 0.020 m², m = 2.0 kg floats in water (ρ = 1000 kg/m³). Find bobbing period. How does T change if mass doubles at same S (block floats deeper)?
4. Pendulum via potential: U(θ) = mgL(1 − cos θ), inertia mL². Compute U''(0) and ω. Then include the next term: U ≈ (1/2)mgLθ² − (1/24)mgLθ⁴. Explain the sign of the period correction at large amplitude.
5. A particle in U(x) = U₀[(x/a)² − (2/3)(x/a)³] ... instead take U(x) = 4x² − x³ (SI), m = 2.0 kg. Find equilibria, stability, and ω about the stable equilibrium. For what amplitude does the cubic term reach 10% of the quadratic term?
6. Inverted pendulum, small angle: θ'' = (g/L)θ. Write the general solution, define growth rate λ, and find the time for a 1° tilt of an L = 1.0 m inverted pendulum to grow to 10° (linear estimate).
7. Two potentials add: U₁ = (1/2)k₁x², U₂ = (1/2)k₂(x − a)², mass m. Find equilibrium and ω. Interpret physically.
8. Estimate ω and f for an atom (m = 5.0×10⁻²⁶ kg) in a solid with effective bond stiffness k_eff = 30 N/m. Compare with the molecular example in the text.

## Solutions

1. U' = 200x + 30 = 0 gives x₀ = −0.15 m. U'' = 200 N/m = k_eff. ω = √(200/0.50) = 20 rad/s, T ≈ 0.314 s. Linear term (constant force) shifts equilibrium only; curvature and ω unchanged.
2. U' = −50x + 200x³ = x(−50 + 200x²) = 0: x = 0, x = ±0.50 m. U'' = −50 + 600x². At 0: U'' = −50 < 0, unstable (maximum). At ±0.50: U'' = −50 + 150 = 100 > 0, stable minima (double well). ω = √(100/1.0) = 10 rad/s about either minimum, for amplitudes small enough to stay in one well.
3. k_eff = ρgS = 1000 × 9.81 × 0.020 = 196 N/m. ω = √(196/2.0) ≈ 9.90 rad/s, T ≈ 0.635 s. Doubling m: ω falls by √2, T rises by √2 to about 0.90 s. Deeper floating does not change k_eff (S constant for vertical sides); only inertia changes.
4. U' = mgL sin θ, U'' = mgL cos θ, U''(0) = mgL. ω = √(mgL/(mL²)) = √(g/L). The −θ⁴ term softens the potential (less restoring than quadratic at large θ), so period lengthens with amplitude, matching Topic 5's correction.
5. U' = 8x − 3x² = x(8 − 3x): equilibria x = 0 and x = 8/3 ≈ 2.67 m. U'' = 8 − 6x: at 0, U'' = 8 > 0 stable; at 2.67, U'' = −8 < 0 unstable. ω = √(8/2.0) = 2.0 rad/s. Cubic/quadratic ratio in U: |x³|/(4x²) = |x|/4 = 0.10 gives |x| = 0.40 m. Amplitudes well below 0.4 m keep SHM accurate to better than about 10% in energy terms.
6. θ(t) = C₁e^{λt} + C₂e^{−λt}, λ = √(g/L) = √9.81 ≈ 3.13 s⁻¹. Growth by factor 10 needs t = ln(10)/λ ≈ 2.303/3.13 ≈ 0.74 s. Less than a second to fall from 1° to 10°: why balancing needs fast feedback.
7. U' = k₁x + k₂(x − a) = 0 gives x₀ = k₂a/(k₁ + k₂), between the two natural positions, weighted by stiffness. U'' = k₁ + k₂, ω = √((k₁ + k₂)/m). Two springs pulling toward different anchors act in parallel for dynamics; anchors set equilibrium, stiffnesses add.
8. ω = √(30/5.0×10⁻²⁶) = √(6.0×10²⁶) ≈ 2.45×10¹³ rad/s, f ≈ 3.9×10¹² Hz. Same order as molecular vibration, slightly lower: lattice vibrations (phonons) and molecular vibrations live in the infrared/terahertz range, far above mechanical workshop frequencies, because atomic masses are tiny.

## Essay prompts

1. Explain to a shopkeeper why a marble in a bowl, a buoy, and a guitar string all oscillate sinusoidally when disturbed slightly, using the parabola-near-minimum idea and no equations beyond ω = √(stiffness/inertia).
2. "Stable equilibrium means U'' > 0" — connect this to ship stability, inverted-pendulum control, and a ball on a hill. What does negative curvature predict quantitatively, and what must a controller do about it?
3. The recipe assumes one coordinate and small amplitude. Describe a system where each assumption fails, what motion replaces simple SHM, and what tool (normal modes, nonlinear dynamics) takes over.

## Summary

Near a stable equilibrium, any smooth potential is approximately quadratic: U ≈ constant + (1/2)U''(x₀)ξ². Hence small oscillations are SHM with k_eff = U''(x₀) and ω = √(U''(x₀)/m_eff), with I replacing m for rotation. Constant forces shift equilibrium without changing ω; negative curvature means exponential instability with rate √(|U''|/m). Springs, pendulums, buoyancy, torsion, and molecular bonds are all instances.

What you can now do: given any U(x) or U(θ), find equilibria, classify stability, compute small-oscillation frequency, and estimate the amplitude range where the linear model holds.

Forward link: normal modes extend this to many coordinates (mech-rigid-body, wave-standing-waves, solid-state phonons); damping and driving, which modify every oscillator here, are wave-damped-driven, the next sprint.
