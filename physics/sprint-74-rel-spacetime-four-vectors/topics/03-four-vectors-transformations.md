# Topic 3 — Four-Vectors and Lorentz Transformations

A three-vector is not just three numbers. It is three numbers that rotate into each other in a definite way when the axes rotate, which is why "the components of the velocity" is a vector but "temperature, pressure, and volume" is not, even though both are triples. A **four-vector** is the spacetime version: four numbers that mix under Lorentz transformations exactly as (ct, x, y, z) does. This topic makes that definition operational, introduces rapidity — the angle-like parameter in which boosts become additive — and gives the practical tests for recognising four-vectors and manufacturing new ones from old. The payoff comes in Topics 4 and 5, where velocity and energy-momentum turn out to be four-vectors and their invariants do the physics.

## The definition

A set of four quantities a^{μ} = (a⁰, a¹, a², a³) is a (contravariant) four-vector if, under a boost at speed v along x, its components transform as

$$ a′⁰ = γ(a⁰ − βa¹),    a′¹ = γ(a¹ − βa⁰),    a′² = a²,    a′³ = a³ $$

with β = v/c and γ = 1/√(1 − β²), and analogously for boosts in other directions and for spatial rotations (which mix only a¹, a², a³ among themselves, as ordinary vectors). The displacement between two events, Δx^{μ} = (cΔt, Δx, Δy, Δz), is the prototype — it satisfies this by definition of the Lorentz transformation.

Three consequences follow immediately. First, the Minkowski dot product of any two four-vectors is invariant (Topic 2), so each four-vector carries an invariant norm a·a and each pair an invariant a·b. Second, sums and constant multiples of four-vectors are four-vectors, because the transformation is linear. Third, the derivative of a four-vector with respect to an invariant parameter is a four-vector: if x^{μ}(τ) is a worldline parametrised by proper time τ, then dx^{μ}/dτ transforms correctly, since dτ is the same number for everyone. This third fact is the factory that produces four-velocity in Topic 4.

Equally important is what fails the test. The ordinary velocity (v_x, v_y, v_z) with a 1 appended, (1, v_x/c, v_y/c, v_z/c), is not a four-vector: under a boost its components do not mix as above, which is precisely why velocities add by the relativistic rule instead of linearly. Kinetic energy alone, or momentum alone, is not part of a four-vector until paired correctly (Topic 5). The test is always the transformation law, never the count of components.

## Boosts as hyperbolic rotations

A rotation in the x–y plane mixes components with cos θ and sin θ and preserves x² + y². A boost mixes ct and x with γ and γβ and preserves c²t² − x². The parallel becomes exact with the **rapidity** φ (phi), defined by

$$ β = tanh φ,    γ = cosh φ,    γβ = sinh φ $$

so the boost reads a′⁰ = a⁰ cosh φ − a¹ sinh φ and a′¹ = −a⁰ sinh φ + a¹ cosh φ — a rotation through an imaginary angle, or equivalently a hyperbolic rotation preserving the Minkowski norm, sliding points along hyperbolas c²t² − x² = constant instead of circles. Rapidity is unbounded: β → 1 corresponds to φ → ∞, which is the geometric reason no finite sequence of boosts reaches c. Each boost adds a finite φ; infinity is never reached by adding finite steps.

The practical virtue of rapidity is additivity along a line. Two successive boosts in the same direction, rapidities φ₁ and φ₂, equal one boost of rapidity φ₁ + φ₂. Translating back through β = tanh φ and the addition formula for tanh gives the velocity-addition rule β = (β₁ + β₂)/(1 + β₁β₂) — derived here in one line from geometry, where the postulate-based derivation took a page. Note the restriction: rapidities add simply only for collinear boosts. Boosts in different directions do not commute; their composition is a boost plus a spatial rotation (Thomas precession), a real effect that matters for spinning particles and satellite gyroscopes.

## Scalars, and building invariants

A **scalar** (invariant) is a quantity with the same value in all inertial frames: proper time, rest mass, the dot product of two four-vectors, electric charge. Scalars are the safest currency in relativity — a law stated as an equality of scalars, or of four-vectors, is automatically valid in every frame. This is the deep reason for the four-vector formalism: it is a machine for writing frame-independent physics. Newton's second law, F = ma with three-vectors, is not frame-independent in that form; its four-vector replacement (Topic 4) is.

A standard technique follows. To find what all observers agree about in a complicated process, assemble the relevant four-vectors and compute dot products. The answer will typically be a rest mass, a proper time, or a threshold energy, obtained without ever transforming to the awkward frame where the process looks simple. Topic 6 is built entirely on this technique.

## A note on indices

Upper indices (a^{μ}) mark contravariant components, transforming as above. Lower indices (a_μ) mark covariant components, obtained by flipping spatial signs (Topic 2), transforming with the opposite sign of β in the mixing terms: a′₀ = γ(a₀ + βa₁), a′₁ = γ(a₁ + βa₀). The dot product is a·b = Σ_μ a_μ b^{μ}. Objects with two indices, such as the metric η_μν or the electromagnetic field tensor, are four-tensors; they transform with one factor per index. This sprint needs only vectors and the metric, but recognising the pattern — one transformation factor per index, contract upper with lower to get scalars — is most of tensor calculus in embryo.

> **Misconception:** Any four numbers associated with a physical system form a four-vector, so one may dot them with the metric signs and get an invariant. False: (t, x, y, z) without the factor c, (1, v/c) for velocity, and (kinetic energy, momentum components) all fail the transformation test, and their would-be invariants are frame-dependent numbers with no physical meaning. The opposite error also occurs: assuming energy and momentum must be separate because they were separate in Newtonian physics. They are the time and space parts of one four-vector, which is why a boost mixes them.

