# Topic 6 — Field from Potential: The Gradient

A contour map contains the slope everywhere, if you know how to read spacing and direction. Likewise V(x, y, z), one scalar function, contains the full vector field E. Differentiation extracts it. This is the practical payoff of the whole sprint: compute the easy scalar by superposition or integration, then differentiate to get the vector that pushes charges.

The operation is the gradient, written ∇V, read "grad V". It packages three partial derivatives into a vector pointing in the direction of fastest increase of V, with magnitude equal to that fastest rate of change. The electric field is its negative: E points in the direction of fastest decrease of V, downhill, as Topic 4's map promised.

## Components: partial derivatives with a minus sign

The field components are

$$ E_x = −∂V/∂x,   E_y = −∂V/∂y,   E_z = −∂V/∂z $$

or in one line, E = −∇V. A **partial derivative** ∂V/∂x means: differentiate V with respect to x while holding y and z constant. Physically, walk a small step in the x direction only, measure ΔV, divide by step length, take the limit, flip the sign. Each component answers: how fast does V change when I move purely in this coordinate direction?

Derivation from Topic 5: for a small displacement dx along x, ΔV = −E_x dx, since only the x-component of E does work along an x-displacement. Rearranged, E_x = −ΔV/dx, and in the limit E_x = −∂V/∂x. The minus sign is inherited from the integral definition; dropping it reverses every field direction.

In one dimension, E_x = −dV/dx: field is minus the slope of the V-versus-x graph. Where V rises steeply with x, E_x is large and negative. Where V has a maximum or minimum, slope zero, E_x = 0. Where V is constant, E = 0, the plateau. Sketching V(x) and reading slopes is a fast qualitative field-finder, used constantly in semiconductor physics where band diagrams are potential-energy landscapes for electrons.

> **Misconception:** "E is proportional to V, so where V is largest, E is largest." E is proportional to the slope of V, not its value. At the top of a hill slope is zero. Inside a charged shell V is maximal and E is zero. Large V with small slope and small V with large slope are both common; the derivative decides.

## Worked patterns

Linear potential: V = 50 − 200x volts, x in metres. E_x = −dV/dx = +200 V/m, uniform, pointing in +x, toward decreasing V. This is the parallel-plate interior written as a function.

Quadratic potential: V = 3x² − 4y² volts. Then E_x = −6x, E_y = +8y. At point (1.0 m, 2.0 m): E_x = −6.0 V/m, E_y = +16 V/m, magnitude √(36 + 256) ≈ 17 V/m. Note E_y positive because V decreases as y increases (the −4y² term), so downhill is +y. Each component is computed independently; that is the gradient's convenience.

Point charge check: V = kQ/r. In radial terms E_r = −dV/dr = −(−kQ/r²) = kQ/r², outward for positive Q. The formula E_r = −dV/dr is the radial version of the gradient for spherically symmetric V. Similarly, for cylindrically symmetric V(r), E_r = −dV/dr: line charge V = −2kλ ln(r/r₀) gives E_r = 2kλ/r, recovering Gauss's law result. Differentiation and integration are inverse operations, and Topics 5 and 6 are the two directions of one road.

Exponential potential: V = 100 exp(−x/0.020) volts near a surface. E_x = −dV/dx = (100/0.020) exp(−x/0.020), so at x = 0, E_x = 5000 V/m. Screening layers in electrolytes and semiconductor depletion regions have such profiles; the field is strongest where V curves most steeply, at the surface.

## Gradient, equipotentials, and steepest descent

The gradient vector ∇V is perpendicular to equipotential surfaces, pointing toward higher V. Therefore E = −∇V is also perpendicular, pointing toward lower V, exactly as Topic 4 proved from work. The gradient formalism and the contour map are the same statement in algebra and geometry. Magnitude |∇V| is the maximum rate of change of V per metre, achieved moving perpendicular to contours; moving at angle θ to the gradient changes V at rate |∇V| cos θ, and moving along a contour changes it not at all.

Finite-difference estimation is the experimental version: measure V at two nearby points, divide ΔV by separation, flip sign, get average E component along that line. A voltmeter with two probes a known distance apart is, in effect, a crude field meter. Atmospheric electric field measurements, fair-weather value about 100 V/m downward, are made by potential-gradient instruments that do essentially this over vertical baselines.

Second derivatives carry information too. The divergence of E, ∇·E, equals ρ/ε₀ by Gauss's law in differential form, so −∇²V = ρ/ε₀, Poisson's equation. Where there is no charge, ∇²V = 0, Laplace's equation, whose solutions have no local maxima or minima in empty space: V cannot peak where no charge sits. That is why a charge cannot be stably trapped by static fields alone, Earnshaw's theorem, and why ion traps need oscillating fields. You do not need to solve Laplace's equation in this sprint; knowing it exists, and that boundary conditions on conductors plus this equation determine V everywhere, is the conceptual summit of electrostatics.

> **Misconception:** "If E = 0 at a point, V must be an extremum in every direction and the point is stable for a charge." E = 0 means slope zero in all directions at that point, but the landscape can be a saddle: maximum along one axis, minimum along another, as at the midpoint of two like charges. A charge there is unstable to sideways displacement. Zero field is equilibrium, not necessarily stable equilibrium.

## Strategy: when to differentiate

