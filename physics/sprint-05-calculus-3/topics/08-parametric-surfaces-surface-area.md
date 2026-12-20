# 8. Parametric surfaces and surface area (intro)

A sheet-metal part starts as a flat blank and is bent into a curved shell. How much material do you order? Not the area of its shadow on the floor — the actual area of the curved surface, because paint, sheet, and heat loss all scale with true area. A parametric surface describes the shell with two parameters, and surface area comes from adding up small tangent-plane patches, the 2D analogue of arc length in Topic 7.

This is an introduction: parametrising planes, cylinders, spheres, and graphs, and computing surface area with the cross-product formula. Vector calculus will later integrate fields (flux) over these surfaces; area is the scalar warm-up.

## 8.1 Parametric surfaces

A **parametric surface** is r(u, v) = (x(u, v), y(u, v), z(u, v)), where (u, v) ranges over a region in the parameter plane. Each (u, v) gives a point in space. Fixing v and varying u traces a curve on the surface; fixing u and varying v traces another. Together they form a grid on the surface, like latitude and longitude on Earth.

Examples. Plane z = 2x + 3y: r(u, v) = (u, v, 2u + 3v). Here u = x, v = y. Cylinder radius R: r(θ, z) = (R cos θ, R sin θ, z), with θ ∈ [0, 2π]. Sphere radius R: r(φ, θ) = (R sin φ cos θ, R sin φ sin θ, R cos φ), the spherical coordinates of Topic 6 with ρ = R fixed. Graph of z = f(x, y): r(x, y) = (x, y, f(x, y)).

Parametrisation is a choice. The same surface admits many. Choose one whose parameter region is a simple rectangle when possible; constant limits make integrals easier, as in Topic 6.

## 8.2 Tangent vectors and the area element

Partial derivatives r_u and r_v are vectors tangent to the surface, along the grid curves. A small parameter rectangle du × dv maps to a small parallelogram on the surface with sides r_u du and r_v dv. Its area is |r_u × r_v| du dv (cross product magnitude = parallelogram area, from PHYS-004). So the **surface area** is

A = ∫∫_D |r_u × r_v| du dv,

over the parameter region D. The factor |r_u × r_v| is the Jacobian-like correction: how much the parametrisation stretches area at each point. If r_u and r_v are perpendicular unit vectors, the factor is 1 and area is preserved locally. Usually it is not.

Worked example. Plane r(u, v) = (u, v, 2u + 3v) over the unit square 0 ≤ u, v ≤ 1. r_u = (1, 0, 2), r_v = (0, 1, 3). Cross product r_u × r_v = (0×3 − 2×1, 2×0 − 1×3, 1×1 − 0×0) = (−2, −3, 1). Magnitude √(4 + 9 + 1) = √14 ≈ 3.74. Area = ∫∫ √14 du dv = √14 × 1 = √14. Check plausibility: the plane is tilted; its shadow on the xy-plane has area 1, true area must exceed 1. √14 ≈ 3.74 means steep tilt, consistent with slopes 2 and 3. Also note (−2, −3, 1) is perpendicular to the plane — it is the normal vector, and its components echo the plane equation z − 2x − 3y = 0. Not a coincidence.

For a graph z = f(x, y), r(x, y) = (x, y, f(x, y)) gives r_x = (1, 0, f_x), r_y = (0, 1, f_y), cross product (−f_x, −f_y, 1), magnitude √(1 + f_x² + f_y²). So

A = ∫∫ √(1 + f_x² + f_y²) dA.

Flat graph (f constant): factor 1, area = base area. Tilted plane z = x over unit square: f_x = 1, f_y = 0, factor √2, area √2. Check: the surface is a rectangle 1 by √2 (slope length), area √2. Correct.

> **Misconception:** "Surface area equals the area of the region underneath." Only for flat horizontal surfaces. Tilt or curvature always increases true area above the shadow. Ordering sheet metal by shadow area guarantees running short. The factor √(1 + f_x² + f_y²) ≥ 1 quantifies exactly how short.

## 8.3 Cylinder, sphere, cone

Worked example. Lateral surface of cylinder radius R, height h (no caps). r(θ, z) = (R cos θ, R sin θ, z). r_θ = (−R sin θ, R cos θ, 0), r_z = (0, 0, 1). Cross product magnitude: r_θ × r_z = (R cos θ, R sin θ, 0), magnitude R. Area = ∫₀^h ∫₀^{2π} R dθ dz = 2πRh. Check by unrolling: rectangle width 2πR (circumference), height h, area 2πRh. Correct. For R = 3, h = 4: area = 24π ≈ 75.4.

