# Topic 2 — The Minkowski Metric and the Light Cone

This topic packages the interval into the central object of relativistic geometry: the **Minkowski metric**, the rule that turns two four-component objects into an invariant number. The light cone, proper time along a curved worldline, and the two kinds of four-vector components all follow from it. The same pattern — metric, inner product, invariants — reappears in general relativity with a varying metric; here it is constant and flat, hence **Minkowski spacetime**.

## The metric as a machine

In Euclidean geometry the dot product of two vectors a and b is a₁b₁ + a₂b₂ + a₃b₃, and the squared length of a is a·a. The Minkowski version inserts the signature signs. For two four-vectors a^{μ} = (a⁰, a¹, a², a³) and b^{μ} = (b⁰, b¹, b², b³), define

$$ a·b = a⁰b⁰ − a¹b¹ − a²b² − a³b³ $$

The coefficients (+1, −1, −1, −1) form the metric, written η_μν (eta): η₀₀ = +1, η₁₁ = η₂₂ = η₃₃ = −1, all other components zero. Formally a·b = Σ_μ Σ_ν η_μν a^{μ} b^ν, where the double sum runs over μ, ν = 0 to 3. The interval of Topic 1 is the special case a = b = Δx^{μ}, the displacement between two events: Δs² = Δx·Δx.

If a^{μ} and b^{μ} both transform as (ct, x, y, z) does, then a·b has the same value in every inertial frame — the same cancellation as in Topic 1, applied to cross terms. The metric is an invariant-producing machine: feed it any two genuine four-vectors and it returns a number all observers agree on. Conversely, four quantities that do not transform that way generally give a frame-dependent "dot product": they are not a four-vector.

## Norms, orthogonality, and causal character

The squared norm a·a classifies a four-vector exactly as the interval classified event separations. If a·a > 0 the vector is **timelike**; if a·a < 0, **spacelike**; if a·a = 0 with a ≠ 0, **lightlike** (null). A timelike vector points, roughly, more in the time direction than in any space direction; a spacelike vector points mostly in a space direction; a null vector points exactly along a possible light ray.

Two four-vectors are **orthogonal** when a·b = 0. Minkowski orthogonality looks strange on paper. Take a particle moving at velocity v along x; its worldline direction is proportional to (c, v, 0, 0), or with the normalisation of Topic 4, (γc, γv, 0, 0). A displacement (Δct, Δx) simultaneous in the particle's rest frame satisfies Δt′ = 0, that is γ(Δt − vΔx/c²) = 0, so cΔt = βΔx. The dot product of (γc, γv, 0, 0) with (βΔx, Δx, 0, 0) is γcβΔx − γvΔx = γvΔx − γvΔx = 0. So "simultaneous in my rest frame" and "Minkowski-orthogonal to my worldline" are the same statement. Each observer's space — the set of events they call simultaneous with a given event — is the hyperplane orthogonal to their worldline. Different observers have differently tilted worldlines, hence differently tilted hyperplanes of simultaneity. The relativity of simultaneity is just orthogonality in a geometry with minus signs.

A corollary: a timelike vector is orthogonal only to spacelike vectors (or zero). An observer hyperplane of simultaneity is spacelike throughout, so no two events in it can influence each other.

## The light cone

Fix an event O. Events with Δs² = 0 relative to O form its **light cone**: a future cone (Δt > 0) of events light from O can reach, and a past cone (Δt < 0) of events that could signal O. Inside the future cone, O can exert influence; inside the past cone, O can be influenced; outside both — the spacelike "elsewhere" — neither is possible in any frame. Causality is this picture: influence propagates inside or on the cone, never outside.

The cone is the same for every observer, being defined by the invariant Δs² = 0. The speed of light is invariant because it is the slope of the cone — a feature of the geometry, not of any observer.

## Proper time along any worldline

Topic 1 computed proper time between two events joined by a straight worldline. For a worldline with varying velocity, chop it into short straight pieces, apply the interval to each, and add. In the limit,

$$ Δτ = ∫ √(1 − v(t)²/c²) dt $$

where v(t) is the instantaneous lab speed. Proper time is the spacetime length of the worldline, measured by the clock that travels it, and depends on the whole history of speeds, not just the endpoints. Two clocks that separate and reunite generally record different proper times because their worldlines have different lengths. Among timelike worldlines between two events, the straight inertial one has the *greatest* proper time — a consequence of the minus signs, visible in the integrand being at most 1.

## Two kinds of components

Lowering an index with the metric gives the **covariant** partner a_μ = Σ_ν η_μν a^ν, here simply flipping spatial signs: a_μ = (a⁰, −a¹, −a², −a³). The dot product is then a·b = Σ_μ a_μ b^{μ}, an ordinary sum. Covariant components arise naturally for gradients of scalar fields, and transform in exactly the way needed to keep that sum invariant. Practical rule: upper-index objects transform like (ct, x, y, z); lower-index objects are their sign-flipped partners; contract one of each, or use the metric signs, to get invariants. Never contract two upper-index objects with plain plus signs.

> **Misconception:** Because the metric has minus signs, people sometimes conclude that spacetime geometry is "imaginary" or that proper time is not a real length. It is entirely real: cΔτ is the length of a timelike worldline in exactly the sense that a ruler measures the length of a spacelike segment, and clocks and rulers agree with the formulas to the precision of atomic clocks flown around the world and satellite navigation systems. A second error is drawing the light cone as a physical object that things bump into. The cone is a classification of events relative to one chosen event; every event has its own cone, and the cones are the causal structure of spacetime itself.

