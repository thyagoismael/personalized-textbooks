# Topic 6 — Fermat's Principle: Least Time

A lifeguard on a beach must reach a swimmer in trouble. Running on sand is fast. Swimming is slow. The fastest route is neither the straight line to the swimmer nor running to the point nearest the swimmer and then swimming straight out. It is a bent path: run farther along the beach than the straight line suggests, enter the water at a point that balances fast running against slow swimming. Light does exactly this. Fermat's principle says the path light takes between two points is the path of least travel time, more precisely a stationary time. Reflection and Snell's law both fall out of this one statement. This topic is an introduction: enough to derive both laws and to understand what variational principles are, without the full calculus of variations.

## Optical path length

Define the **optical path length** of a segment as n times its geometric length, where n is the refractive index. For several segments, add n₁L₁ + n₂L₂ + ... . Travel time is optical path length divided by c, since time in a medium is L/v = nL/c. Minimising time and minimising optical path length are the same problem. A metre of glass, n = 1.50, counts as 1.50 m of optical path and takes as long as 1.50 m in vacuum. Optical engineers design with optical path length constantly: lens thickness, fibre delay, and interferometer arms are all compared in these units.

**Fermat's principle:** light travelling between two fixed points follows a path whose optical path length is stationary under small variations of the path. Stationary usually means minimum, occasionally maximum or saddle in contrived mirror geometries. For every case in this sprint, read it as least time. The precise word matters later, in advanced mechanics, where the same structure becomes the principle of least action. Note the pattern now; it recurs across physics.

## Deriving the reflection law

Point A and point B are on the same side of a plane mirror. Light goes from A to a point P on the mirror, then to B. Both segments are in the same medium, so least time means least total length AP + PB. Vary P along the mirror. The shortest broken path is found by the mirror trick: reflect B across the mirror to B′. Then AP + PB = AP + PB′, minimised when A, P, B′ are collinear, a straight line. That condition gives equal angles at P: incidence equals reflection. The reflection law is least path in disguise. It also explains the image construction of Topic 1: B′ is the image point, and the straight line A to B′ is the back-extrapolated ray.

## Deriving Snell's law

Now A is in medium 1, index n₁, and B is in medium 2, index n₂, with a flat boundary between. Light crosses at point P. Let the perpendicular distances be a and b, and let x measure where P sits along the boundary from the foot of A's perpendicular, with total horizontal separation d. The optical path length is:

$$ S(x) = n₁ √(a² + x²) + n₂ √(b² + (d − x)²) $$

Least time: dS/dx = 0. Differentiating, n₁ x/√(a² + x²) − n₂ (d − x)/√(b² + (d − x)²) = 0. But x/√(a² + x²) is sin θ₁, where θ₁ is the incidence angle from the normal, and (d − x)/√(b² + (d − x)²) is sin θ₂. So n₁ sin θ₁ = n₂ sin θ₂. Snell's law, derived in four lines. The lifeguard's bent path is the same equation with speeds instead of indices: sin θ₁/v₁ = sin θ₂/v₂ in the appropriate form. Light is not deciding anything. The variational statement is a compact summary of wave propagation, equivalent to the boundary phase matching of PHYS-050. Treat it as a powerful calculating tool, not as intention in nature.

## What Fermat explains beyond flat boundaries

In a medium where n varies gradually, least time bends rays continuously. Hot air above asphalt has lower index; sky rays bend up to the eye, producing a mirage of water that is not there. Atmospheric refraction lifts the apparent Sun near the horizon by about 0.5°, lengthening the day by minutes. Graded-index fibres, Topic 8, bend rays smoothly back to the axis by design.

Fermat also explains imaging. A lens shape that makes optical path length equal for all rays from object point to image point brings them in phase and in focus. Ellipsoidal mirrors focus one focal point to the other exactly, because optical path via any point on the ellipsoid is constant. Paraboloids focus parallel rays exactly. Spherical mirrors and simple lenses only approximate the constant-path condition paraxially, which is the deep reason for spherical aberration in Topic 4.

> **Misconception:** "Fermat's principle means light knows the destination and plans the fastest route, so physics is teleological." Wrong. The principle is mathematically equivalent to local laws, Snell's law at each boundary and wave propagation in between, which involve no foresight. Variational principles are summaries, not mechanisms. They are used because they are compact and powerful, in optics and in mechanics alike. Confusing a summary with a cause is a philosophical error, not a physics result.

## Worked examples

**Example 1 — optical path and delay.** Light crosses 10 mm of glass, n = 1.50, then 10 mm of air. Optical path: 1.50 × 10 mm + 1.00 × 10 mm = 25 mm. Time: 0.025 m / (2.998 × 10⁸ m/s) = 8.3 × 10⁻¹¹ s, or 83 ps. The glass adds 5 mm of optical path over the same geometric thickness of air, a delay of about 17 ps. Check scale: light travels about 0.30 mm in 1 ps. 25 mm needs about 83 ps. Correct. Picosecond delays matter in fibre networks and laser timing.

**Example 2 — lifeguard numbers.** Running at 6.0 m/s and swimming at 1.5 m/s, the speed ratio 4.0 plays the role of an index ratio in the Snell form. The optimal path runs most of the way, because swimming is four times slower.

