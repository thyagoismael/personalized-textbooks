# Topic 8 — Velocity Transformation in General, and the Experimental Verdict

Collinear velocity addition is only part of the story. A particle can move at an angle to the boost direction, and its velocity components transform in a way that mixes directions: a beam aimed sideways in one frame is aimed partly forward in another. This **aberration** of light and particles is observable, useful, and one more place where Newtonian intuition — velocities as arrows added tip to tail — fails quantitatively. This closing topic gives the general transformation, its main consequences, and a summary of how the whole sprint's claims have been tested.

## The general velocity transformation

For a boost at speed v along x, an object with velocity components (u′ₓ, u′y, u′z) in S′ has components in S:

$$ uₓ = (u′ₓ + v)/(1 + v u′ₓ/c²), \qquad u_y = u′y/(γ(1 + v u′ₓ/c²)) $$

with u_z analogous to u_y. Two features deserve attention. First, the transverse component is reduced by γ even when u′ₓ = 0: a particle fired purely sideways in S′ at speed u′y has, in S, components uₓ = v and u_y = u′y/γ. The sideways motion is time-dilated in S, because the particle's transverse displacement per unit S-time is reduced by the same γ that slows its clock. Second, if the object is a light pulse, |u′| = c, then |u| = c in S as well, but its direction changes: aberration. A pulse emitted purely sideways in S′ (u′ₓ = 0, u′y = c) has in S the components uₓ = v, u_y = c/γ. For v = 0.6c, γ = 1.25: uₓ = 0.6c, u_y = 0.8c, speed √(0.36 + 0.64) c = c, direction at arctan(0.8/0.6) ≈ 53.1° from the x-axis — tilted forward from the sideways direction by about 36.9°. Light emitted "sideways" by a fast ship goes diagonally forward in Earth's frame. The ship's crew, measuring in their own frame, see it go sideways; both are right, because direction, like simultaneity, is frame-dependent.

