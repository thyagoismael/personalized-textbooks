# Topic 1 — The Field Equations in Words and Symbols

John Archibald Wheeler summarised general relativity in one sentence: spacetime tells matter how to move; matter tells spacetime how to curve. The first half is the geodesic principle from the previous sprint: freely falling bodies and light rays follow the straightest possible paths, called geodesics, in a curved four-dimensional spacetime. The second half is the subject of this sprint. It is made precise by the Einstein field equations, published in November 1915 after roughly eight years of struggle. They are the gravitational analogue of Maxwell's equations: a set of differential equations that determine the field — here the geometry of spacetime itself — from its sources. Everything in this sprint, from Mercury's orbit to clocks on satellites to the first solution describing what we now call a black hole, is an application of, or a solution to, these equations.

## The equation

In symbols, the field equations are

$$ G_{μν} + Λ g_{μν} = (8πG/c^{4}) T_{μν} $$

Each symbol carries a precise meaning. The indices μ and ν each run over the four spacetime coordinates, conventionally labelled 0, 1, 2, 3 for time and the three space directions. Because both sides are symmetric 4×4 arrays — tensors — this one line is really ten equations, one for each independent pair (μ, ν). On the left sits geometry. The metric tensor g_{μν} is the object that encodes all distances and durations in spacetime: given coordinate differences, it tells you the actual interval between nearby events, and therefore everything about rods, clocks, and light cones. The Einstein tensor G_{μν} is built from the metric and its first and second derivatives; it measures a particular averaged part of spacetime curvature at each event. The constant Λ, the cosmological constant, is a small optional term discussed in Topic 3; for most of this sprint it is negligible and can be dropped. On the right sits matter and energy. The stress-energy tensor T_{μν} encodes, at each event, the density of energy, the flow of momentum, pressure, and internal stresses of whatever matter and radiation are present. The factor 8πG/c^{4}, built from Newton's constant G and the speed of light c, is the coupling constant: it sets how much curvature a given amount of energy produces. Its numerical value is about 2.08×10^{−43} in SI units, a fantastically small number, which is the first hint that spacetime is extremely stiff: ordinary amounts of matter bend it only slightly.

Read in words, then, the equation says: curvature here, now, is proportional to energy, momentum, pressure, and stress here, now. That locality is essential. The equations do not say that a distant mass reaches across space and pulls. They relate the geometry at an event to the matter at that same event. A planet far from the Sun moves as it does because the geometry along its worldline, established by the Sun's matter through the equations and propagated at most at light speed, has geodesics that curve around the Sun.

## What kind of equations are they?

The field equations are partial differential equations for the ten independent components of the metric. They are second order, because the Einstein tensor involves second derivatives of g_{μν}, just as Poisson's equation for the Newtonian potential involves second derivatives of Φ. They are also nonlinear: the Einstein tensor contains products of first derivatives of the metric as well as second derivatives. Nonlinearity is the mathematical expression of a physical fact with no Newtonian analogue — gravitational energy itself gravitates. The field is its own source, so solutions do not superpose: the spacetime of two stars is not the sum of the spacetimes of each star alone. This is why exact solutions are rare and precious, and why much of modern gravitational physics is numerical: supercomputers solve the equations on a grid, step by step, for merging black holes and neutron stars.

There is a further subtlety. Of the ten equations, only six are independent evolution equations. Four combinations are constraints that initial data must satisfy, and the remaining freedom corresponds to the fact that coordinates are labels we choose, not physical things: relabelling events cannot change physics. Counting carefully, the true dynamical content is two degrees of freedom per point — the two polarisations of gravitational waves, which a later sprint treats directly. The equations therefore determine geometry up to coordinate choice, which is exactly as it should be.

## The Newtonian limit as a sanity check

Any new theory of gravity must reproduce Newton's successes where Newton worked: slow motions, weak fields, small pressures. In that limit the metric differs only slightly from flat spacetime, and one component of the field equations reduces to Poisson's equation,

$$ ∇^{2} Φ = 4πGρ $$

where Φ is the Newtonian gravitational potential and ρ the mass density. This reduction is not automatic; it is what fixes the coupling constant to be exactly 8πG/c^{4} rather than some other multiple. The factor 8π looks arbitrary until you see that it is chosen so that the weak-field limit lands precisely on Newton, with the same G measured in laboratory Cavendish experiments. A theory that failed this test would have been dead on arrival in 1915, since Newtonian gravity already predicted planetary motions to high accuracy — with one famous exception, Mercury, taken up in Topic 5.

The smallness of the coupling also explains why the corrections are small in the Solar System. The relevant dimensionless measure of field strength near a mass M at distance r is GM/(rc^{2}). At Earth's surface this is about 7.0×10^{−10}; at the Sun's surface, about 2.1×10^{−6}. General-relativistic corrections to Newtonian predictions are typically of this relative size, which is why they hid for two centuries and why measuring them demanded either exquisite precision or extreme environments.

## Vacuum does not mean flat

Set the right-hand side to zero: no matter, no radiation, T_{μν} = 0. The equations become G_{μν} = 0 (ignoring Λ). It is tempting to read this as "no curvature", but that is wrong. The Einstein tensor is only part of the full curvature; in vacuum that part vanishes while the remaining part, described by the Weyl tensor, can be nonzero. The spacetime outside a star is vacuum — there is no matter where a planet orbits — yet it is curved, and that curvature is what guides the planet. Gravitational waves, too, are vacuum solutions: ripples of geometry travelling through empty space, carrying energy without any matter present. The field equations govern how curvature is generated by matter and how it propagates and interacts with itself in the matter's absence.

