# Topic 4 — Four-Velocity and Four-Acceleration

Ordinary velocity, dx/dt, divides a frame-dependent displacement by a frame-dependent time, and the result transforms in the messy way that produces velocity addition. The geometric fix is to divide by something invariant: proper time. The resulting **four-velocity** is a genuine four-vector, has an invariant norm, and points along the worldline. Differentiating once more gives **four-acceleration**, whose norm is the acceleration actually felt by the traveller. This topic builds both, and along the way settles what constant acceleration means in relativity — the regime of a rocket that keeps its crew at one gravity for years.

## Four-velocity

For a particle with worldline x^{μ}(τ), parametrised by its proper time τ, define

$$ u^{μ} = dx^{μ}/dτ $$

Since dx^{μ} is a four-vector (a displacement) and dτ is a scalar, u^{μ} is a four-vector. In a lab frame where the particle moves at ordinary velocity **v**, proper time runs slow by dτ = dt/γ, so

$$ u^{μ} = γ(c, v_x, v_y, v_z) $$

The time component is γc and the spatial part is γ**v**. Its norm is fixed:

$$ u·u = γ²(c² − v²) = γ²c²(1 − β²) = c² $$

Every massive particle, at every instant, has four-velocity of norm c². In its instantaneous rest frame u^{μ} = (c, 0, 0, 0), and boosting that vector to the lab gives γ(c, **v**) directly. The statement "nothing exceeds c" becomes: u^{μ} is always a timelike vector of norm c², tilted from the ct axis by rapidity φ with tanh φ = β; infinite tilt would be needed for β = 1. Note also the useful reading of γ**v**: it is the spatial part of u^{μ}, sometimes called proper velocity, and unlike **v** it grows without bound as β → 1. The quantity γ**v** is what appears in relativistic momentum, p = mγ**v**, which is no accident (Topic 5).

For light there is no proper time and no rest frame, so four-velocity in this normalisation does not exist for photons. Null worldlines have tangent vectors of norm zero, defined up to an overall scale. That exception is physical, not a defect: a photon experiences no elapsed proper time between emission and absorption, however far apart those events are in the lab.

## Four-acceleration and proper acceleration

Differentiate again with respect to proper time:

$$ a^{μ} = du^{μ}/dτ $$

This is a four-vector (derivative of a four-vector by a scalar). Differentiating the identity u·u = c² gives 2u·a = 0: **four-acceleration is always orthogonal to four-velocity**. By Topic 2, a vector orthogonal to a timelike vector is spacelike (or zero), so a·a ≤ 0. In the instantaneous rest frame u^{μ} = (c, 0, 0, 0), orthogonality forces a⁰ = 0, and the spatial part of a^{μ} is exactly the ordinary acceleration measured in that frame — the acceleration an accelerometer on the particle reads, the push felt by a passenger. Its magnitude α, the **proper acceleration**, is therefore given invariantly by

$$ a·a = −α² $$

Proper acceleration is what a body feels; coordinate acceleration dv/dt in a lab is a frame-dependent shadow of it. For motion along a line, the two are related by α = γ³ dv/dt. The γ³ is why a particle already near c barely gains coordinate speed under a force that its own accelerometer still registers at full strength: the lab sees dv/dt suppressed, the particle feels α unchanged. For acceleration perpendicular to the velocity the factor is γ² instead — direction matters, another reason to work with the four-vector.

## Constant proper acceleration: the relativistic rocket

Suppose a rocket maintains constant proper acceleration α = g = 9.8 m/s², so the crew feels Earth gravity throughout. Integrating du^{μ}/dτ with a·a = −g² (equivalently, rapidity grows linearly with proper time, φ = gτ/c) gives, starting from rest in the lab,

$$ γβ = (g/c)t,    x = (c²/g)(γ − 1),    τ = (c/g) arsinh(gt/c) $$

