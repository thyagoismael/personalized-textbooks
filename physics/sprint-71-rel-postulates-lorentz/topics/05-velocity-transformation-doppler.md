# Topic 5 — Velocity Transformation, Aberration, and the Relativistic Doppler Effect

If velocities do not simply add, how do they combine? This topic differentiates the Lorentz transformation to obtain the velocity-transformation rules, then applies them to light: the direction of a light ray changes between frames (aberration), and its frequency shifts by a formula that includes a transverse effect with no Newtonian counterpart. These results close the loop with Topic 1: the transformation rules are exactly those needed for c to be invariant, and they show how any speed below c stays below c under any sequence of boosts.

## Transforming velocities

Let a particle move with velocity components (u_x, u_y, u_z) in S, so u_x = dx/dt and so on. Differentiating the Lorentz transformation, dx′ = γ(dx − v dt) and dt′ = γ(dt − v dx/c²). Dividing,

$$ u′_x = (u_x − v) / (1 − v u_x / c²) $$

$$ u′_y = u_y / (γ(1 − v u_x / c²)) $$

with u′_z analogous to u′_y. The inverse transformation replaces v by −v and swaps primed and unprimed quantities. For collinear motion the rule is often written as velocity addition: if S′ moves at v relative to S and a particle moves at u′ in S′, then in S its speed is

$$ u = (u′ + v) / (1 + u′v / c²) $$

The denominator is the whole story. At low speeds u′v/c² is negligible and Galileo returns. If u′ = c, then u = (c + v)/(1 + v/c) = c exactly. If u′ and v are both below c, the result is below c: writing the formula in terms of β values, (β₁ + β₂)/(1 + β₁β₂) is less than 1 whenever both β₁ and β₂ are, since 1 − (β₁ + β₂)/(1 + β₁β₂) = (1 − β₁)(1 − β₂)/(1 + β₁β₂), which is positive. No sequence of boosts reaches or exceeds c.

Two spacecraft approach each other, each at 0.90c relative to a station. In the station frame their closing speed — the rate at which the distance between them shrinks — is 1.80c. That is not the velocity of anything; it is a difference of two velocities in one frame, and it may exceed c. The velocity of one spacecraft in the other's frame is (0.90c + 0.90c)/(1 + 0.81) = 1.80c/1.81 = 0.994c. Distinguishing closing speed from relative velocity resolves many apparent violations of the speed limit.

## Aberration of light

Apply the transformation to a light ray. In S the ray makes angle θ with the x axis, so u_x = c cos θ and u_y = c sin θ. In S′,

$$ cos θ′ = (cos θ − β) / (1 − β cos θ) $$

This is **relativistic aberration**: the direction of light depends on the frame, tilted toward the direction of motion. A ray that travels perpendicular to the motion in S′ (θ′ = 90°) has cos θ = β in S; at β = 0.60, θ = 53.1°, tilted forward from the transverse direction. Astronomers observe the classical version of this effect as stellar aberration, about 20.5 arcseconds, from the orbital motion of the observing platform at 30 km/s; the relativistic formula contains the classical one as its low-speed limit and adds corrections of order β².

Aberration also explains the headlight effect: radiation emitted isotropically in the rest frame of a fast source is concentrated into a forward cone in the laboratory. Half the photons emitted by a source moving at γ = 10 fall within an angle of roughly 1/γ = 0.10 rad, about 5.7°, of the forward direction. Synchrotron radiation and relativistic jets are shaped by this beaming.

## The relativistic Doppler effect

For light emitted by a source moving directly away from an observer at speed v, the observed frequency is

$$ f_obs = f_emit √((1 − β) / (1 + β)) $$

and for approach the fraction inverts. At β = 0.60, a receding source's frequency is multiplied by √(0.40/1.60) = 0.50: the light is redshifted by a factor of two in wavelength. At β = 0.80 the factor is √(0.20/1.80) = 1/3. The formula combines two effects: the classical stretching of wavefront spacing because the source moves between emissions, and time dilation of the source's clock. It depends only on the relative speed, not on which of source or observer is "really" moving, as the relativity principle demands; the classical sound Doppler effect, by contrast, distinguishes source motion from observer motion because air provides a medium.

There is also a **transverse Doppler effect**: light emitted perpendicular to the motion in the source frame is observed redshifted by the factor 1/γ, purely from time dilation. At β = 0.60, the observed frequency is 0.80 of the emitted frequency even with no radial motion. This second-order effect, of order β²/2 at low speeds, was measured in canal-ray experiments and is now tested precisely with fast ions and atomic clocks; it is a direct measurement of time dilation in optical form.

For small β, the longitudinal formula expands as f_obs ≈ f_emit(1 − β + β²/2 − …) for recession. The first-order term is the familiar classical shift used in radar and astronomy; the β²/2 term is the relativistic correction. At β = 0.01, the correction is 5 × 10⁻⁵ of the frequency, measurable with good spectroscopy.

## Rapidity: addition made simple

