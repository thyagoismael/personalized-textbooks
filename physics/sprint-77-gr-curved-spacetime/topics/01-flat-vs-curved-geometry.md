# Topic 1 — Flat versus Curved Geometry

Draw a large triangle on a flat sheet of paper and add its angles: the sum is 180 degrees, however large the triangle. Draw a triangle on a globe with vertices at the north pole and at two points on the equator separated by 90 degrees of longitude. Each side is a quarter of a great circle, each angle is 90 degrees, and the sum is 270 degrees. Nothing was measured wrongly. The surface itself obeys different geometry. General relativity begins with the claim that spacetime — the four-dimensional union of space and time — is like the globe rather than the sheet: its geometry is not fixed to be flat, and what we call gravity is the observable consequence of that geometry. This topic builds the purely geometric vocabulary needed before any physics is added: how to tell flat from curved by measurements made entirely inside a space.

## Intrinsic tests of curvature

Curvature in this sprint always means **intrinsic curvature**: properties detectable by inhabitants who can measure distances and angles within the space but cannot step outside it. A cylinder looks curved from outside, yet a flat sheet can be rolled into a cylinder without stretching, so distances and angles measured on its surface are exactly Euclidean; intrinsically it is flat. A sphere cannot be flattened without stretching or tearing, and that impossibility is its curvature. The distinction matters because spacetime has no known "outside" to view it from. Only intrinsic measurements — clocks, rulers, light paths, falling bodies — are available, so only intrinsic curvature can be physical.

Three classic tests detect intrinsic curvature. First, **angle sums**: for a triangle of area A on a surface of constant Gaussian curvature K, the angle sum exceeds π radians by the **angle excess** E = K A. On a sphere of radius R, K = 1/R² is positive and sums exceed 180 degrees. On a saddle-shaped surface K is negative and sums fall short. Second, **parallel lines**: on a sphere, two lines that start out parallel — two meridians leaving the equator heading north — meet at the pole. On a saddle they diverge faster than in a plane. Third, **circles**: a circle of geodesic radius r (distance measured along the surface from centre to rim) has circumference less than 2πr on a sphere, more than 2πr on a saddle, and exactly 2πr only in flat space.

$$ (angle sum) = π + K A, and C(r) = 2πR sin(r/R) on a sphere $$

All three tests agree because they measure the same K. They also share a scaling lesson: curvature is a small-area effect. Halving the linear size of a triangle quarters its area and quarters the excess, so sufficiently small triangles look Euclidean to any fixed precision. This is why flat geometry is an excellent local approximation everywhere, and why the equivalence principle of the previous sprint — special relativity in a small freely falling laboratory — is compatible with curved spacetime globally. Curvature reveals itself only when measurements span a region comparable to the **curvature radius** R_curv = 1/√|K|.

## Positive, negative, and zero curvature

The sphere (K > 0) and the saddle (K < 0, the geometry of hyperbolic space) are the two constant-curvature alternatives to the plane. Real geometries, including spacetime near a planet, generally have curvature varying from place to place and direction to direction, but the constant cases calibrate intuition. On a sphere, initially parallel geodesics converge and refocus; triangles are "fat"; space, if spherical, is finite in volume yet has no edge. In hyperbolic geometry, parallel lines diverge, triangles are "thin" with angle sums approaching zero for very large triangles, and volume grows faster than in flat space. Neither behaviour requires an embedding picture: both are defined by their internal distance rules.

A useful quantitative feel comes from Earth itself. Its surface curvature is K = 1/(6.371 × 10⁶ m)² ≈ 2.46 × 10⁻¹⁴ m⁻². A triangle with sides of 100 km has area about 4.33 × 10⁹ m² and angle excess K A ≈ 1.07 × 10⁻⁴ rad ≈ 0.0061 degrees — undetectable in ordinary surveying, which is why flat maps work locally. A triangle with sides of 1000 km has one hundred times the area and an excess of about 0.61 degrees, easily measurable, and long-baseline geodesy must include it. The same logic will apply to spacetime: near Earth its curvature radius is enormous (Topic 5), so Newtonian gravity works, while near a neutron star the radius is kilometres and flat-space intuition fails completely.

## From surfaces to spacetime

Spacetime is four-dimensional and its geometry carries a sign structure surfaces lack: time intervals enter with the opposite sign to space intervals, as special relativity's interval already showed. Curvature there will mean that initially parallel freely falling trajectories converge or diverge (tidal effects), that clock rates cannot be synchronised globally the flat way, and that light paths bend relative to flat-space straight lines. The surface analogies are guides, not literal pictures: the rubber-sheet image of a heavy ball denting a membrane is doubly misleading, because it uses gravity to explain gravity and shows only space, while for slow-moving bodies the dominant curvature is in the time part of the geometry. Keep the intrinsic tests and drop the membrane.