Compute V first when sources are many, extended, or symmetric in a way that makes scalar addition easy: rings, disks, rods on their axes, assemblies of point charges. Then differentiate, but mind the domain: V known only on an axis gives only the field component along that axis by differentiation along the axis. The ring on its axis, Topic 7, is the standard example: V(x) on axis differentiates to E_x on axis, and symmetry says other components vanish there. Off-axis fields need V off-axis, which is harder; symmetry must be checked before differentiating, not assumed after.

Conversely, when E is given by Gauss's law, integrate (Topic 5). When V is given as a function, differentiate. When charges are given, superpose V (Topic 3) or E (previous sprint) according to which is asked. Choosing the direction is the skill; the calculus is routine.

## Worked checks

**Check 1 — finite difference.** V falls from 14 V to 10 V over 2.0 cm along +x. Average E_x = −ΔV/Δx = −(10 − 14)/0.020 = +200 V/m. Field points in +x, toward lower V. Sign check built in.

**Check 2 — dipole from potential.** On the dipole axis, V = kp/x² for x much larger than separation. E_x = −dV/dx = 2kp/x³, matching the earlier dipole axis field. One differentiation replaces a two-charge vector subtraction.

**Check 3 — units and scale.** V changes by 1.0 V over 1.0 mm near a charged surface: E ≈ 1000 V/m. Over 1.0 μm: E ≈ 10⁶ V/m, near breakdown. Small distances turn modest voltages into fierce fields; that is why micrometre gaps in MEMS devices actuate with a few volts.

## Calculation exercises

1. V = 50 − 200x volts (x in metres). Find E_x everywhere and the direction a positive charge accelerates.
2. V = 3x² − 4y² volts. Find E at (1.0 m, 2.0 m): components, magnitude, and direction angle from +x axis.
3. V = kQ/r for Q = +2.0 μC. Derive E_r by differentiation and evaluate V and E at r = 0.10 m.
4. V = 100 exp(−x/0.020) volts. Find E_x at x = 0 and at x = 0.020 m.
5. On a contour map, V drops 20 V over 4.0 cm perpendicular to contours. Estimate E. A second region has the same drop over 1.0 cm; estimate E there and state the ratio.
6. V(x) = 10x² − 40x + 30 volts. Find E_x(x), the point where E_x = 0, and whether a positive charge there is in stable equilibrium along x. What about a negative charge?
7. Line charge potential V(r) = −2kλ ln(r/r₀), λ = 20 nC/m, r₀ = 0.10 m. Derive E_r and evaluate at r = 0.050 m. Compare with 2kλ/r.
8. V = 500/(1 + x/0.10) volts for x ≥ 0. Find E_x at x = 0 and x = 0.10 m. Where is the field strongest?

## Essay prompts

1. Explain E = −∇V to someone who knows contour maps but no calculus: what the gradient direction and magnitude mean, why the minus sign, and how equipotential spacing encodes field strength.
2. "Where V is maximum, E is maximum." Refute with two configurations, one from this sprint and one you construct, and state the correct relationship.
3. Laplace's equation says V has no local maxima or minima in charge-free space. Explain why that forbids stable trapping of a charge by static fields alone, and how real ion traps evade the ban.

## Solutions

1. E_x = +200 V/m uniform. Positive charge accelerates in +x, toward lower V.
2. E_x = −6x = −6.0 V/m; E_y = +8y = +16 V/m. Magnitude ≈ 17 V/m. Angle = atan2(16, −6) ≈ 111 degrees from +x.
3. E_r = −dV/dr = kQ/r². At 0.10 m: V = 8.99 × 10⁹ × 2.0 × 10⁻⁶/0.10 ≈ 1.8 × 10⁵ V. E = V/r ≈ 1.8 × 10⁶ N/C outward.
4. E_x = (100/0.020) exp(−x/0.020) = 5000 exp(−x/0.020) V/m. At x = 0: 5000 V/m. At x = 0.020 m: 5000/e ≈ 1840 V/m.
5. E ≈ 20/0.040 = 500 V/m. Second region: 20/0.010 = 2000 V/m, four times stronger.
6. E_x = −20x + 40. Zero at x = 2.0 m. V has a minimum there (second derivative positive), so a positive charge, minimising U = qV, is stable along x; a negative charge maximises V at equilibrium and is unstable along x.
7. E_r = −dV/dr = 2kλ/r. At 0.050 m: 2 × 8.99 × 10⁹ × 20 × 10⁻⁹/0.050 ≈ 7200 V/m outward. Identical to Gauss's law field, as required.
8. E_x = −dV/dx = 5000/(1 + x/0.10)² V/m. At x = 0: 5000 V/m. At x = 0.10 m: 5000/4 = 1250 V/m. Strongest at x = 0, where V slopes steepest, though V itself is also largest there; slope, not value, is the cause.

## Summary

E = −∇V: components are negative partial derivatives of V, field points in the direction of fastest potential decrease, perpendicular to equipotentials, with magnitude given by contour spacing. Differentiate when V is known; integrate when E is known; superpose whichever is scalar-easier. You can now extract fields from potential functions, estimate E from maps and finite differences, and distinguish slope from value. Forward: Topic 7 computes V for continuous charge distributions by integral superposition, then differentiates where symmetry allows.
