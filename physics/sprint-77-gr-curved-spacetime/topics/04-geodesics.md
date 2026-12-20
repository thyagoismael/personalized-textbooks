# Topic 4 — Geodesics: The Straightest Paths

A freely falling body near Earth, a planet orbiting the Sun, and a light ray grazing a star have one thing in common in general relativity: each follows a **geodesic**, the straightest possible path through curved spacetime, determined entirely by the metric and the initial position and direction. No gravitational force pulls them. The geodesic idea converts gravity from a force acting in spacetime into a property of spacetime's geometry, and it explains why all bodies fall alike: a path defined by geometry cannot depend on the composition of the body traversing it. This topic defines geodesics three equivalent ways — straightest, extremal, and autoparallel — and shows how Newtonian gravity emerges as the slow-motion limit.

## Straightest paths on surfaces

On a sphere, geodesics are great circles: circles whose centre coincides with the sphere's centre, such as the equator and the meridians. Latitude circles other than the equator are not geodesics; following one requires continuous steering toward the pole. Long-haul flights show the consequence: the shortest route between two cities at latitude 45° separated by 90° of longitude is not along the parallel. The parallel has length R cos 45° × (π/2) ≈ 7076 km for Earth, while the great-circle route, with central angle 60°, has length R × π/3 ≈ 6672 km, saving about 400 km by heading initially poleward of east. "Straight" on a curved surface means: at each step, continue in the same direction without turning left or right within the surface. An ant walking on a globe, never steering, traces a great circle.

Two properties generalise. First, a geodesic is fixed by a starting point and starting direction, just as a straight line is. Second, geodesics can refocus: all meridians leaving the north pole reconverge at the south pole, so initially diverging straightest paths meet again — impossible in flat space, and a direct display of curvature that Topic 5 quantifies.

## Extremal proper time

In spacetime, timelike geodesics **maximise** the proper time between two events, among all timelike paths connecting them. The sign surprises everyone raised on least-action principles, but it is already true in flat spacetime: the inertial twin ages most. A clock that travels out and back at 0.60c, with each leg taking 5.0 years of coordinate time and covering 3.0 light-years, records 4.0 years per leg, 8.0 years total, while the stay-at-home clock on the straight worldline records 10 years. Any detour through space costs proper time, because the interval subtracts spatial displacement. In curved spacetime the same principle holds with the curved metric: free fall is the path of extremal (locally maximal) ageing.

$$ δτ = 0, with τ = (1/c) ∫ √(−g_{μν} (dx^{μ}/dλ) (dx^{ν}/dλ)) dλ $$

This variational characterisation is often the fastest route to physics. In the weak-field, slow-motion limit, dτ ≈ dt (1 + Φ/c² − v²/2c²) with Φ the Newtonian potential, so extremising τ is equivalent to extremising ∫ (v²/2 − Φ) dt, Hamilton's principle, whose Euler–Lagrange equation is acceleration = −∇Φ. Newtonian gravity is geodesic motion read through clock rates: bodies fall toward where clocks tick slower, in the precise sense that the proper-time-maximising path bends that way. Spatial curvature contributes only at higher order for slow bodies, which is why the rubber-sheet picture, showing only spatial denting, misleads: an apple falls mainly because of time curvature.

Light follows **null geodesics**, paths with ds² = 0 at every step. Proper time along them is zero, so the variational statement uses an affine parameter instead, but the geometric content is the same: straightest possible, no steering. Spacelike geodesics exist mathematically (shortest spatial paths in a chosen slicing) but no body traverses them.

## The geodesic equation

In coordinates, a geodesic x^{μ}(λ) obeys

$$ d²x^{μ}/dλ² + Γ^{μ}_{αβ} (dx^{α}/dλ) (dx^{β}/dλ) = 0 $$

