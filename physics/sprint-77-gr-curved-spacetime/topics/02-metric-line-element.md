# Topic 2 — The Metric and the Line Element

A map is useless without its scale bar, and on a curved surface the scale varies from place to place and direction to direction. The **metric** is the precise version of that scale bar: a rule that takes the coordinate differences between two nearby points and returns the actual physical distance — or, in spacetime, the actual interval — between them. Everything measurable in geometry follows from this one rule. Lengths of curves come from adding up infinitesimal pieces; angles come from comparing directions through the same rule; geodesics are the paths that extremise the total. This topic introduces the metric through familiar flat examples, then the sphere, then flat spacetime, so that the curved-spacetime metrics of later topics read as variations on a known theme.

## The line element in flat space

In Cartesian coordinates the squared distance between nearby points is Pythagoras applied infinitesimally:

$$ ds² = dx² + dy² + dz² $$

This is the **line element**. It looks trivial because Cartesian coordinates are adapted to flat space: coordinate differences are already physical distances. Change coordinates and the same geometry wears a different formula. In plane polar coordinates (r, θ), a step dr outward and a step dθ around give perpendicular physical displacements dr and r dθ, so

$$ ds² = dr² + r² dθ² $$

The coefficient r² is not curvature; it records that a given dθ corresponds to more physical distance at larger r. Likewise in spherical polar coordinates, ds² = dr² + r² dθ² + r² sin²θ dφ². The lesson generalises and is worth stating plainly: **complicated-looking metric coefficients do not imply curvature**, and simple-looking ones do not imply flatness. Coordinates are labels; the metric translates labels into measurements; curvature is what remains invariant when labels change.

The line element earns its keep by integration. The length of a curve is the integral of ds along it, with the argument written explicitly: for a curve given as r(θ), ds = √(r² + (dr/dθ)²) dθ, so length L = ∫ √(r(θ)² + (dr/dθ)²) dθ over the θ range. A circle r = constant = R gives L = ∫ R dθ from 0 to 2π, equal to 2πR, recovering the familiar result from the metric alone. Areas work similarly: the area element in polar coordinates is r dr dθ, the product of the two perpendicular physical step sizes, and integrating r dr dθ over a disc returns πR².

## The metric of a sphere

Confine attention to the surface of a sphere of radius R, using colatitude θ (from the north pole) and longitude φ. A step dθ moves along a meridian a physical distance R dθ. A step dφ moves along a latitude circle of radius R sin θ, a physical distance R sin θ dφ. The steps are perpendicular, so

$$ ds² = R² dθ² + R² sin²θ dφ² $$

Compare with the flat polar line element dr² + r² dθ²: the sphere's version is the same pattern with r replaced by the constant R and an extra sin²θ. Yet this geometry is curved, while polar coordinates on a plane are flat. The difference is global consistency: no change of coordinates turns the sphere's line element into dx² + dy² over any finite patch, whereas polar coordinates are Cartesian coordinates in disguise. Curvature is precisely this obstruction.

The sphere metric immediately reproduces Topic 1's tests. The equator θ = π/2 has ds = R dφ, circumference 2πR. A latitude circle at colatitude θ has circumference 2πR sin θ: at latitude 60° (θ = 30°) that is πR, half the equator's, matching the meridian convergence computed earlier. The area element is R² sin θ dθ dφ; integrating θ from 0 to π and φ from 0 to 2π gives 4πR². A geodesic circle of radius r = Rθ around the pole has circumference 2πR sin(r/R), the deficit formula of Topic 1. One line element contains all of it.

## The Minkowski metric: flat spacetime

Special relativity's interval is a line element with a minus sign:

$$ ds² = −c² dt² + dx² + dy² + dz² $$

The convention here — time negative, space positive — is used throughout this sprint. For a moving clock, ds² is negative and the proper time it records is dτ = √(−ds²)/c, giving dτ = dt √(1 − v²/c²), time dilation from the metric. For light, ds² = 0: null intervals. For two events at the same time, ds² is the squared spatial distance. The single formula sorts every pair of nearby events into timelike, null, or spacelike, and every observer agrees on the sorting because ds² is invariant.

Note the structural parallel with the sphere. In both cases the metric coefficients may depend on position (r² in polar, sin²θ on the sphere) without any physics changing. In Minkowski space written in spherical coordinates, ds² = −c² dt² + dr² + r² dθ² + r² sin²θ dφ², the angular part is exactly the sphere metric scaled by r². Curved spacetime will modify this: coefficients will depend on position in ways no coordinate change can undo, most importantly the coefficient of dt², which sets clock rates, and the coefficient of dr², which sets radial distances. The Schwarzschild metric of Topic 6 differs from Minkowski in exactly those two coefficients, by factors (1 − 2GM/rc²) and its reciprocal — small near Earth, decisive near a compact star.

## Reading a metric

A practical skill: given any line element, extract physics by setting most differentials to zero. Set dθ = dφ = 0 to get radial proper distance; set dr = dθ = dφ = 0 to get the rate of a stationary clock; set ds² = 0 to get light paths and coordinate speeds. Cross terms such as a dt dφ term, absent here but present for rotating masses, mean the coordinates twist relative to local inertial frames. Diagonal metrics with position-dependent coefficients, the kind in this sprint, are the gentle introduction.

Also keep units straight: every term in ds² must have units of length squared. That is why time enters as c² dt² and angles enter multiplied by a length squared. When a metric coefficient looks dimensionless but multiplies dθ², a length scale is hiding in it, as R² does on the sphere. Checking units term by term catches most transcription errors before they become physics errors.