where t is lab time and arsinh is the inverse hyperbolic sine. The scales are startling: c/g ≈ 0.97 year and c²/g ≈ 0.97 light-year. After one lab year the rocket already has γβ ≈ 1.03, hence β ≈ 0.72. After a few years of crew time, γ is enormous, lab distances of tens of light-years pass in years of proper time, and the rocket can in principle cross the galaxy within a human lifetime of ship time — while the lab, of course, records tens of thousands of years. The worldline approaches a lightlike asymptote: signals sent from the launch point after a lab time c/g ≈ 0.97 year can never catch the rocket, however long they travel. That asymptote is a horizon, the flat-spacetime cousin of a black hole horizon, and it appears here from nothing but constant proper acceleration.

The same formulas discipline science-fiction arithmetic. There is no free lunch: the energy required grows with γ, the lab time grows without bound, and the crew's gain is bought entirely with the geometry of proper time. But the geometry is real, and it is the four-velocity formalism that makes the calculation three lines instead of a differential-equations project.

## Force as a four-vector

Newton's second law becomes frame-independent when written with proper time: the **four-force** K^{μ} = dp^{μ}/dτ, where p^{μ} is the energy-momentum four-vector of Topic 5, equals m a^{μ} for a particle of constant rest mass m. Its time component encodes power (rate of energy change) and its spatial part encodes ordinary force, with factors of γ. Orthogonality u·a = 0 translates into the statement that a pure force (no change of rest mass) does work exactly at the rate needed to change the kinetic energy — energy conservation and momentum conservation are two components of one four-vector equation. We return to this in Topic 5; here the structural point suffices: differentiate four-vectors with respect to proper time, and the equations of motion become geometric statements true in all frames at once.

> **Misconception:** Four-velocity is just ordinary velocity with γ attached, so its magnitude should grow with speed like ordinary velocity does. Its Minkowski norm is exactly c² always; what grows is the tilt (rapidity) and the individual components γc and γv, whose squares cancel in the norm. A second misconception: constant acceleration means velocity grows linearly forever, quickly passing c. Constant *proper* acceleration gives β = tanh(gτ/c), approaching c asymptotically; constant *coordinate* acceleration dv/dt is impossible to maintain, since it would require proper acceleration γ³ dv/dt growing without bound.

## Worked examples

**Example 1 — Four-velocity components and norm.** A particle moves at β = 0.60 along x (γ = 1.25). Its four-velocity is u^{μ} = (γc, γv, 0, 0) = (1.25c, 0.75c, 0, 0) = (3.75 × 10⁸, 2.25 × 10⁸, 0, 0) m/s. Norm: u·u = c²(1.25² − 0.75²) = c²(1.5625 − 0.5625) = c², as required. Boosting to the particle's rest frame (β = 0.60): u′⁰ = γ(u⁰ − βu¹) = 1.25c(1.25 − 0.60 × 0.75) = 1.25c × 0.80 = c, and u′¹ = γ(u¹ − βu⁰) = 1.25c(0.75 − 0.75) = 0. The rest-frame form (c, 0, 0, 0) is recovered.

**Example 2 — One year at one gravity.** A rocket accelerates at proper acceleration g = 9.8 m/s² from rest. After lab time t = 1.00 year = 3.156 × 10⁷ s, γβ = gt/c = 9.8 × 3.156 × 10⁷/(3.00 × 10⁸) = 1.031. Then γ = √(1 + (γβ)²) = √2.063 = 1.436 and β = 1.031/1.436 = 0.718. Distance covered: x = (c²/g)(γ − 1) with c²/g = 9.00 × 10¹⁶/9.8 = 9.18 × 10¹⁵ m = 0.970 light-years, so x = 0.970 × 0.436 = 0.423 light-years. Crew time: τ = (c/g) arsinh(1.031) = 0.970 × 0.904 = 0.877 year. The crew has aged 0.88 year, travelled 0.42 light-years, and reached 0.72c, feeling Earth gravity the whole way.

