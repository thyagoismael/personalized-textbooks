# Topic 4 — The Schwarzschild Solution

Within months of Einstein publishing the field equations in November 1915, Karl Schwarzschild — serving on the Russian front, and dead of illness within the year — found the first exact solution. It describes the spacetime outside a spherical, non-rotating, uncharged mass: a star, a planet, or, if the mass is compressed enough, a black hole. Almost every test in this sprint is computed in this one geometry. Mercury orbits in the Sun's Schwarzschild spacetime; clocks on Earth tick in Earth's; light bends in the Sun's. Understanding this metric — what its coordinates mean, where it breaks down, and what its one parameter implies — is the gateway to applying general relativity.

## The metric

In coordinates (t, r, θ, φ), where t is the time kept by a distant observer and θ, φ are ordinary spherical angles, the Schwarzschild metric is

$$ ds^{2} = −(1 − r_s/r)c^{2}dt^{2} + dr^{2}/(1 − r_s/r) + r^{2}(dθ^{2} + sin^{2}θ dφ^{2}) $$

where the single parameter r_s, the Schwarzschild radius, is

$$ r_s = 2GM/c^{2} $$

and M is the total mass of the central body. The interval ds^{2} is what clocks and rulers measure: for a moving clock, ds^{2} = −c^{2}dτ^{2}, where dτ is the proper time the clock itself records. Far from the mass, r much larger than r_s, the factor (1 − r_s/r) approaches 1 and the metric becomes the flat spacetime of special relativity in spherical coordinates, as it must. The whole influence of the mass is carried by that one factor appearing twice: once multiplying the time term, once dividing the radial term. Note that the angular part, r^{2}(dθ^{2} + sin^{2}θ dφ^{2}), is unchanged from flat space. That is because the coordinate r is defined by circumference: a circle around the mass at coordinate r has circumference exactly 2πr, by construction. Radial distances, however, are not simply differences of r, because the dr^{2} coefficient exceeds 1: there is more radial space than Euclidean geometry would suggest, a first taste of spatial curvature.

## How big is r_s?

For the Sun, M = 1.99×10^{30} kg gives r_s = 2 × 6.674×10^{−11} × 1.99×10^{30}/9×10^{16} ≈ 2950 m, about 3 km — deep inside the Sun, whose radius is 696,000 km. For Earth, r_s ≈ 8.9 mm, the size of a pea, at the centre of a planet 6371 km in radius. For the Moon, r_s ≈ 0.11 mm. These numbers quantify Topic 1's stiffness: ordinary bodies are enormously larger than their Schwarzschild radii, so the factor (1 − r_s/r) at their surfaces differs from 1 by only r_s/R — about 4×10^{−6} for the Sun, 1.4×10^{−9} for Earth. General-relativistic effects at the surfaces of ordinary bodies are correspondingly tiny. Only when a mass is compressed to near its r_s — as in a neutron star, where r_s ≈ 4.1 km for 1.4 solar masses against a radius of 12 km — does the geometry become strongly non-Newtonian, and if compression proceeds past r_s, the solution describes a black hole, the subject of the next sprint.

## Reading the metric: clocks and rulers

Hold r, θ, φ fixed: an observer hovering at constant radius. Then ds^{2} = −(1 − r_s/r)c^{2}dt^{2}, so the hovering clock's proper time runs at dτ = √(1 − r_s/r) dt. Since the square root is less than 1, the hovering clock ticks slower than the distant clock whose time is t. This is gravitational time dilation, derived exactly in Topic 6. Now hold t fixed and move radially: the proper radial distance between r and r + dr is dr/√(1 − r_s/r), larger than dr. A radial ruler measurement from the surface of a neutron star outward finds more space than the coordinate difference suggests. Both effects trace back to the same factor, and both vanish as r grows.

The metric also tells us where hovering becomes impossible. At r = r_s the time coefficient vanishes and the radial coefficient diverges. This is not a physical singularity of spacetime — curvature there is finite for a large black hole — but a failure of these coordinates, like longitude at the North Pole. Its physical meaning is the event horizon: at r_s, even light directed outward cannot increase r, and inside, all future paths lead to smaller r. For a star, this region is never reached because the solution applies only outside the matter, and the star's surface sits at r much greater than r_s; inside the star a different, interior solution holds (Topic 8). The true singularity of the vacuum solution is at r = 0, where curvature diverges — hidden inside the horizon if a black hole forms, or replaced by ordinary matter if it does not.

## Uniqueness and scope

