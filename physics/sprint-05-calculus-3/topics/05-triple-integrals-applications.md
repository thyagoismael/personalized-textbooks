# 5. Triple integrals and applications (mass, centre of mass)

A cast metal part is not uniform: one end cooled faster and is denser, or it contains a heavier insert. Its total mass is not density times volume unless you know which density. Chop the part into small boxes. Mass of each box ≈ density there × box volume. Add them all, shrink the boxes, take the limit. That is the triple integral. Same idea as Topic 4, one dimension up: a density spread through a volume, totalled.

Triple integrals compute volume, mass, centre of mass, moments of inertia, total charge, and average values in 3D. They are how you answer "where does this object balance?" before cutting metal.

## 5.1 Definition and iterated integrals

The **triple integral** of f over a solid region E is ∫∫∫_E f(x, y, z) dV, with dV a small volume element. In Cartesian coordinates, dV = dx dy dz in any order. Compute as three iterated integrals, innermost first, each time treating the other variables as constants.

Worked example. ∫∫∫ (x + y + z) dV over the unit cube 0 ≤ x, y, z ≤ 1. By symmetry each term contributes the same. ∫∫∫ x dV = (∫₀¹ x dx)(∫₀¹ dy)(∫₀¹ dz) = (1/2)(1)(1) = 1/2. Three terms give 3/2. Check magnitude: f ranges 0 to 3, average over the cube should be 3/2 by symmetry (centre value), volume 1, total 3/2. Correct.

For a box region and a separable integrand f = g(x)h(y)k(z), the integral factors into three single integrals. Use this whenever it applies; it converts one hard problem into three easy ones.

General regions: describe E by inequalities. Common pattern: (x, y) ranges over a region R in the plane, and z runs from a bottom surface z = g₁(x, y) to a top surface z = g₂(x, y). Then integrate z first, then the resulting double integral over R as in Topic 4.

Worked example. Volume of the tetrahedron bounded by x = 0, y = 0, z = 0, and x + y + z = 1. For fixed (x, y) in the triangle x ≥ 0, y ≥ 0, x + y ≤ 1, z runs 0 to 1 − x − y. Volume = ∫₀¹ ∫₀^{1−x} (1 − x − y) dy dx. Inner: [(1 − x)y − y²/2]₀^{1−x} = (1 − x)² − (1 − x)²/2 = (1 − x)²/2. Outer: ∫₀¹ (1 − x)²/2 dx = 1/6. Check against geometry: a tetrahedron with three perpendicular edges of length 1 has volume (1/3)(base area 1/2)(height 1) = 1/6. Correct.

> **Misconception:** "Triple integrals are just double integrals done slower." The setup difficulty is real: describing a 3D region with correct limits is the hard part, and order choice matters more. The integration itself is usually routine. Spend your time on the region description; verify with a known volume or symmetry whenever possible.

## 5.2 Mass and centre of mass

If ρ(x, y, z) is **density** (mass per unit volume), then

mass M = ∫∫∫_E ρ(x, y, z) dV.

The **centre of mass** (x̄, ȳ, z̄) is the density-weighted average position:

x̄ = (1/M) ∫∫∫_E xρ(x, y, z) dV, and similarly for ȳ, z̄.

The numerator ∫∫∫ xρ(x, y, z) dV is called a first moment. Physically, the object balances at its centre of mass: support it there and gravity produces no net torque. For a uniform object, ρ is constant and cancels; the centre of mass is the geometric centroid.

Worked example. Uniform box 0 ≤ x ≤ 4, 0 ≤ y ≤ 2, 0 ≤ z ≤ 6. By symmetry the centre is (2, 1, 3), the box centre. Verify x̄ by integral: M = ρ × 48. ∫∫∫ xρ(x, y, z) dV = ρ(∫₀⁴ x dx)(2)(6) = ρ × 8 × 12 = 96ρ. x̄ = 96ρ/48ρ = 2. Correct. Symmetry arguments are legitimate mathematics; use them, then spot-check one coordinate by integration when unsure.

Worked example with varying density. Unit cube 0 ≤ x, y, z ≤ 1, density ρ = x (denser toward x = 1). Mass M = ∫₀¹ x dx = 1/2 (other integrals give 1). First moment for x: ∫₀¹ x·ρ dx = ∫₀¹ x² dx = 1/3. So x̄ = (1/3)/(1/2) = 2/3. For y: ∫∫∫ yρ(x, y, z) dV = (∫₀¹ x dx)(∫₀¹ y dy)(1) = (1/2)(1/2) = 1/4, so ȳ = (1/4)/(1/2) = 1/2. Similarly z̄ = 1/2. Centre of mass (2/3, 1/2, 1/2): shifted toward the dense side, as expected. If your computed centre of mass lands outside the object for a convex uniform-ish body, or on the light side, you have made an error. For non-convex objects (a ring, a boomerang) the centre of mass can lie outside the material; that is real, not an error.

