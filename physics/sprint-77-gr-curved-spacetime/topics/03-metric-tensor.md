# Topic 3 — The Metric Tensor

The line elements of Topic 2 were written out term by term. The **metric tensor** is the bookkeeping device that holds all those coefficients at once, in a form that survives changes of coordinates. It is the central object of general relativity: ten functions of position that encode clock rates, ruler lengths, angles, volumes, and — through their derivatives — the paths of free fall and the curvature itself. This topic introduces the notation and the main manipulations at the level this sprint needs. Tensor calculus in full generality belongs to later study; here the goal is to read, write, and compute with the metric confidently in the diagonal cases that dominate introductory general relativity.

## Components and the summation convention

Label the four coordinates x^{0} = ct, x^{1}, x^{2}, x^{3} (using ct so all coordinates have units of length). A displacement between nearby events has components dx^{μ}, where the Greek index μ runs over 0, 1, 2, 3. The line element is the quadratic form

$$ ds² = g_{μν} dx^{μ} dx^{ν} $$

with the **Einstein summation convention**: any index repeated once up and once down is summed over its full range. Written out, ds² is a sum of sixteen terms g_{μν} dx^{μ} dx^{ν}, but the metric is symmetric, g_{μν} = g_{νμ}, so only ten components are independent: four diagonal and six off-diagonal. The components form a 4 × 4 matrix at each event. For Minkowski space in Cartesian coordinates the matrix is diagonal with entries (−1, +1, +1, +1), often written η_{μν}. The pattern of signs is the **signature**, here (−, +, +, +); some texts use the opposite convention, which flips signs in formulas but changes no physics, provided one is consistent.

Reading components off a line element is mechanical. From ds² = −c² dt² + dr² + r² dθ² + r² sin²θ dφ², with x^{0} = ct, the components are g_{00} = −1, g_{rr} = 1, g_{θθ} = r², g_{φφ} = r² sin²θ, all off-diagonal components zero. A cross term such as 2 g_{tφ} dt dφ in a line element signals g_{tφ} ≠ 0; the factor 2 appears because the sum contains both g_{tφ} dt dφ and g_{φt} dφ dt. Forgetting that factor is the most common transcription error with rotating metrics.

## The inverse metric and raising indices

The **inverse metric** g^{μν} is the matrix inverse of g_{μν}, defined by g^{μσ} g_{σν} = δ^{μ}_{ν}, the Kronecker delta. For diagonal metrics inversion is trivial: each diagonal component reciprocates. On the sphere of Topic 2, g_{θθ} = R² and g_{φφ} = R² sin²θ, so g^{θθ} = 1/R² and g^{φφ} = 1/(R² sin²θ). The inverse metric converts between two kinds of vectors: given components V^{μ} (contravariant, upper index), the covariant components are V_{μ} = g_{μν} V^{ν}; given V_{μ}, raise with V^{μ} = g^{μν} V_{ν}. In flat Cartesian space this only flips the sign of the time component; in curved space or curvilinear coordinates it does real work, converting coordinate steps into physical lengths.

The inner product of two displacements A and B is g_{μν} A^{μ} B^{ν}, and it is this quantity — not any coordinate difference — that all observers agree on. Angles, orthogonality, timelike versus spacelike character, and the energy measured by an observer are all inner products in disguise. That is the sense in which the metric tensor is geometry itself, packaged as algebra at each point plus rules for how the algebra changes from point to point.

## What "tensor" adds: coordinate independence

Calling g_{μν} a tensor means its components transform in a definite way when coordinates change, precisely so that ds² comes out identical. If new coordinates x^{μ'} are functions of the old, the new components are built from the old with Jacobian factors ∂x^{μ}/∂x^{μ'}. The practical consequence matters more than the formula: any equation written as an equality of tensors holds in all coordinate systems, and any quantity built by fully contracting indices — such as ds² itself — is a coordinate-independent scalar. Physics must be expressible this way, because coordinates are human labels and nature does not consult them.

Two corollaries prevent standard confusions. First, metric components are not themselves measurable: g_{φφ} = r² sin²θ can be made large or small by relabelling φ, while the circumference 2π√g_{φφ} at fixed r, θ (with φ running 0 to 2π) is measurable once the coordinate's period is fixed. Second, at any single event one can always choose coordinates — a local freely falling frame — in which g_{μν} equals the Minkowski values and its first derivatives vanish. That is the equivalence principle in tensor language. What cannot be removed by coordinates is the second-derivative information: curvature. A metric can look Minkowskian at a point, and even along a worldline, while spacetime around it is genuinely curved.

## Determinant, volume, and proper quantities

The determinant g of the metric matrix sets the volume element: √|g| dx^{0} dx^{1} dx^{2} dx^{3} is the invariant spacetime volume. In spherical coordinates √|g| = r² sin θ (with x^{0} = ct), reproducing the familiar volume element r² sin θ dr dθ dφ times c dt. Integrals over spacetime — total charge, total action — use this factor to be coordinate-independent.

Proper time along a worldline is the metric applied to the path: τ = ∫ √(−g_{μν} (dx^{μ}/dλ) (dx^{ν}/dλ)) dλ / c for any parameter λ along the path, with the integrand written explicitly as a function of λ. Proper distance along a spatial curve is the analogous integral with the positive root. Every "how long does the clock actually record" and "how far is it really" question in this sprint is one of these integrals with a specific metric inserted. The metric tensor is thus not an abstraction layered over the physics; it is the machine that turns coordinate descriptions into the readings of clocks and rulers.