Worked example. Sphere radius R. r(φ, θ) as above. The computation (do it once, trust it after) gives |r_φ × r_θ| = R² sin φ. Area = ∫₀^{2π} ∫₀^π R² sin φ dφ dθ = 2πR² × 2 = 4πR². For R = 2: 16π ≈ 50.3. Note sin φ again, same pole-shrinking as Topic 6. A hemisphere (curved part only) has area 2πR²; for R = 2, that is 8π ≈ 25.1. Add the flat disk πR² if the hemisphere is closed.

Worked example. Cone r(u, v) = (u cos v, u sin v, u), 0 ≤ u ≤ 1, 0 ≤ v ≤ 2π. This is the cone z = √(x² + y²) up to height 1. r_u = (cos v, sin v, 1), r_v = (−u sin v, u cos v, 0). Cross product: (−u cos v, −u sin v, u), magnitude u√2. Area = ∫₀^{2π} ∫₀¹ u√2 du dv = 2π × √2/2 = π√2 ≈ 4.44. Check by unrolling: slant height √(1 + 1) = √2, base circumference 2π, lateral area of a cone is π × radius × slant = π × 1 × √2 = π√2. Correct.

Pattern: every area formula here can be checked against a known result or an unrolling. Do that check. Surface area integrals are error-prone in setup; the check is cheap insurance.

Torus note: a torus with tube radius r and centre-circle radius R has area (2πR)(2πr) = 4π²Rr — circumference of the centre circle times circumference of the tube. For R = 3, r = 1: 12π² ≈ 118.4. This is Pappus's centroid theorem in action: area generated by rotating a curve equals arc length times distance travelled by its centroid. Useful for O-rings, tyres, and bent pipe.

> **Misconception:** "If |r_u × r_v| = 0 somewhere, the surface is broken there." Not necessarily. On the sphere parametrisation, sin φ = 0 at the poles, where all θ values meet at one point. The surface is fine; the parametrisation degenerates. Distinguish surface defects from coordinate defects, as with polar coordinates at the origin.

## Summary

A parametric surface r(u, v) maps a parameter region onto a surface. Tangent vectors r_u, r_v give the area element |r_u × r_v| du dv; integrate for surface area. Graphs give √(1 + f_x² + f_y²); cylinders give 2πRh; spheres give 4πR². True area always exceeds shadow area unless flat.

What you can now do: parametrise planes, cylinders, spheres, cones, and graphs; compute r_u × r_v and surface area; check against unrollings and known formulas.

Forward link: vector calculus (math-vector-calculus) integrates flux through surfaces using r_u × r_v as the vector area element — this topic's magnitude becomes a direction there. That completes the sprint: from partial derivatives to surfaces.

## Exercises

1. r(u, v) = (u, v, 2u + 3v) over the unit square. Compute r_u × r_v, its magnitude, and the surface area.
2. Find the lateral surface area of a cylinder radius 3, height 4.
3. Find the surface area of a sphere radius 2.
4. Find the area of the graph z = x over the unit square 0 ≤ x, y ≤ 1.
5. Parametrise the plane x + y + z = 1 as r(u, v). Compute r_u × r_v.
6. Cone r(u, v) = (u cos v, u sin v, u), 0 ≤ u ≤ 1, 0 ≤ v ≤ 2π. Compute its lateral area.
7. A torus has R = 3, r = 1. Compute its surface area using 4π²Rr.
8. Find the curved surface area of a hemisphere radius 2. Then the total area if the flat base is included.

## Solutions

1. r_u = (1, 0, 2), r_v = (0, 1, 3), cross product (−2, −3, 1), magnitude √14 ≈ 3.74, area √14 (unit parameter square).
2. 2πRh = 2π × 3 × 4 = 24π ≈ 75.4.
3. 4πR² = 16π ≈ 50.3.
4. √(1 + 1 + 0) = √2 over area 1: area √2 ≈ 1.41.
5. r(u, v) = (u, v, 1 − u − v). r_u = (1, 0, −1), r_v = (0, 1, −1). Cross product: (0×(−1) − (−1)×1, (−1)×0 − 1×(−1), 1×1 − 0×0) = (1, 1, 1). Magnitude √3. Note (1, 1, 1) is the plane's normal, as expected.
6. |r_u × r_v| = u√2, area = π√2 ≈ 4.44. Steps in the text.
7. 4π² × 3 × 1 = 12π² ≈ 118.4.
8. Curved: 2πR² = 8π ≈ 25.1. With base πR² = 4π: total 12π ≈ 37.7.

## Essay prompts

1. Why does surface area need the factor |r_u × r_v| instead of just integrating du dv over the parameter region? What does the factor measure at each point?
2. What would break if a manufacturer ordered coating paint based on shadow area for curved parts? Where else does the shadow-versus-true-area gap cause systematic underestimates?
3. Explain to a shopkeeper why the label on a cylindrical can, unrolled, is a rectangle, and how that gives the label area from radius and height.