> **Misconception:** If the metric coefficients depend on position, spacetime must be curved. Polar coordinates refute this: r² dθ² has a position-dependent coefficient in perfectly flat space. The converse error also occurs: writing flat spacetime in unusual coordinates can produce cross terms and varying coefficients that look like gravity. Curvature is decided by invariant tests — geodesic deviation, angle excess, the curvature tensor — never by the appearance of one coordinate expression. Coordinates are bookkeeping; the metric is the translation to measurement; curvature is what no bookkeeping can remove.

## Worked examples

**Example 1 — Length from the polar metric.** A spiral is given by r = aθ for θ from 0 to 2π, with a = 1.0 m. Then dr/dθ = a and ds = √(a²θ² + a²) dθ = a√(θ² + 1) dθ. The length is L = ∫ a√(θ² + 1) dθ from 0 to 2π. Using ∫ √(θ² + 1) dθ = (1/2)[θ√(θ² + 1) + ln(θ + √(θ² + 1))], evaluate at 2π: (1/2)[2π√(4π² + 1) + ln(2π + √(4π² + 1))] = (1/2)[2π × 6.36 + ln(12.64)] = (1/2)[39.97 + 2.54] ≈ 21.3 m. One turn of the spiral, ending at r = 6.28 m, is about 21 m long.

**Example 2 — Distances on Earth from the sphere metric.** Two points on the equator differ in longitude by Δφ = 0.010 rad. With θ = π/2, ds = R dφ, so the separation is R Δφ = 6.371 × 10⁶ × 0.010 ≈ 63.7 km. At latitude 60° the same Δφ gives R sin 30° Δφ ≈ 31.9 km. Same coordinate difference, half the physical distance — the metric coefficient doing its job.

**Example 3 — Proper time from the Minkowski metric.** A clock moves at v = 0.60c for a coordinate time Δt = 10 years in an inertial frame. Along its worldline dx = v dt, so ds² = −c² dt² + v² dt² = −c² dt²(1 − 0.36) = −0.64 c² dt². Proper time Δτ = √(0.64) Δt = 0.80 × 10 = 8.0 years. The metric returns time dilation without invoking any separate postulate.

## Exercises

1. In polar coordinates, a particle moves with dr/dt = 2.0 m/s and dθ/dt = 0.50 rad/s at r = 4.0 m. Find its speed from the line element.
2. Using ds² = R² dθ² + R² sin²θ dφ², find the circumference of the latitude circle at latitude 45° on Earth (R = 6371 km) and the area of the polar cap north of it. (Cap area: integrate R² sin θ dθ dφ with θ from 0 to 45°.)
3. A light pulse in flat spacetime travels from (t, x) = (0, 0) to (3.0 μs, 900 m). Compute ds² and classify the interval. What x would make it exactly null?
4. Write the Minkowski line element in cylindrical coordinates (ρ, φ, z) and state the physical length corresponding to dφ at ρ = 2.0 m for dφ = 0.10 rad.
5. A clock moves at 0.80c. Using the metric, find dτ/dt, and the proper time elapsed during 5.0 years of coordinate time.
6. On a sphere of radius R = 3.0 m, a small rectangle spans Δθ = 0.10 rad and Δφ = 0.20 rad at colatitude θ = 60°. Estimate its side lengths and area from the metric.

### Solutions

1. ds²/dt² = (dr/dt)² + r²(dθ/dt)² = 4.0 + 16 × 0.25 = 8.0, so speed = √8.0 ≈ 2.83 m/s. The tangential part r dθ/dt = 2.0 m/s equals the radial part.
2. Latitude 45° means θ = 45°, sin θ = 0.707. Circumference = 2πR sin θ = 2π × 6371 × 0.707 ≈ 28,300 km. Cap area = 2πR²(1 − cos 45°) = 2π × (6371)² × 0.293 ≈ 7.47 × 10⁷ km², about 14.6 percent of Earth's surface.
3. ds² = −(3.00 × 10⁸ × 3.0 × 10⁻⁶)² + 900² = −900² + 900² = 0. The interval is null — as it must be, since 900 m in 3.0 μs is exactly c. (With c = 2.998 × 10⁸ m/s, c Δt = 899 m and ds² is slightly positive; the numbers were chosen for c ≈ 3.00 × 10⁸ m/s.) Null requires x = c Δt ≈ 900 m.
4. ds² = −c² dt² + dρ² + ρ² dφ² + dz². The φ step has physical length ρ dφ = 2.0 × 0.10 = 0.20 m.
5. dτ/dt = √(1 − 0.64) = 0.60. Proper time = 0.60 × 5.0 = 3.0 years.
6. Meridian side: R Δθ = 3.0 × 0.10 = 0.30 m. Latitude side: R sin 60° Δφ = 3.0 × 0.866 × 0.20 ≈ 0.52 m. Area ≈ 0.30 × 0.52 ≈ 0.156 m², matching the area element R² sin θ Δθ Δφ = 9.0 × 0.866 × 0.020 ≈ 0.156 m².

## Essay prompts

1. "Coordinates are labels; the metric is the translation to measurement." Explain this distinction using polar coordinates on a plane and the sphere metric, and show how it protects against two opposite errors: seeing curvature where there is none, and missing it where there is.
2. The Minkowski line element encodes time dilation, the invariance of the interval, and the light-cone structure in one formula. Derive each from ds² = −c² dt² + dx² + dy² + dz², and discuss what changes, conceptually, when the coefficients are allowed to depend on position.