**Example 3 — mirage check.** Index of air falls with temperature. Near hot ground, n is smaller. A ray heading downward into lower n bends away from the normal, Topic 2 applied layer by layer, until it turns upward entirely, a graded version of total internal reflection. The eye receives sky light from a downward direction and interprets it as reflection from a surface. No surface, no water. The limiting case is instructive: with no temperature gradient, no bending, no mirage.

## Calculation exercises

1. Compute the optical path length of 20 mm of water, n = 1.33, plus 30 mm of air. Find the travel time.
2. A glass plate 5.0 mm thick, n = 1.52, replaces 5.0 mm of air in a beam path. By how much does optical path length increase? By how much time?
3. State Fermat's principle and use the mirror trick to show incidence equals reflection. A sketch in words is acceptable.
4. Derive Snell's law from dS/dx = 0 for the two-medium geometry in the text. Identify sin θ₁ and sin θ₂ in the derivative.
5. Air n₁ = 1.00 above water n₂ = 1.33. A light source is 0.60 m above the surface, a target 0.80 m below it, horizontal separation 1.0 m. Estimate, by trying x = 0.55 m and x = 0.65 m, which crossing point gives smaller optical path. Compute S for both.
6. A fibre 1.0 km long, n = 1.48, carries a pulse. Find the travel time. Compare with 1.0 km in vacuum.
7. An ellipsoidal mirror reflects light from one focus to the other with constant optical path. Explain why all rays arrive in phase, and one application.
8. Atmospheric refraction raises the apparent Sun by about 0.5° at the horizon. The Sun's apparent motion is about 15° per hour. By roughly how many minutes does this extend the visible day, counting sunrise and sunset?

## Essay prompts

1. "Light takes the least-time path" sounds like purpose in nature. Replace the teleology with the local-law explanation, and say why physicists keep the variational form anyway.
2. Explain a road mirage and Snell's window as relatives: one graded index, one sharp boundary. What does the eye wrongly assume in each case?
3. Least action in mechanics has the same mathematical shape as Fermat's principle. What does that suggest about how physics summarises local laws, and what would break if stationary meant maximum in ordinary refraction?

## Solutions

1. Optical path: 1.33 × 20 mm + 1.00 × 30 mm = 26.6 + 30 = 56.6 mm. Time: 0.0566 m / (2.998 × 10⁸ m/s) = 1.89 × 10⁻¹⁰ s, about 189 ps.
2. Increase: (1.52 − 1.00) × 5.0 mm = 2.6 mm of optical path. Time increase: 0.0026 m / c = 8.7 × 10⁻¹² s, about 8.7 ps.
3. Fermat: stationary, here least, optical path. Reflect B to B′ across the mirror. AP + PB = AP + PB′ for any P on the mirror, by symmetry. This sum is least when A, P, B′ are collinear. Equal angles at P follow from the geometry of the straight line and the mirror symmetry: incidence equals reflection.
4. S(x) = n₁√(a² + x²) + n₂√(b² + (d − x)²). dS/dx = n₁x/√(a² + x²) − n₂(d − x)/√(b² + (d − x)²) = 0. The fractions are sin θ₁ and sin θ₂ respectively, angles from the normal. Hence n₁ sin θ₁ = n₂ sin θ₂.
5. x = 0.55 m: air segment √(0.60² + 0.55²) = √0.6625 = 0.814 m. Water segment √(0.80² + 0.45²) = √0.8425 = 0.918 m. S = 0.814 + 1.33 × 0.918 = 0.814 + 1.221 = 2.035 m. x = 0.65 m: air √(0.36 + 0.4225) = 0.885 m. Water √(0.64 + 0.1225) = 0.873 m. S = 0.885 + 1.33 × 0.873 = 0.885 + 1.161 = 2.046 m. The x = 0.55 m crossing has smaller optical path. The true optimum lies near there, shifted from the straight-line crossing. Trial evaluation is Fermat's principle used as an algorithm.
6. Optical path: 1.48 km. Time: 1480 m / (2.998 × 10⁸ m/s) = 4.94 × 10⁻⁶ s, about 4.9 μs. Vacuum: 1000 m/c = 3.34 μs. The fibre adds about 1.6 μs per kilometre. Network latency budgets are built on this number.
7. Constant optical path means equal travel time and equal phase for every reflected ray, so they reinforce at the second focus. Applications: medical lithotripters focus shock waves similarly; ellipsoidal reflectors in projectors and some telescopes use the optical version.
8. 0.5° at 15° per hour is 0.5/15 hour = 2.0 minutes at each end. Sunrise earlier and sunset later add about 4 minutes to the visible day. Latitude and season change the exact figure; the scale is minutes, not seconds or hours.

## Summary

Optical path length, n times geometric length, measures travel time in units of c. Fermat's principle: the actual path makes optical path stationary, in practice least. It yields the reflection law by the mirror trick and Snell's law by differentiating S(x). Graded index bends rays continuously: mirages, atmospheric lifting of the Sun, graded-index fibres. Constant optical path is the condition for perfect focusing, exact for ellipsoids and paraboloids, approximate for spheres. The principle summarises local wave laws; it does not imply foresight.

**What you can now do:** compute optical path and delay, derive both boundary laws from least time, estimate optimal crossing points numerically, and explain mirages without inventing a surface.

Forward link: Topic 7 applies Snell's law at a curved boundary, producing image formation by refraction and the apparent-depth effect. Topic 8 turns total internal reflection into fibre engineering.