The logical order of the sprint follows the geometry. First the **metric** (Topics 2–3): the rule that assigns intervals to nearby events, from which all distances, times, and angles follow. Then **geodesics** (Topic 4): the straightest paths the metric defines, which freely falling bodies and light follow. Then curvature proper (Topic 5): how geodesics deviate, measured by the curvature tensor. Then the first exact curved-spacetime metric, Schwarzschild (Topic 6), its most famous consequence, light bending (Topic 7), and the weak-field tests that tie geometry back to measurement (Topic 8). The field equations saying how matter produces curvature come in the next sprint; here geometry is taken as given and its consequences derived.

> **Misconception:** Curved spacetime means space is bent into a fifth dimension, like a sheet bent in a room. Intrinsic curvature needs no outside: the globe's inhabitants detect it with triangles and circles drawn on the surface, and spacetime curvature is likewise detected from inside, by tides, clocks, and light. A related error is that "curved" must mean visibly warped on human scales. Near Earth the spacetime curvature radius is about 10¹¹ m; the geometry is curved the way a continent-sized triangle is non-Euclidean — slightly, measurably, and with large cumulative consequences for orbits.

## Worked examples

**Example 1 — Angle excess on a globe.** A spherical triangle has angles 90°, 90°, and 90°. The excess is E = 270° − 180° = 90° = π/2 rad. With E = K A = A/R², the area is A = (π/2)R². The total area of the sphere is 4πR², so this triangle covers exactly one eighth of the surface — the octant bounded by three mutually perpendicular great circles, as expected.

**Example 2 — Circumference deficit.** On a sphere of radius R, walk a geodesic distance r = 0.5R from a pole in every direction and measure the circumference of the resulting circle. The formula gives C = 2πR sin(0.5) = 2πR × 0.479 = 3.01R, against the flat prediction 2πr = πR ≈ 3.14R. The deficit is about 4.1 percent. For Earth, r = 0.5R ≈ 3190 km and C ≈ 19,190 km instead of 20,015 km. At r = 0.1R the deficit shrinks to about 0.17 percent, showing the quadratic approach to flatness at small radius.

**Example 3 — How big must a triangle be?** Surveyors can measure angles to 1 arcsecond, about 4.85 × 10⁻⁶ rad. On Earth, excess E = A/R² reaches this when A = 4.85 × 10⁻⁶ × (6.371 × 10⁶)² ≈ 1.97 × 10⁸ m², a triangle of side roughly 21 km (equilateral area √3 s²/4). So even modest survey triangles reveal Earth's curvature to precise instruments — and, by analogy, precise clocks reveal spacetime curvature over laboratory height differences.

## Exercises

1. A spherical triangle on a sphere of radius 2.0 m has angle sum 200°. Find its area.
2. A saddle surface has K = −0.25 m⁻². A triangle of area 4.0 m² is drawn on it. Find the angle sum in degrees.
3. On a sphere of radius R, a circle of geodesic radius r = πR/2 (the equator, seen from the pole) has what circumference? Compare with 2πr and explain the geometry.
4. Two meridians start parallel at Earth's equator, 1000 km apart, heading north. How far apart are they at latitude 60°? (Circumference of the latitude circle scales as cos of latitude.)
5. Estimate the angle excess of an equilateral triangle of side 10 km on Earth, in arcseconds.
6. A cylinder of radius 1 m: a triangle drawn on it has angle sum exactly 180°. Explain using intrinsic versus extrinsic curvature, and state its Gaussian curvature.

### Solutions

1. Excess E = 20° = 0.349 rad. A = E R² = 0.349 × 4.0 ≈ 1.40 m².
2. E = K A = −0.25 × 4.0 = −1.0 rad ≈ −57.3°. Angle sum ≈ 180° − 57.3° = 122.7°.
3. C = 2πR sin(π/2) = 2πR, while 2πr = 2π(πR/2) = π²R ≈ 9.87R. The actual circumference is far smaller: the "circle" is the equator, and increasing r beyond πR/2 makes C shrink again as the circle approaches the opposite pole, reaching zero at r = πR.
4. Separation scales as cos(latitude): 1000 × cos 60° = 500 km. Initially parallel geodesics converge, the signature of positive curvature; they meet at the pole.
5. Area = (√3/4)(10⁴)² ≈ 4.33 × 10⁷ m². E = A/R² = 4.33 × 10⁷/4.06 × 10¹³ ≈ 1.07 × 10⁻⁶ rad ≈ 0.22 arcseconds. Small but within reach of precise geodesy.
6. The cylinder is a rolled flat sheet: distances and angles on it are preserved under unrolling, so all intrinsic tests give Euclidean results and K = 0. Its bending is purely extrinsic — visible only from outside. A sphere cannot be unrolled without distortion, so its curvature is intrinsic.

## Essay prompts

1. An inhabitant of a two-dimensional surface wants to determine whether her world is flat, spherical, or saddle-shaped without leaving it. Describe three independent measurements, the predicted outcome in each geometry, and how the required size of the measurements scales with the curvature radius.
2. The rubber-sheet picture is the most common image of curved spacetime and is misleading in at least two specific ways. Identify them, and explain what intrinsic measurements replace the picture when the "surface" is four-dimensional spacetime.