> **Misconception:** The metric tensor is a physical field sitting in spacetime, like an electric field, and its components at a point are measurable quantities. Components depend on coordinates and can be set to Minkowski values at any chosen event; what is physical is the invariant structure they encode — intervals, proper times, geodesic deviation. The opposite error is concluding that because components are coordinate-dependent, the metric is "just coordinates" and gravity is unreal. Tidal accelerations and clock-rate differences between separated clocks are invariant and measurable; they are what the metric, properly read, predicts.

## Worked examples

**Example 1 — Components and inverse on a sphere.** Sphere radius R = 2.0 m, at colatitude θ = 60°. Components: g_{θθ} = R² = 4.0 m², g_{φφ} = R² sin²60° = 4.0 × 0.75 = 3.0 m². Inverse: g^{θθ} = 0.25 m⁻², g^{φφ} = 1/3.0 ≈ 0.333 m⁻². A displacement dθ = 0.10 rad, dφ = 0.10 rad has ds² = 4.0 × 0.010 + 3.0 × 0.010 = 0.070 m², so ds ≈ 0.265 m. Check by physical steps: R dθ = 0.20 m and R sin θ dφ = 0.173 m, perpendicular, giving √(0.040 + 0.030) = 0.265 m. Agreement, as required.

**Example 2 — Lowering an index in Minkowski space.** A particle has four-velocity components U^{μ} = (γc, γv, 0, 0) with v = 0.60c, γ = 1.25. Lowering with η_{μν} = diag(−1, +1, +1, +1) in coordinates (ct, x, y, z) gives U_{μ} = (−γc, γv, 0, 0) = (−1.25c, 0.75c, 0, 0). The invariant U^{μ} U_{μ} = −1.5625c² + 0.5625c² = −c², the standard normalisation, confirming the arithmetic.

**Example 3 — Reading a weak-field metric.** Near a spherical mass, in coordinates (ct, r, θ, φ), the metric is approximately ds² ≈ −(1 − 2GM/rc²) c² dt² + (1 + 2GM/rc²) dr² + r² dθ² + r² sin²θ dφ². At Earth's surface GM/rc² ≈ 7.0 × 10⁻¹⁰, so g_{00} ≈ −(1 − 1.4 × 10⁻⁹) and g_{rr} ≈ 1 + 1.4 × 10⁻⁹. A stationary clock ticks at dτ = √(1 − 1.4 × 10⁻⁹) dt ≈ (1 − 7.0 × 10⁻¹⁰) dt relative to coordinate time — the gravitational redshift of the previous sprint, read straight off g_{00}. At the Sun's surface GM/rc² ≈ 2.1 × 10⁻⁶ and the fractional slowing is 2.1 × 10⁻⁶, equivalent to a Doppler shift of about 640 m/s.

## Exercises

1. Write the metric components g_{μν} and inverse g^{μν} for plane polar coordinates ds² = dr² + r² dθ² at r = 4.0 m.
2. A line element contains the term 6 dt dφ (with t in seconds, φ in radians, coefficient in m²/s). What is g_{tφ}? Why is it not 6?
3. In Minkowski space, a displacement has components (c Δt, Δx, Δy, Δz) = (5.0, 3.0, 0, 0) in metres. Compute ds², classify the interval, and find the proper time if a clock travels between the events.
4. Lower the index on V^{μ} = (2, 1, 0, 0) in Minkowski space (units suppressed), then compute V^{μ} V_{μ}. Is V timelike, null, or spacelike?
5. For the sphere metric, compute √g (the area factor) at θ = 30° for R = 6.371 × 10⁶ m, and verify that integrating √g dθ dφ over the sphere gives 4πR². (State the θ integral.)
6. A metric has g_{00} = −0.99 (x^{0} = ct) at some location, with all else Minkowskian. By what fraction does a stationary clock there tick slow relative to coordinate time? Express also as microseconds per day.

### Solutions

1. g_{rr} = 1, g_{θθ} = r² = 16 m², off-diagonal zero. Inverse: g^{rr} = 1, g^{θθ} = 1/16 = 0.0625 m⁻².
2. The sum g_{μν} dx^{μ} dx^{ν} contains g_{tφ} dt dφ + g_{φt} dφ dt = 2 g_{tφ} dt dφ, so 2 g_{tφ} = 6 and g_{tφ} = 3 m²/s.
3. ds² = −25 + 9 = −16 m², timelike. Proper time Δτ = √16/c = 4.0/(3.00 × 10⁸) ≈ 1.33 × 10⁻⁸ s.
4. V_{μ} = (−2, 1, 0, 0). V^{μ} V_{μ} = −4 + 1 = −3 < 0, so V is timelike.
5. √g = R² sin θ = (6.371 × 10⁶)² × 0.50 ≈ 2.03 × 10¹³ m². Integrating: ∫ R² sin θ dθ from 0 to π equals 2R², times ∫ dφ = 2π gives 4πR². (The integrand is R² sin θ, a function of θ, integrated with respect to θ.)
6. dτ/dt = √0.99 ≈ 0.9950, slow by a fraction 0.0050, i.e. 0.50 percent. Per day: 0.0050 × 86400 s ≈ 432 s/day — an enormous effect by terrestrial standards, corresponding to a very deep potential well.

## Essay prompts

1. Explain why physics must be written in tensor equations, using the metric as your example: what goes wrong if a law is stated in terms of metric components in one coordinate system only, and what does the equivalence principle say about components at a single event?
2. "The metric is geometry packaged as algebra." Defend or refute this claim by showing how clock rates, distances, angles, and volumes are each extracted from g_{μν}, and identify what the metric at a point does not tell you without its derivatives.