where the **Christoffel symbols** Γ^{μ}_{αβ} are built from first derivatives of the metric: Γ^{μ}_{αβ} = (1/2) g^{μσ} (∂_α g_{σβ} + ∂_β g_{σα} − ∂_σ g_{αβ}). They play the role of a position-dependent "gravitational field" in the chosen coordinates: where they vanish, motion is straight in those coordinates; where they do not, coordinate paths bend. In flat space in polar coordinates the geodesic equation reproduces the familiar centrifugal and Coriolis terms — a reminder that nonzero Γ can be pure coordinate effect. The invariant content is again in combinations that coordinates cannot remove, namely curvature.

For timelike geodesics the natural parameter is proper time τ itself; for null geodesics any affine parameter, proportional to an inertial-frame time along the ray, serves. Initial data are position and four-velocity (or direction, for light); the equation then determines the whole path. Orbits, trajectories, and lensing calculations are all, mechanically, integrations of this equation in a given metric — or smarter uses of conserved quantities the metric's symmetries provide, as Topic 6 illustrates.

## Weight, floors, and rockets

The geodesic picture reframes everyday gravity. A person standing on Earth is not following a geodesic: the floor exerts an upward force, accelerating them away from the free-fall path, and that acceleration is what a scale measures as weight and what the body feels. A person in a freely falling lift, or in orbit, follows a geodesic and feels weightless, even though spacetime curvature at their location is nearly the same as at the surface. Orbit is continuous free fall whose geodesic, in curved spacetime, closes around the planet: a station at 400 km altitude moves at 7.67 km/s, period about 92 minutes, following the straightest path available, which happens to be a circle in spatial projection. Rockets and floors supply non-gravitational forces that bend worldlines away from geodesics; gravity itself supplies none.

This also clarifies what "gravitational force" language still does well. In weak fields and slow motion, geodesic motion is numerically indistinguishable from Newtonian force language, and engineers rightly keep using it. The geodesic view is needed when precision, light, clocks, or strong fields enter — exactly the regimes of Topics 6 to 8.