A remarkable theorem (Birkhoff's theorem) states that the Schwarzschild solution is the unique spherically symmetric vacuum solution, even if the source is pulsating radially. A spherically symmetric star that pulsates, collapses, or explodes produces exactly the same exterior spacetime throughout, provided spherical symmetry holds: no gravitational waves escape, because spherical pulsation has no quadrupole moment to radiate. Real bodies rotate, and rotation changes the exterior geometry to the Kerr solution, with frame-dragging effects; real bodies also have companions, tides, and atmospheres. But for the Sun–Mercury system, Earth clocks, and light grazing the Sun, Schwarzschild geometry is accurate far beyond current measurement needs, with corrections from rotation and other planets added as small perturbations.

## A note on coordinates and invariants

Coordinates are labels, and different labels give different-looking metrics for the same geometry. The Schwarzschild coordinates used here are chosen so that t matches distant clocks and r matches circumferences, which makes them ideal for astronomy. Other coordinate systems — Eddington–Finkelstein or Kruskal–Szekeres coordinates — remain well behaved at r = r_s and are used to describe horizon crossing and the global structure of black holes. What does not depend on labels are invariants: proper times along specified worldlines, redshifts between specified emitters and receivers, tidal accelerations measured by falling observers, and curvature scalars built from the Riemann tensor. When a formula in this sprint gives a number, it is always such an invariant or a ratio between specified observers, never a bare coordinate value. Keeping that discipline — asking "measured by whom, compared with what?" — prevents most beginner confusion in the subject, and it is the same discipline that separated the coordinate failure at r = r_s from the genuine singularity at r = 0.

> **Misconception:** The Schwarzschild radius is the physical size of the mass, or a surface where something dramatic happens to a falling observer. For the Sun and Earth, r_s is a tiny length buried inside the body where the exterior solution does not even apply. Where a horizon does exist, a freely falling observer crossing it notices nothing locally special (for a sufficiently large black hole); the horizon is a global, causal boundary — the point of no return — not a material surface or a curvature singularity. The singularity is at r = 0.

## Worked examples

**Example 1 — Schwarzschild radius of a person.** For M = 70 kg, r_s = 2 × 6.674×10^{−11} × 70/9×10^{16} ≈ 1.0×10^{−25} m, far smaller than a proton (about 10^{−15} m). To make a black hole of a person, all 70 kg would need compression into a region smaller than any known particle. This is why black holes form only from stellar collapse or similarly extreme processes.

**Example 2 — The factor at Earth's surface and in orbit.** At Earth's surface, r_s/R = 8.9×10^{−3}/6.37×10^{6} ≈ 1.4×10^{−9}, so √(1 − r_s/R) ≈ 1 − 7×10^{−10}: a surface clock loses about 7×10^{−10} × 86,400 s ≈ 60 microseconds per day relative to a distant clock. At the altitude of navigation satellites, r ≈ 2.66×10^{7} m, r_s/r ≈ 3.3×10^{−10}, and the loss is about 14 microseconds per day. The difference, about 46 microseconds per day, is the gravitational part of the satellite-clock correction examined in Topic 6.

**Example 3 — Proper radial distance near a neutron star.** For a 1.4-solar-mass neutron star, r_s ≈ 4.13 km and the surface is at R = 12 km. The proper distance from the surface to r = 24 km is the integral of dr/√(1 − r_s/r) from 12 to 24 km, which evaluates to about 13.8 km — roughly 1.8 km more than the coordinate difference of 12 km. Space itself is measurably stretched near the star; a surveyor with rulers would find the star's exterior roomier than Euclidean geometry allows.

## Exercises

1. Compute r_s for Jupiter (M = 1.90×10^{27} kg) and compare with its radius, 6.99×10^{7} m. What is r_s/R?
2. A spherical mass has r_s = 30 km. What is its mass in kilograms and in solar masses? At what radius is √(1 − r_s/r) = 0.9?
3. Show from the metric that a clock hovering at r = 2r_s ticks at 1/√2 ≈ 0.707 of the distant rate, and at r = 10r_s at about 0.949.
4. Why does the circumference of a circle at coordinate r equal 2πr exactly, while radial proper distance exceeds the coordinate difference? Which part of the metric is responsible for each?
5. State Birkhoff's theorem and explain why a spherically pulsating star emits no gravitational waves.
6. Earth would become a black hole if compressed to r_s ≈ 8.9 mm. What mass would have to be compressed into a sphere of Earth's present radius to make a black hole that size? Give the answer in solar masses.

### Solutions

1. r_s = 2 × 6.674×10^{−11} × 1.90×10^{27}/9×10^{16} ≈ 2.8 m. r_s/R ≈ 2.8/6.99×10^{7} ≈ 4.0×10^{−8}.
2. M = r_s c^{2}/(2G) = 3.0×10^{4} × 9×10^{16}/(2 × 6.674×10^{−11}) ≈ 2.0×10^{31} kg ≈ 10 solar masses. √(1 − r_s/r) = 0.9 gives 1 − r_s/r = 0.81, so r_s/r = 0.19 and r ≈ 5.26r_s ≈ 158 km.
3. dτ/dt = √(1 − r_s/r). At r = 2r_s: √(1 − 1/2) = 0.707. At r = 10r_s: √(1 − 0.1) = √0.9 ≈ 0.949.
4. The angular part of the metric is r^{2}(dθ^{2} + sin^{2}θ dφ^{2}), identical to flat space, so circumferences are 2πr by the definition of the coordinate r. The radial coefficient 1/(1 − r_s/r) exceeds 1, so proper radial distance dr/√(1 − r_s/r) exceeds dr.
5. The spherically symmetric vacuum solution is unique and static: Schwarzschild. A radially pulsating source therefore has an unchanging exterior field; with no time-varying quadrupole moment, there is nothing to radiate gravitational waves.
6. M = Rc^{2}/(2G) = 6.37×10^{6} × 9×10^{16}/(1.335×10^{−10}) ≈ 4.3×10^{33} kg ≈ 2160 solar masses, compressed into an Earth-sized sphere.

## Essay prompts

1. Explain how to read physical information — clock rates, radial distances, circumferences — directly from the Schwarzschild metric, and why the coordinate r must not be confused with measured radial distance.
2. Schwarzschild found his solution in 1916, yet black holes were not taken seriously as physical objects for decades. Using the sizes of r_s for ordinary bodies, explain why the solution was first understood as describing the exterior of stars, and what has to happen to matter for the horizon at r = r_s to become physically relevant.