Units check: ρ in kg/m³, dV in m³, M in kg. xρ dV has units kg·m, divided by kg gives metres. If units fail, the formula is wrong.

> **Misconception:** "Centre of mass is where most of the mass is." No. It is a weighted average position. A dumbbell has most mass at the ends and its centre of mass in the empty middle. Confusing average position with densest region leads to wrong balance predictions.

## 5.3 Average value and moments of inertia

Average value of f over E: (1/Volume(E)) ∫∫∫ f(x, y, z) dV. Average temperature in a block, average density of a part.

The **moment of inertia** about an axis measures resistance to angular acceleration: I = ∫∫∫ (distance to axis)² ρ(x, y, z) dV. About the z-axis, distance² = x² + y². This is why a flywheel stores energy in its rim: mass far from the axis counts with distance squared. Doubling the radius at fixed mass quadruples I. You will compute these properly in mechanics; here, recognise the pattern: triple integral of (geometric factor) × density.

Worked mini-example. Thin rod along x from 0 to L, linear density λ (mass per length), moment of inertia about one end: I = ∫₀ᴸ x²λ dx = λL³/3 = ML²/3, since M = λL. About the centre it is ML²/12, four times smaller. Same rod, different axis, different I. Always state the axis.

Practical computation: real parts have complicated shapes. Engineers use CAD software that numerically integrates over a mesh — the definition again, with finite boxes (voxels or tetrahedra). Knowing the definition tells you what the software is doing and where its errors come from: coarse mesh, wrong density assignment, wrong units. Garbage density in, garbage centre of mass out, however pretty the render.

## Summary

A triple integral totals a density through a volume. Compute by iterated integrals; factor separable integrands over boxes; describe general regions by inequalities and check against known volumes. Mass is ∫∫∫ ρ dV; centre of mass is the density-weighted average position; moments of inertia weight by distance squared.

What you can now do: set up triple integrals over boxes and simple solids, compute mass and centre of mass for uniform and varying density, and sanity-check with symmetry, units, and known volumes.

Forward link: Topic 6 makes spheres and cylinders tractable by changing coordinates. Mechanics uses centre of mass and moments of inertia constantly; vector calculus (math-vector-calculus) adds flux through surfaces.

## Exercises

1. Compute ∫∫∫ 1 dV over the box 0 ≤ x ≤ 2, 0 ≤ y ≤ 3, 0 ≤ z ≤ 4. Interpret.
2. Compute ∫∫∫ x dV over 0 ≤ x ≤ 2, 0 ≤ y ≤ 1, 0 ≤ z ≤ 1.
3. A box 2 m × 3 m × 4 m has uniform density 500 kg/m³. Find its mass.
4. Find the centre of mass of a uniform box 0 ≤ x ≤ 4, 0 ≤ y ≤ 2, 0 ≤ z ≤ 6, by symmetry and by one integral check.
5. Unit cube with density ρ = x. Find mass and centre of mass.
6. Compute ∫∫∫ (x + y + z) dV over the unit cube.
7. Set up and compute the volume of the tetrahedron x, y, z ≥ 0, x + y + z ≤ 1.
8. Temperature in a block 0 ≤ z ≤ 2 (any x, y in unit square) is T = 20 + 10z °C. Find the average temperature.

## Solutions

1. Volume = 2 × 3 × 4 = 24. Integrating 1 over a region gives its volume (area in 2D, length in 1D).
2. (∫₀² x dx)(1)(1) = 2.
3. Volume 24 m³, mass = 500 × 24 = 12,000 kg. Check plausibility: 24 m³ of material at half water density is 12 tonnes. Yes.
4. Centre (2, 1, 3) by symmetry. Check z̄: ∫∫∫ z dV = (4)(2)(∫₀⁶ z dz) = 8 × 18 = 144; volume 48; z̄ = 3. Correct.
5. M = 1/2, centre (2/3, 1/2, 1/2). Worked in the text; reproduce it.
6. 3/2, by symmetry or factorisation.
7. Volume = ∫₀¹ ∫₀^{1−x} ∫₀^{1−x−y} dz dy dx = 1/6. Steps in the text.
8. Average over z: (1/2)∫₀² (20 + 10z) dz = (1/2)[20z + 5z²]₀² = (1/2)(40 + 20) = 30 °C. The x and y integrals cancel between numerator and volume. Check: T ranges 20 to 40, linear in z, average is midpoint 30. Correct.

## Essay prompts

1. Why is centre of mass a weighted average rather than the densest point? Use the dumbbell and the ρ = x cube to argue.
2. What would break in vehicle design if centre of mass were computed with uniform density for a vehicle whose engine, fuel, and passengers are concentrated unevenly?
3. Explain to a shopkeeper why a loaded truck tips more easily when heavy sacks are stacked high, using centre of mass in plain words.