> **Misconception:** The field equations say mass creates a force that pulls on other masses, only written in fancier mathematics. They say no such thing. There is no gravitational force in general relativity, and no action at a distance. Matter determines local geometry through the field equations; bodies then follow geodesics of that geometry. A related error is reading G_{μν} = 0 as "spacetime is flat": vacuum regions outside stars and around black holes are curved, and that curvature is physically measurable through tides and orbits.

## Worked examples

**Example 1 — How stiff is spacetime?** The coupling constant is κ = 8πG/c^{4}. With G = 6.674×10^{−11} SI units and c = 3.00×10^{8} m/s, c^{4} ≈ 8.1×10^{33}, so κ ≈ 8π × 6.674×10^{−11} / 8.1×10^{33} ≈ 2.1×10^{−43} s^{2}/(kg·m). Curvature has units of inverse length squared, so producing curvature of order 1 m^{−2} — a curvature radius of one metre — would require an energy density of order 1/κ ≈ 5×10^{42} J/m^{3}. For comparison, the energy density of water from its rest mass alone is ρc^{2} = 1000 × 9×10^{16} = 9×10^{19} J/m^{3}, twenty-two orders of magnitude too small. Spacetime barely notices ordinary matter.

**Example 2 — Field strength at a neutron star.** A neutron star of mass 1.4 solar masses (M ≈ 2.8×10^{30} kg) and radius 12 km has GM/(Rc^{2}) = (6.674×10^{−11} × 2.8×10^{30})/(1.2×10^{4} × 9×10^{16}) ≈ 0.17. Corrections to Newtonian gravity at its surface are therefore of order 17 percent — not a small perturbation. Contrast Earth, where the same ratio is 7×10^{−10}. This single dimensionless number tells you which regime you are in and how hard the field equations must work.

**Example 3 — Counting equations.** A symmetric 4×4 tensor has 4 diagonal and 6 independent off-diagonal components, 10 in total, so the field equations are 10 equations for the 10 metric components. But 4 combinations are constraints and 4 freedoms are coordinate choice, leaving 10 − 4 − 4 = 2 genuine dynamical degrees of freedom: the two gravitational-wave polarisations. The counting is a useful check that the theory propagates waves but nothing extra.

## Exercises

1. Compute the coupling constant 8πG/c^{4} using G = 6.674×10^{−11} and c = 2.998×10^{8} m/s, and state its units in terms of curvature per unit energy density.
2. Compute GM/(Rc^{2}) for the Moon (M = 7.34×10^{22} kg, R = 1.74×10^{6} m) and for a white dwarf of one solar mass and radius 6×10^{6} m. Which needs general relativity for percent-level accuracy?
3. A region has energy density u = 10^{30} J/m^{3}. Estimate the curvature scale 1/√(κu) in metres. How does it compare with the size of an atom, 10^{−10} m?
4. Explain why the field equations cannot be solved by superposing solutions for individual masses, and name one physical consequence.
5. The metric has 10 components but gravity has 2 dynamical degrees of freedom. Account for the difference.
6. In the Newtonian limit one component gives ∇^{2}Φ = 4πGρ. If the coupling constant in the field equations were twice as large, what would go wrong observationally?

### Solutions

1. c^{4} = (2.998×10^{8})^{4} ≈ 8.08×10^{33}; 8πG ≈ 1.677×10^{−9}; ratio ≈ 2.08×10^{−43} in SI units, converting energy density (J/m^{3}) into curvature (m^{−2}).
2. Moon: GM/(Rc^{2}) ≈ (6.674×10^{−11} × 7.34×10^{22})/(1.74×10^{6} × 9×10^{16}) ≈ 3.1×10^{−11}. White dwarf: (6.674×10^{−11} × 1.99×10^{30})/(6×10^{6} × 9×10^{16}) ≈ 2.5×10^{−4}. Neither reaches percent level (10^{−2}), but the white dwarf's corrections, about 0.025 percent, are measurable spectroscopically; the Moon's are utterly negligible.
3. κu ≈ 2.08×10^{−43} × 10^{30} = 2.08×10^{−13} m^{−2}; 1/√(κu) ≈ 2.2×10^{6} m, thousands of kilometres — vastly larger than an atom. Even this enormous energy density curves spacetime only gently on laboratory scales.
4. The Einstein tensor is nonlinear in the metric: it contains products of derivatives, so the sum of two solutions is generally not a solution. Physically, gravitational field energy itself acts as a source. Consequence: two-body problems, such as merging black holes, require full numerical solution rather than adding one-body fields.
5. Four of the ten equations are constraints on initial data rather than evolution equations, and four freedoms correspond to arbitrary coordinate relabelling. 10 − 4 − 4 = 2, the two polarisations of gravitational waves.
6. The weak-field limit would give ∇^{2}Φ = 8πGρ, predicting twice the observed gravitational acceleration for a given mass density — contradicting Cavendish measurements of G and all of celestial mechanics. The coupling is fixed by demanding agreement with Newton where Newton works.

## Essay prompts

1. Wheeler's sentence divides general relativity into two halves. Explain which half the field equations express, which half they do not, and how the two halves combine to predict the motion of a planet. Where does the notion of force disappear?
2. The coupling constant is extraordinarily small, yet general relativity has large effects near neutron stars and black holes. Reconcile these facts quantitatively, using the dimensionless ratio GM/(Rc^{2}) for Earth, the Sun, and a neutron star.