## Worked examples

**Example 1 — Dot products and norms.** Let a^{μ} = (5, 3, 0, 0) and b^{μ} = (5, −3, 0, 0), in metres. Then a·a = 25 − 9 = 16 m² (timelike, norm 4 m), b·b = 25 − 9 = 16 m², and a·b = 25 − (3)(−3) = 25 + 9 = 34 m². Note a·b exceeds both norms — impossible for Euclidean vectors of length 4, where the dot product is at most 16. In Minkowski geometry the "angle" between two timelike vectors is hyperbolic, and a·b = |a||b| cosh φ where φ is the rapidity difference (Topic 3). Here cosh φ = 34/16 = 2.125, so φ ≈ 1.39. The vectors a and b correspond to worldline directions of objects moving at ±0.60c, since 3/5 = 0.60.

**Example 2 — Satellite clock rate from the integrand.** A navigation satellite moves at about 3.9 km/s relative to an Earth-centred inertial frame. Its β = 3.9 × 10³/(3.00 × 10⁸) = 1.30 × 10⁻⁵, so √(1 − β²) ≈ 1 − β²/2 = 1 − 8.45 × 10⁻¹¹. Over one day (86,400 s) the moving clock loses 86,400 × 8.45 × 10⁻¹¹ s ≈ 7.3 × 10⁻⁶ s = 7.3 μs relative to a clock at rest in that frame, from special relativity alone. (General relativity adds a larger, opposite effect for real navigation satellites; the point here is that the special-relativistic term is big enough that it must be engineered around, and it comes straight from the proper-time integral.)

**Example 3 — Orthogonality and simultaneity.** An observer moves at β = 0.60 (γ = 1.25) along x. Her worldline direction is u^{μ} = (γc, γv, 0, 0) = c(1.25, 0.75, 0, 0). Consider the displacement d^{μ} = (300 m, 500 m, 0, 0) from an event on her worldline. Then u·d/c = 1.25 × 300 − 0.75 × 500 = 375 − 375 = 0: the displacement is orthogonal to her worldline, so the far event is simultaneous with the near event in her rest frame. Check by transforming: cΔt′ = γ(cΔt − βΔx) = 1.25(300 − 0.60 × 500) = 0. Yes. The displacement itself has d·d = 90,000 − 250,000 = −160,000 m², spacelike with proper distance 400 m — she measures the far event 400 m away, at the same time.

## Exercises

1. Compute a·b and classify a, b, and a + b, where a^{μ} = (10, 6, 0, 0) m and b^{μ} = (10, −6, 0, 0) m.
2. Find all values of k such that d^{μ} = (k, 300, 400, 0) m is lightlike. For k = 600 m, classify d and find its proper time or distance.
3. A clock moves at 0.80c for 5.0 years of lab time, then at 0.60c for 5.0 more years (same direction). How much proper time does it record in total?
4. An observer moves at β = 0.80. Write a displacement d^{μ} with Δx = 1000 m that is simultaneous in her frame, and find the distance she assigns to it.
5. Show that if a^{μ} is timelike and a·b = 0 with b ≠ 0, then b is spacelike. Hint: boost to the frame where a = (a⁰, 0, 0, 0).
6. A particle moves in a circle at constant speed 0.60c for a lab duration of 10 years. How much proper time elapses on the particle? Does the direction change matter?

### Solutions

1. a·a = 100 − 36 = 64 m², timelike, norm 8 m; same for b. a·b = 100 − (6)(−6) = 136 m². a + b = (20, 0, 0, 0), norm squared 400 m², timelike with norm 20 m — greater than 8 + 8 = 16, the reversed triangle inequality for timelike vectors.
2. Lightlike needs k² = 300² + 400² = 250,000, so k = ±500 m. For k = 600 m, d·d = 360,000 − 250,000 = 110,000 m² > 0, timelike, Δs = 332 m, proper time 332/c ≈ 1.11 μs.
3. At 0.80c, √(1 − 0.64) = 0.60, contributing 3.0 years. At 0.60c, √(1 − 0.36) = 0.80, contributing 4.0 years. Total proper time 7.0 years against 10 years of lab time.
4. Simultaneity in her frame needs cΔt = βΔx = 0.80 × 1000 = 800 m, so d^{μ} = (800, 1000, 0, 0) m. d·d = 640,000 − 1,000,000 = −360,000 m², proper distance 600 m. She measures the event 600 m away at the same instant; equivalently Δx′ = γ(Δx − βcΔt) = (5/3)(1000 − 640) = 600 m.
5. In the rest frame of a, a^{μ} = (a⁰, 0, 0, 0) with a⁰ ≠ 0. Then a·b = a⁰b⁰ = 0 forces b⁰ = 0, so b·b = −(b¹² + b²² + b³²) < 0 for b ≠ 0: spacelike. Since classification is invariant, this holds in every frame.
6. The integrand depends only on speed: √(1 − 0.36) = 0.80 throughout, so Δτ = 0.80 × 10 = 8.0 years. Direction changes do not matter for the rate; only the speed history enters the integral. (Acceleration as such has no extra effect — the clock hypothesis, well tested in particle storage rings.)

## Essay prompts

1. Explain the light cone of an event and use it to define, without mentioning any observer, what it means for one event to be able to influence another. Why is this definition frame-independent?
2. "Simultaneity is orthogonality." Unpack this slogan: define an observer's space geometrically, and show how two observers in relative motion necessarily disagree about simultaneity.