Velocity addition looks awkward, but a change of variable simplifies it. Define the **rapidity** φ by β = tanh φ. Then γ = cosh φ and γβ = sinh φ, and collinear boosts add rapidities: φ_total = φ₁ + φ₂. At β = 0.60, φ = 0.693; two such boosts give φ = 1.386, hence β = tanh(1.386) = 0.882, matching (0.60 + 0.60)/(1 + 0.36) = 1.20/1.36 = 0.882. Rapidity is unbounded as β approaches 1, which is the precise sense in which c is infinitely far away in velocity space: reaching it would require infinite rapidity, hence infinite energy. Topic 8 uses rapidity again for four-vectors.

> **Misconception:** If two objects approach at 0.90c each, each must measure the other approaching at 1.80c, violating the speed limit. The 1.80c figure is a closing speed computed in a third frame; the relative velocity measured in either object's frame is 0.994c. A second misconception is that the Doppler shift of light works like sound, with different formulas for moving source and moving observer. In vacuum there is no medium, so only relative motion matters, and the transverse shift exists precisely because moving clocks run slow.

## Worked examples

**Example 1 — Adding velocities.** A spacecraft moves at 0.50c relative to a station and launches a probe forward at 0.50c relative to itself. The probe's station-frame speed is u = (0.50c + 0.50c)/(1 + 0.25) = 1.00c/1.25 = 0.80c, not c. Launching a second probe from the first at another 0.50c relative step gives (0.80 + 0.50)/(1 + 0.40) = 1.30/1.40 = 0.929c. Each step gains less; c is approached asymptotically, never reached.

**Example 2 — Transverse velocity component.** In S, a particle moves purely transversely: u_x = 0, u_y = 0.60c. Frame S′ moves at v = 0.80c (γ = 1.667). Then u′_x = (0 − 0.80c)/(1 − 0) = −0.80c, and u′_y = 0.60c/(1.667 × 1) = 0.36c. The speed in S′ is √(0.80² + 0.36²) c = √(0.64 + 0.1296) c = √0.7696 c = 0.877c. Note that the transverse component shrank even though transverse lengths are unchanged; the time transformation is responsible.

**Example 3 — Doppler shift of a spectral line.** A source recedes at 0.60c and emits light of wavelength 500 nm in its rest frame. The observed wavelength is stretched by the inverse of the frequency factor: λ_obs = λ_emit √((1 + β)/(1 − β)) = 500 × √(1.60/0.40) = 500 × 2.0 = 1000 nm, in the infrared. If instead the source approaches at 0.60c, λ_obs = 500/2.0 = 250 nm, in the ultraviolet. The symmetry between approach and recession factors is a check on the formula.

## Exercises

1. Two probes move in the same direction at 0.60c and 0.80c relative to a station. Find the speed of the faster probe in the slower probe's frame.
2. A particle moves at u_x = 0.80c, u_y = 0 in S. Find its velocity in S′ moving at v = 0.60c. Then find its velocity in a frame moving at v = 0.80c.
3. A light ray travels at θ = 90° in S. With β = 0.60, find cos θ′ and θ′ in S′.
4. A source recedes at 0.80c emitting 600 nm light. Find the observed wavelength. What if it approaches at 0.80c?
5. Light is emitted transversely in the source frame at frequency 5.0 × 10¹⁴ Hz; the source moves at 0.80c. Find the observed frequency from the transverse Doppler effect.
6. Compute the rapidity for β = 0.80, double it, and convert back to β. Verify with the velocity-addition formula.

### Solutions

1. Relative speed = (0.80c − 0.60c)/(1 − 0.80 × 0.60) = 0.20c/(1 − 0.48) = 0.20c/0.52 = 0.385c. The naive difference 0.20c is wrong by nearly a factor of two.
2. For v = 0.60c: u′_x = (0.80c − 0.60c)/(1 − 0.48) = 0.20c/0.52 = 0.385c, the same result as Exercise 1, as it must be. For v = 0.80c: u′_x = (0.80c − 0.80c)/(1 − 0.64) = 0. The second frame is the particle's rest frame.
3. cos θ′ = (cos 90° − 0.60)/(1 − 0.60 cos 90°) = −0.60. So θ′ = 126.9°. In S′ the ray is tilted backward from transverse, because S′ moves forward relative to S; equivalently, rays tilt toward the direction of motion of the frame in which they are described as more forward.
4. Receding: λ_obs = 600 × √((1.80)/(0.20)) = 600 × 3.0 = 1800 nm. Approaching: λ_obs = 600/3.0 = 200 nm.
5. γ = 1.667 at 0.80c, so f_obs = f_emit/γ = 5.0 × 10¹⁴/1.667 = 3.0 × 10¹⁴ Hz. The redshift exists despite zero radial velocity in the source frame; it is time dilation made visible.
6. φ = atanh(0.80) = 1.099. Doubling gives 2.197, and tanh(2.197) = 0.976. Velocity addition: (0.80 + 0.80)/(1 + 0.64) = 1.60/1.64 = 0.976. Agreement confirms that rapidities add.

## Essay prompts

1. Derive the collinear velocity-addition rule from the Lorentz transformation and prove that combining two speeds below c always gives a speed below c, while c combined with anything gives c. Explain the difference between closing speed and relative velocity with a numerical example.
2. The relativistic Doppler formula depends only on relative motion, unlike the sound Doppler effect. Explain why, identify the two physical ingredients in the light formula, and describe the transverse Doppler effect as evidence for time dilation.