> **Misconception:** Geodesics are shortest paths, so free fall minimises something like distance or time. In spacetime, timelike geodesics maximise proper time between events; the twin who travels ages less, not more. A second error: a geodesic is a path in space, like an orbit drawn on paper. It is a path in spacetime — a worldline — and its spatial projection can look curved, closed, or even stationary (a dropped apple's worldline bends in spacetime while its spatial path is a straight vertical line). Judging straightness from the spatial shadow alone gives wrong answers.

## Worked examples

**Example 1 — Great circle versus parallel.** Two points at latitude 45°, longitudes differing by 90°. The parallel route: R cos 45° × Δφ = 6371 × 0.707 × 1.571 ≈ 7076 km. The great-circle central angle Δ satisfies cos Δ = sin²45° + cos²45° cos 90° = 0.50, so Δ = 60° = 1.047 rad and the geodesic length is 6371 × 1.047 ≈ 6672 km. The geodesic is about 404 km (5.7 percent) shorter and initially heads northeast rather than east.

**Example 2 — Maximal ageing in flat spacetime.** Events A and B are separated by 10 years in an inertial frame at the same place. Path 1 stays: τ = 10 years. Path 2 goes out at 0.80c for 5.0 years coordinate time (4.0 light-years) and returns symmetrically: each leg τ = 5.0 × √(1 − 0.64) = 3.0 years, total 6.0 years. Path 3 goes out at 0.60c and back: total 8.0 years as computed above. The straight worldline wins, and faster detours age less. Free fall in curved spacetime is the same maximisation with the curved metric.

**Example 3 — Newtonian limit from proper time.** A particle moves in potential Φ = −GM/r. Extremising τ with dτ ≈ dt (1 + Φ/c² − v²/2c²) is equivalent to extremising ∫ (v²/2 − Φ) dt, since multiplying the integrand by −c² and dropping constants does not move the extremum. The Euler–Lagrange equation gives a = −∇Φ = −(GM/r²) r̂. At Earth's surface this is 9.81 m/s² downward; a body dropped from rest falls 10 m in t = √(2 × 10/9.81) ≈ 1.43 s. Geodesic motion and Newtonian fall agree to the precision of the approximation.

## Exercises

1. Two cities on the equator are separated by 60° of longitude. Find the geodesic distance (R = 6371 km). A second pair at latitude 60° has the same longitude difference: find the parallel-route length and state whether the geodesic is longer or shorter.
2. A clock travels at 0.60c for 5.0 years of coordinate time, then returns at 0.60c. How much does it age, and how much does the stay-at-home clock age? Which worldline is the geodesic?
3. Show from dτ ≈ dt (1 + Φ/c² − v²/2c²) that a particle at rest in a potential well, then released, initially accelerates toward more negative Φ. (Argue from extremising τ, or use the equivalent Lagrangian.)
4. A station orbits at radius 6771 km from Earth's centre (GM = 3.986 × 10¹⁴ m³/s²). Compute its circular-orbit speed and period, and explain in one sentence why its crew is weightless.
5. All meridians from the north pole reconverge at the south pole, 20,015 km away along the surface. What does this refocusing demonstrate about curvature, and what is the analogous statement for freely falling bodies near Earth?
6. A light ray and a slow particle are released side by side horizontally near Earth's surface. Both follow geodesics. Why does the particle's spatial path curve down noticeably in 1 s while the ray's does not, even though both are "falling"?

### Solutions

1. Equator: geodesic is the equator itself, length R × π/3 = 6371 × 1.047 ≈ 6672 km. At latitude 60°, parallel length = R cos 60° × π/3 ≈ 3336 km. The geodesic is shorter still (it bulges poleward), though the saving is smaller than at latitude 45° for this separation.
2. Each leg: τ = 5.0 × 0.80 = 4.0 years; total 8.0 years. Stay-at-home: 10 years. The stay-at-home worldline is the (flat-spacetime) geodesic and maximises proper time; the travelling clock was accelerated at turnaround, leaving the geodesic.
3. Extremising ∫ (1 + Φ/c² − v²/2c²) dt is equivalent to extremising ∫ (v²/2 − Φ) dt. The Euler–Lagrange equation is a = −∇Φ. Since Φ is more negative deeper in the well, −∇Φ points toward decreasing Φ: the particle accelerates toward where clocks tick slowest, maximising its total proper time.
4. v = √(GM/r) = √(3.986 × 10¹⁴/6.771 × 10⁶) = √(5.887 × 10⁷) ≈ 7673 m/s. Period = 2πr/v = 2π × 6.771 × 10⁶/7673 ≈ 5545 s ≈ 92.4 minutes. Crew and station follow the same geodesic, so no floor force acts and they feel weightless.
5. Initially diverging geodesics reconverge: positive curvature focuses geodesics. Analogously, freely falling bodies released side by side near Earth converge slowly (tidal effect), because their worldlines are geodesics in curved spacetime; the convergence rate measures curvature (Topic 5).
6. Both worldlines bend in spacetime by the same geometry, but the particle spends 1 s covering a short spatial distance, falling (1/2) g t² ≈ 4.9 m, while the ray covers 3.0 × 10⁸ m in that second and its direction changes by roughly g t/c ≈ 3.3 × 10⁻⁸ rad. Light bending accumulates to measurable angles only over astronomical paths or near compact masses (Topic 7).

## Essay prompts

1. "Gravity is not a force; bodies follow geodesics, and floors push people off them." Explain this claim to a sceptical Newtonian, covering weight, orbits, and why universality of free fall becomes automatic. Where does Newtonian force language remain the better tool?
2. Timelike geodesics maximise proper time. Reconcile this with least-action intuition, prove it for the flat-spacetime twin case at general speed, and explain how the same principle yields Newtonian gravity in the weak-field limit.