## Worked examples

**Example 1 — Transforming a displacement.** In the lab, two events differ by Δx^{μ} = (1500, 900, 0, 0) m. Transform to a frame moving at β = 0.60 (γ = 1.25) along x: Δx′⁰ = 1.25(1500 − 0.60 × 900) = 1.25 × 960 = 1200 m, and Δx′¹ = 1.25(900 − 0.60 × 1500) = 0. The events are co-located in the new frame, separated by proper time 1200/c = 4.0 μs. The norm checks: 1500² − 900² = 1,440,000 m² = 1200². (This is Example 1 of Topic 1, now read as a four-vector transformation.)

**Example 2 — Rapidity arithmetic.** A particle moves at β = 0.60. Its rapidity is φ = artanh(0.60) = (1/2) ln((1 + 0.60)/(1 − 0.60)) = (1/2) ln 4 = 0.693. Check: cosh(0.693) = (2 + 0.5)/2 = 1.25 = γ, and sinh(0.693) = (2 − 0.5)/2 = 0.75 = γβ. Now boost the particle by another 0.60c in the same direction: total rapidity 1.386, so β_total = tanh(1.386). Since e^1.386 ≈ 4.00, tanh = (16 − 1)/(16 + 1) = 15/17 ≈ 0.882. The velocity-addition formula agrees: (0.60 + 0.60)/(1 + 0.36) = 1.20/1.36 ≈ 0.882. Two boosts of 0.60c do not make 1.20c; they make 0.882c, with γ = cosh(1.386) = (4 + 0.25)/2 = 2.125.

**Example 3 — Testing a candidate.** Is (cΔt, Δx, Δy, Δz) with Δt replaced by the proper time — that is, (cΔτ, Δx, Δy, Δz) — a four-vector? Take the events of Example 1: lab components would be (1200, 900, 0, 0), norm 1200² − 900² = 630,000 m². In the co-located frame, Δτ is still 4.0 μs and Δx′ = 0, giving (1200, 0, 0, 0), norm 1,440,000 m². The norms disagree, so it is not a four-vector. Mixing an invariant into one component breaks the transformation law; every component must be frame-dependent in exactly the compensating way.

## Exercises

1. Transform a^{μ} = (1000, 600, 0, 0) m to a frame moving at β = −0.60 (that is, the frame moves in the −x direction). Verify the norm.
2. A particle has β = 0.80. Find its rapidity, γ, and γβ, and check cosh²φ − sinh²φ = 1 numerically.
3. Three successive collinear boosts of β = 0.50 each are applied to a particle initially at rest. Find the final β using rapidities, and compare with naive addition.
4. Show that if a^{μ} and b^{μ} are four-vectors, then a^{μ} + b^{μ} is a four-vector and a·b is a scalar. Which property of the transformation did you use?
5. A four-vector has components (13, 5, 0, 0) in some units. Find the boost β that makes its spatial component zero, and its norm. Repeat for (5, 13, 0, 0), finding the boost that makes its time component zero.
6. Two frames move at β = 0.60 and β = −0.60 relative to the lab. What is the speed of each as measured in the other? Use rapidities.

### Solutions

1. With β = −0.60, γ = 1.25: a′⁰ = 1.25(1000 − (−0.60)(600)) = 1.25 × 1360 = 1700 m; a′¹ = 1.25(600 − (−0.60)(1000)) = 1.25 × 1200 = 1500 m. Norm before: 1000² − 600² = 640,000 m². After: 1700² − 1500² = 2,890,000 − 2,250,000 = 640,000 m². Agrees.
2. φ = artanh(0.80) = (1/2) ln(1.8/0.2) = (1/2) ln 9 = 1.099. γ = 1/√(1 − 0.64) = 1.667, γβ = 1.333. cosh(1.099) = (3 + 1/3)/2 = 1.667 and sinh(1.099) = (3 − 1/3)/2 = 1.333; 1.667² − 1.333² = 2.778 − 1.778 = 1.000.
3. Each boost has φ = artanh(0.50) = 0.549; total φ = 1.648. β = tanh(1.648): e^1.648 ≈ 5.20, e^3.296 ≈ 27.0, tanh = (27.0 − 1)/(27.0 + 1) ≈ 0.929. Naive addition would give 1.50, impossible. Even three half-light-speed boosts reach only 0.929c.
4. The transformation is linear: (a + b)′⁰ = γ((a⁰ + b⁰) − β(a¹ + b¹)) = a′⁰ + b′⁰, and similarly for other components, so the sum transforms correctly. For a·b, direct substitution (Topic 1 calculation with cross terms) shows a′·b′ = a·b. Linearity and norm-preservation are the two properties used.
5. Spatial component zero needs a¹ − βa⁰ = 0, so β = 5/13 ≈ 0.385. Norm: 169 − 25 = 144, so the vector is timelike with norm 12; in that frame it is (12, 0, 0, 0). For (5, 13, 0, 0): time component zero needs β = a⁰/a¹ = 5/13 ≈ 0.385; norm 25 − 169 = −144, spacelike, becoming (0, 12, 0, 0) in that frame.
6. Rapidities are +0.693 and −0.693; relative rapidity is 1.386, so relative β = tanh(1.386) = 15/17 ≈ 0.882. Each frame measures the other receding at 0.882c — not 1.20c, and symmetric, as relativity requires.

## Essay prompts

1. Explain why the four-vector formalism is more than notation: what does writing a law as an equality of four-vectors guarantee, and how does the rapidity picture make the speed limit geometric?
2. A student proposes (energy, momentum) pairing is arbitrary bookkeeping. Argue, from the transformation law and invariants, that the pairing is forced by the geometry of spacetime.