Run the transformation the other way and a famous effect appears: light from a star, arriving from ahead-sideways in Earth's frame, appears shifted toward the direction of motion for a moving observer — **stellar aberration**, known since Bradley's 1729 measurement (about 20 arcseconds for Earth's orbital motion, β ≈ 10⁻⁴) and given its exact relativistic form by the formula above. At relativistic speeds the effect is dramatic: for an observer moving at 0.99c, light from the entire forward hemisphere of the sky is concentrated into a cone of half-angle about 1/γ radians ≈ 8.1° around the direction of motion. This **headlight effect** (or beaming) governs how radiation from relativistic jets appears: material ejected at γ ≈ 10 toward us has its emission beamed into a cone of about 5.7°, brightened enormously, which is why some astrophysical jets appear one-sided — the receding counter-jet is beamed away and dimmed. Particle physicists use the same beaming: decay products of a fast particle emerge in a forward cone of angle ~1/γ, and detector geometry is designed around it.

## Fresnel drag: a historical test

When light travels through a moving medium, velocity addition predicts its speed in the laboratory. Light in still water moves at c/n, with n ≈ 1.333. If the water flows at speed v, Newtonian addition would give c/n + v; full dragging of the ether would give the same; no dragging would give c/n. Relativity gives, by the addition formula with u′ = c/n: u = (c/n + v)/(1 + v/(nc)) ≈ c/n + v(1 − 1/n²) for small v. The coefficient (1 − 1/n²) ≈ 0.437 for water is the **Fresnel drag coefficient**, measured by Fizeau in 1851, decades before relativity, and explained by Fresnel with an ad hoc partial-drag hypothesis. Einstein later cited Fizeau's result as among the experiments that guided him. It is a clean example of velocity addition being measurable at ordinary speeds when precision is high: the correction term is first order in v/c, not second, because one of the velocities being added is a substantial fraction of c.

## The experimental verdict on this sprint

Time dilation and length contraction are not speculative. The evidence, in rough historical order: Fizeau's drag coefficient (1851) confirms velocity addition; stellar aberration confirms the direction transformation; Ives–Stilwell (1938) measured the transverse Doppler shift, i.e. time dilation, with fast ions, since refined to parts in 10⁹; Rossi–Hall and Frisch–Smith (1940s–1963) confirmed muon lifetime dilation in the atmosphere; Hafele–Keating (1971) flew atomic clocks around the world and found the predicted nanosecond differences; muon storage rings confirm dilation at γ ≈ 29.3 under extreme acceleration; satellite navigation applies proper-time corrections continuously, and would fail visibly within hours without them; particle accelerators rely on dilated lifetimes and velocity addition as design formulas, with γ up to thousands. Length contraction has no direct macroscopic measurement — nothing macroscopic moves fast enough — but it is confirmed wherever the muon-frame account is needed and is inseparable from time dilation in the Lorentz transformation; a theory with dilation but no contraction is inconsistent. Modern tests constrain deviations from the Lorentz transformation to parts in 10¹⁸ or better in some sectors. The effects of this sprint are among the most precisely verified statements in physics.

A sense of scale to carry forward: at β = 0.1, γ − 1 ≈ 0.5 percent; at β = 0.5, about 15 percent; at β = 0.9, γ ≈ 2.29; at β = 0.99, γ ≈ 7.09; at β = 0.999, γ ≈ 22.4. The action is all in the last few percent of c. Everyday life is Newtonian to one part in 10¹², which is why Newton worked for two centuries — and why the corrections, when they finally matter, arrive as a complete revision of what time and length mean rather than a small patch.

> **Misconception:** Because length contraction has never been directly photographed or ruler-measured on a fast macroscopic object, it is less certain than time dilation. The two effects are one transformation; every confirmation of dilation in a situation analysable from the moving frame — muons above all — simultaneously confirms contraction, and the Lorentz transformation's parameters are constrained as a package by modern tests. A related error: aberration means light "bends" toward the motion like a thrown ball carried by a train. A ball's velocity adds Newtonianly and its speed changes; light's speed does not change, only its direction, by exactly the amount the transformation dictates — the 0.6-0.8-1.0 triangle of the sideways pulse is the signature.

## Worked examples

**Example 1 — Sideways particle.** A ship moves at 0.8c (γ = 1.667) relative to Earth and fires a particle sideways (perpendicular to motion) at 0.6c in the ship frame. Earth measures uₓ = 0.8c and u_y = 0.6c/1.667 = 0.36c. Speed in Earth's frame: √(0.64 + 0.1296) c = √0.7696 c ≈ 0.877c. Direction: arctan(0.36/0.8) ≈ 24.2° from the ship's direction of motion. Newton would predict components (0.8c, 0.6c), speed c, angle 36.9° — wrong in every particular, and impossibly fast for a massive particle.

**Example 2 — Fresnel drag numbers.** Water flows at v = 10 m/s through a tube; light travels with the flow. Speed in still water: c/1.333 ≈ 2.25 × 10⁸ m/s. Relativistic prediction: u ≈ c/n + 0.437 × 10 m/s ≈ c/n + 4.37 m/s. Newtonian full drag predicts c/n + 10 m/s; no drag predicts c/n. Fizeau measured the partial value, distinguishing theories differing by metres per second in 2.25 × 10⁸ — a relative precision of about 10⁻⁸, achieved interferometrically in 1851.

**Example 3 — Beaming cone.** A particle with γ = 100 decays, emitting photons isotropically in its rest frame. In the laboratory, photons emitted sideways in the rest frame emerge at angle about 1/γ = 0.01 rad ≈ 0.57° from the particle's direction, and half the photons fall within a cone of roughly this half-angle. A detector 10 m downstream sees the decay products concentrated in a spot of radius about 10 × 0.01 = 0.1 m. This forward focusing is why high-energy detectors are built as long, narrow instruments along the beam line, and why a γ = 100 particle's decay looks like a narrow jet rather than a spherical spray.

## Exercises

1. A ship at 0.6c emits a light pulse backward-and-sideways in its frame: u′ₓ = −0.6c, u′y = 0.8c. Find the components and direction in Earth's frame, and verify the speed is c.
2. A particle is fired sideways at 0.8c from a ship moving at 0.6c. Find its velocity components, speed, and direction in Earth's frame.
3. Estimate the stellar aberration angle for Earth (orbital speed 30 km/s) in arcseconds, using angle ≈ β radians for small β. (1 rad ≈ 206,265 arcseconds.)
4. Light travels through glass of n = 1.5 moving at 5 m/s in the same direction. Compute the Fresnel drag coefficient and the light speed in the laboratory to first order in v.
5. A relativistic jet has γ = 5. Estimate its beaming cone half-angle in degrees, and the γ needed for a cone of 1 degree.
6. A source moves at 0.99c toward a detector, emitting light isotropically in its rest frame. Photons emitted at 90° in the source frame arrive at what angle in the detector frame? (Use uₓ = v, u_y = c/γ for the sideways pulse, with γ ≈ 7.09.)

### Solutions

1. Denominator: 1 + v u′ₓ/c² = 1 + 0.6 × (−0.6) = 0.64. uₓ = (−0.6 + 0.6)c/0.64 = 0. u_y = 0.8c/(1.25 × 0.64) = 0.8c/0.8 = c. In Earth's frame the pulse goes purely sideways. Aberration has rotated it forward by exactly enough to cancel its backward component — a neat check that direction is frame-dependent while speed is not.
2. uₓ = 0.6c. u_y = 0.8c/γ = 0.8c/1.25 = 0.64c. Speed: √(0.36 + 0.4096) c = √0.7696 c ≈ 0.877c. Direction: arctan(0.64/0.6) ≈ 46.8° from the direction of motion.
3. β = 30/300,000 = 1.0 × 10⁻⁴ rad ≈ 1.0 × 10⁻⁴ × 206,265 ≈ 20.6 arcseconds, matching Bradley's observed aberration constant.
4. Drag coefficient 1 − 1/n² = 1 − 1/2.25 ≈ 0.556. Light speed ≈ c/1.5 + 0.556 × 5 ≈ 2.00 × 10⁸ + 2.78 m/s.
5. Half-angle ≈ 1/γ = 0.2 rad ≈ 11.5°. For 1 degree = 0.01745 rad, γ ≈ 1/0.01745 ≈ 57.3.
6. uₓ = 0.99c, u_y = c/7.09 ≈ 0.141c. Angle from the direction of motion: arctan(0.141/0.99) ≈ 8.1°, which is 1/γ radians as expected. Half the source's sky is compressed into this narrow cone.

## Essay prompts

1. Explain aberration using the velocity transformation, from Bradley's arcseconds to relativistic beaming, and why it confirms the same physics as time dilation.
2. Summarize the experimental evidence for time dilation, length contraction, and velocity addition, and assess the claim that length contraction is the weak link because it lacks a direct macroscopic measurement.
