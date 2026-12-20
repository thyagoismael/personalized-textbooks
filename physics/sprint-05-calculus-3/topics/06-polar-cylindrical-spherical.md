# 6. Polar, cylindrical and spherical coordinates

A circular tank, a round pipe, a spherical pressure vessel. Describe them in Cartesian coordinates and the limits are square roots everywhere: y from −√(R² − x²) to +√(R² − x²). Describe them in coordinates that match their symmetry and the limits become constants. Choosing coordinates is not decoration. It is the difference between an integral you can do and one you cannot.

This topic covers polar coordinates in the plane, then cylindrical and spherical coordinates in space, with the area and volume elements that make integrals work. The recurring theme: when you change coordinates, small rectangles become small wedges, and their area picks up a factor — the Jacobian.

## 6.1 Polar coordinates

A point in the plane is described by **polar coordinates** (r, θ): r is distance from the origin, θ is angle from the positive x-axis. Conversion:

x = r cos θ, y = r sin θ, r² = x² + y², tan θ = y/x (with quadrant care).

Worked example. r = 2, θ = π/3: x = 2 × 1/2 = 1, y = 2 × (√3/2) = √3 ≈ 1.73. Check: x² + y² = 1 + 3 = 4 = r². Correct. Reverse: point (0, −3) has r = 3, θ = −π/2 (or 3π/2). Point (−1, 1) has r = √2, θ = 3π/4. The arctangent alone gives −π/4 for (−1, 1); quadrant correction is mandatory. Always ask which quadrant the point is in.

Circles become r = constant. Rays from the origin become θ = constant. A disk of radius R is 0 ≤ r ≤ R, 0 ≤ θ ≤ 2π: constant limits. That is the payoff.

## 6.2 Area element in polar coordinates: dA = r dr dθ

A small polar rectangle, bounded by r to r + dr and θ to θ + dθ, is not a rectangle with sides dr and dθ. Its radial side has length dr. Its angular side is an arc of length r dθ. So its area is approximately dr × r dθ:

dA = r dr dθ.

The factor r is essential. Near the origin, wedges are thin and area is small; far out, the same dθ sweeps more area. Forgetting r is the classic error, and it is detectable: without r, the area of a disk would come out as ∫₀^{2π} ∫₀ᴿ dr dθ = 2πR, which has units of length, not area. Units catch it.

Worked example. Area of disk radius R: ∫₀^{2π} ∫₀ᴿ r dr dθ = ∫₀^{2π} (R²/2) dθ = πR². Correct, and a good check that dA = r dr dθ is right.

Worked example. ∫∫ over the unit disk of (x² + y²) dA. In polar, x² + y² = r², dA = r dr dθ, so integrand becomes r³. Integral = ∫₀^{2π} ∫₀¹ r³ dr dθ = 2π × 1/4 = π/2. In Cartesian this integral is miserable. In polar it is two lines. Coordinate choice is a computational strategy.

Worked example. ∫∫ over disk radius 1 of e^(−(x²+y²)) dA = ∫₀^{2π} ∫₀¹ e^(−r²) r dr dθ. Inner: let u = r², du = 2r dr, ∫₀¹ e^(−r²) r dr = (1/2)(1 − e⁻¹). Total = π(1 − e⁻¹) ≈ π × 0.632 ≈ 1.99. Check bounds: integrand between e⁻¹ ≈ 0.37 and 1, area π ≈ 3.14, so total between 1.16 and 3.14. 1.99 is inside. Plausible. This integral, extended to the whole plane, gives π and is the heart of the Gaussian integral in probability and physics.

> **Misconception:** "dA = dr dθ, by analogy with dx dy." Analogy fails because θ is an angle, not a length. The arc length r dθ carries the length unit. Every coordinate change has such a factor, called the Jacobian determinant. In polar it is r. You must include it, every time.

## 6.3 Cylindrical coordinates

**Cylindrical coordinates** (r, θ, z) are polar coordinates in the xy-plane plus height z:

x = r cos θ, y = r sin θ, z = z. Volume element: dV = r dr dθ dz.

Use them for cylinders, pipes, tanks, rotating machinery — anything with a symmetry axis. A solid cylinder radius R, height h: 0 ≤ r ≤ R, 0 ≤ θ ≤ 2π, 0 ≤ z ≤ h. Volume = ∫₀^h ∫₀^{2π} ∫₀ᴿ r dr dθ dz = h × 2π × R²/2 = πR²h. Correct.

Worked example. Mass of a cylinder radius 2, height 5, density ρ = r (denser outward, like a flywheel rim). M = ∫₀⁵ ∫₀^{2π} ∫₀² r·(r dr dθ dz) — note density r times Jacobian r gives r². Inner ∫₀² r² dr = 8/3. M = 5 × 2π × 8/3 = 80π/3 ≈ 83.8 (units: density units × volume). Compare uniform density equal to average... skip; instead check scaling: doubling height doubles mass; the formula is linear in h. Good.

## 6.4 Spherical coordinates