**Example 3 — Coordinate versus proper acceleration.** An electron at β = 0.99 (γ = 7.09) is accelerated along its motion with proper acceleration α = 1.0 × 10¹⁵ m/s² (a modest value by accelerator standards, where fields of 10⁷ V/m give α ≈ eE/m ≈ 1.8 × 10¹⁸ m/s² in the rest frame). The lab coordinate acceleration is dv/dt = α/γ³ = 1.0 × 10¹⁵/356 = 2.8 × 10¹² m/s². Even this enormous lab value changes β slowly: gaining Δβ = 0.001 needs Δv = 3.0 × 10⁵ m/s, taking about 1.1 × 10⁻⁷ s, during which the electron travels about 32 m. Energy, not speed, is what accelerators actually add at high γ.

## Exercises

1. A particle moves with velocity components v_x = 0.48c, v_y = 0.64c. Find β, γ, the four-velocity components, and verify u·u = c².
2. Show that u·a = 0 follows from u·u = c², and explain why a^{μ} must be spacelike or zero.
3. A rocket maintains proper acceleration 2g. How much crew time passes before it reaches β = 0.99 relative to the launch frame? (c/g = 0.97 year; artanh(0.99) = 2.647.)
4. In the lab a particle at β = 0.80 has coordinate acceleration dv/dt = 5.0 × 10¹² m/s² along its motion. Find its proper acceleration. Repeat for acceleration perpendicular to the motion, using α = γ² dv/dt.
5. A clock travels at constant β = 0.60 for 10 years of lab time, then returns at β = 0.60 for 10 more lab years. Using four-velocity ideas or the proper-time integral, find its total proper time and compare with a stay-at-home clock.
6. Explain why a photon has no four-velocity of norm c², and what replaces it. What is Δτ along a light ray between emission and absorption 4 light-years apart in the lab?

### Solutions

1. β² = 0.48² + 0.64² = 0.2304 + 0.4096 = 0.64, so β = 0.80 and γ = 1.667. u^{μ} = (γc, γv_x, γv_y, 0) = c(1.667, 0.800, 1.067, 0). Norm: c²(2.778 − 0.640 − 1.138) = c²(1.000) = c². (2.778 − 1.778 = 1.000.)
2. Differentiate u·u = c² with respect to τ: 2u·(du/dτ) = 2u·a = 0. Boost to the instantaneous rest frame, where u = (c, 0, 0, 0); orthogonality gives a⁰ = 0, so a·a = −(spatial part)² ≤ 0, spacelike or zero. Classification is invariant, so this holds in all frames.
3. Rapidity grows as φ = ατ/c = 2gτ/c. Reaching β = 0.99 needs φ = 2.647, so τ = 2.647c/(2g) = 2.647 × 0.97/2 = 1.28 years of crew time. (Lab time would be t = (c/2g) sinh φ = 0.485 × 7.02 = 3.40 years, since sinh(2.647) = γβ = 7.09 × 0.99 = 7.02.)
4. γ = 1.667, γ³ = 4.63, so α = 4.63 × 5.0 × 10¹² = 2.3 × 10¹³ m/s² along the motion. Perpendicular: γ² = 2.78, α = 2.78 × 5.0 × 10¹² = 1.4 × 10¹³ m/s². The same lab dv/dt corresponds to different felt accelerations depending on direction.
5. Each leg: Δτ = Δt/γ = 10/1.25 = 8.0 years. Total proper time 16 years, against 20 years for the stay-at-home clock. The travelling worldline is bent (two straight segments) and has smaller spacetime length than the straight stay-at-home worldline.
6. Proper time along a null worldline is zero (Δs² = 0 for every segment), so dτ = 0 and dx^{μ}/dτ is undefined/infinite. Instead one uses a tangent vector of norm zero, defined up to scale — for a photon, essentially its energy-momentum four-vector (Topic 5), which is null. Δτ = 0: no proper time elapses along the ray, though lab clocks record 4 years between emission and absorption.

## Essay prompts

1. "Everything moves through spacetime at speed c." Assess this slogan using four-velocity: what is exactly true in it, what is misleading, and how would you state the correct claim?
2. A rocket crew feels constant 1g for 10 years of ship time. Discuss, with numbers, how far they can get, how much lab time passes, and why signals from home eventually fail to reach them. What does this teach about horizons?