**Spherical coordinates** (ρ, φ, θ): ρ is distance from the origin; φ is angle from the positive z-axis (0 at north pole, π at south pole); θ is the usual azimuth in the xy-plane. Conversion:

x = ρ sin φ cos θ, y = ρ sin φ sin θ, z = ρ cos φ.
Volume element: dV = ρ² sin φ dρ dφ dθ.

Note the convention: φ from the z-axis. Some fields (geography, some physics texts) measure from the xy-plane instead. Always check which convention a source uses before copying formulas. Here φ ∈ [0, π], θ ∈ [0, 2π].

Worked example. ρ = 2, φ = π/3, θ = π/2: x = 2 × (√3/2) × 0 = 0. y = 2 × (√3/2) × 1 = √3. z = 2 × 1/2 = 1. Check: x² + y² + z² = 0 + 3 + 1 = 4 = ρ². Correct.

Worked example. Volume of sphere radius R: ∫₀^{2π} ∫₀^π ∫₀ᴿ ρ² sin φ dρ dφ dθ = (2π)(∫₀^π sin φ dφ)(R³/3) = (2π)(2)(R³/3) = (4/3)πR³. Correct. The sin φ factor accounts for latitude circles shrinking near the poles: near φ = 0, a step dθ sweeps almost no distance. Same Jacobian logic as polar r, one level up.

> **Misconception:** "φ and θ are interchangeable labels." They are not: φ runs 0 to π from the pole, θ runs 0 to 2π around. Swapping their ranges in an integral gives wrong volumes that may still look reasonable. The sphere-volume check above is how you catch it: if your setup does not reproduce (4/3)πR³, the setup is wrong.

Choosing coordinates, summary:

| Symmetry | Coordinates | Element |
|---|---|---|
| Circles/disks in plane | polar (r, θ) | dA = r dr dθ |
| Axis (cylinder, pipe) | cylindrical (r, θ, z) | dV = r dr dθ dz |
| Point centre (sphere) | spherical (ρ, φ, θ) | dV = ρ² sin φ dρ dφ dθ |
| Boxes/planes | Cartesian | dV = dx dy dz |

Match coordinates to the symmetry of both region and integrand. A spherical region with an integrand depending on z alone might prefer cylindrical. Think before integrating.

## Summary

Polar coordinates describe points by distance and angle; dA = r dr dθ, the r coming from arc length. Cylindrical adds z for axial symmetry, dV = r dr dθ dz. Spherical uses ρ, φ from the z-axis, and θ, with dV = ρ² sin φ dρ dφ dθ. Correct setups reproduce πR², πR²h, and (4/3)πR³.

What you can now do: convert between coordinate systems with quadrant care, set up integrals over disks, cylinders, and spheres with correct Jacobian factors, and choose coordinates by symmetry.

Forward link: vector calculus (math-vector-calculus) expresses gradient, divergence, and curl in these coordinates; physics uses spherical coordinates for atoms, planets, and antennas.

## Exercises

1. Convert r = 2, θ = π/3 to Cartesian. Check r² = x² + y².
2. Convert (0, −3) and (−1, 1) to polar coordinates with θ in [0, 2π).
3. Compute the area of a disk of radius 3 using a polar double integral.
4. Compute ∫∫ (x² + y²) dA over the unit disk.
5. Compute the volume of a cylinder radius 2, height 5, using cylindrical coordinates.
6. Compute the volume of a sphere radius 3 using spherical coordinates.
7. Compute ∫∫ e^(−(x²+y²)) dA over the unit disk.
8. Convert ρ = 2, φ = π/3, θ = π/2 to Cartesian and verify ρ² = x² + y² + z².

## Solutions

1. x = 1, y = √3. 1 + 3 = 4 = 2². Correct.
2. (0, −3): r = 3, θ = 3π/2. (−1, 1): r = √2, θ = 3π/4 (second quadrant; arctangent alone would mislead).
3. ∫₀^{2π} ∫₀³ r dr dθ = 2π × 9/2 = 9π ≈ 28.3.
4. Integrand r², element r dr dθ: ∫₀^{2π} ∫₀¹ r³ dr dθ = π/2 ≈ 1.57.
5. ∫₀⁵ ∫₀^{2π} ∫₀² r dr dθ dz = 5 × 2π × 2 = 20π ≈ 62.8. Matches πR²h = π × 4 × 5.
6. (4/3)π × 27 = 36π ≈ 113.1, via the setup in the text.
7. π(1 − e⁻¹) ≈ 1.99. Steps in the text.
8. (0, √3, 1); 0 + 3 + 1 = 4 = ρ². Correct.

## Essay prompts

1. Why does dA = r dr dθ contain the factor r? Explain with wedge geometry and with units, and say what goes wrong without it.
2. What would break if you used Cartesian coordinates for every problem on principle? Where does the cost appear — setup, computation, or error rate?
3. Explain to a shopkeeper why describing a round water tank by radius and angle is easier than by east-north coordinates, using the tank's own symmetry.
