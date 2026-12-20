# 5. Surface integrals and flux

Rain falls on a roof. How much water crosses the roof surface per second? It depends on the rainfall rate, the roof area, and the tilt: a flat roof catches everything, a steep roof catches less per square metre because the rain slides along it rather than through the horizontal projection. Flux is the general version of this question. Given a field — velocity, heat flow, electric field — and a surface, flux measures how much of the field passes through the surface, counting direction. Topic 4 accumulated along a curve. This topic accumulates across a surface. Topic 8 then connects flux through a closed surface to divergence inside it, which is where the power is.

## 5.1 Flux through a flat surface

Start flat. A constant field F crosses a flat surface of area A with unit normal vector n (a vector of length 1, perpendicular to the surface, pointing to the side you call positive). Only the component of F along n crosses; the tangential component slides along. Flux is

$$ Φ = (F·n) A $$

Worked example. Rain falls vertically at velocity v = (0, 0, −0.01) m/s in volume terms: think of it as 0.01 m of water depth per second, an extreme downpour. A flat roof of area 50 m² has upward normal n = (0, 0, 1). Flux = v · n × A = −0.01 × 50 = −0.5 m³/s. The negative sign says flow is opposite to the chosen normal: water enters through the top. Magnitude 0.5 m³/s is 500 litres per second, which matches 10 mm/s over 50 m²: 0.01 × 50 = 0.5. Units check: (m/s)(m²) = m³/s, a volume flow rate. Correct.

Tilt the roof 60° from horizontal. The normal tilts 60° from vertical, so v · n = −0.01 × cos 60° = −0.005, and flux magnitude halves for the same roof area. But a tilted roof covering the same house has more area: area grows by 1/cos 60° = 2. The two effects cancel, and total rain caught depends only on the horizontal footprint. This cancellation is general and deep: flux of a constant field through any surface depends only on the projected area. Remember it when surfaces get complicated; often the complication cancels.

> **Misconception:** "Flux is field strength times area." Only when the field is perpendicular to the surface everywhere. The dot product with the normal is not decoration. A strong field parallel to a surface contributes zero flux, exactly as a strong force perpendicular to a displacement does zero work. Flux and work are the same idea in different dimensions: dot product first, accumulate second.

## 5.2 Flux through a curved surface

For a curved surface, or a varying field, chop the surface into small patches. On each patch, F and n are nearly constant, contributing (F · n) ΔS. Sum and take the limit:

$$ Φ = ∫∫_S F·n dS $$

To compute, parametrize the surface as r(u, v), as in Calculus III. The patch area vector is (r_u × r_v) du dv: its magnitude is the patch area, its direction is the normal, with orientation fixed by the order of u and v. The flux becomes

$$ Φ = ∫∫ F(r(u, v))·(r_u × r_v) du dv $$

over the parameter region. Three steps, parallel to line integrals: parametrize, substitute, dot and integrate. The new hazard is orientation. Swapping u and v flips the sign. For a closed surface, the convention is outward normal, always. For an open surface, the problem must state which side is positive, and Topic 7 ties that choice to the direction around the boundary curve.

Worked example. Flux of F = (x, y, z) outward through a sphere of radius R centred at the origin. On the sphere, n = r/R and F = r, so F · n = R, constant. Flux = R × (surface area 4πR²) = 4πR³. For R = 2: flux = 32π ≈ 100.5. Check by Topic 2: divergence of F is 3, volume of the ball is (4/3)πR³ = 32π/3, product is 32π. The two computations agree; Topic 8 proves they always do. Note the scaling: flux grows as R³ here because the field itself grows with R. For a constant-magnitude radial field, flux would grow as R², tracking area alone.

Worked example. Flux of F = (x, y, 0) outward through the curved side of a cylinder of radius 2, height 3, axis along z. On the side, n is horizontal radial, and F · n = 2 (the radial distance). Side area = 2πRh = 2π × 2 × 3 = 12π. Flux = 2 × 12π = 24π ≈ 75.4. The top and bottom caps contribute zero: there n is vertical and F is horizontal. A complete closed-surface flux must account for every piece, including the pieces that contribute zero; saying so explicitly is part of a correct solution.

## 5.3 Scalar surface integrals and graph surfaces

Accumulating a scalar over a surface — mass of a sheet with varying density, total solar power on a panel with varying irradiance — uses

$$ ∫∫_S f(x, y, z) dS = ∫∫ f(r(u, v)) |r_u × r_v| du dv $$

No normal, no orientation, no sign ambiguity. For a surface given as a graph z = g(x, y) over a region in the xy-plane, Calculus III gives dS = √(1 + (∂g/∂x)² + (∂g/∂y)²) dx dy, and the upward flux of F = (P, Q, R) is ∫∫ (−P ∂g/∂x − Q ∂g/∂y + R) dx dy. The square-root factor is the tilt correction: a sloped patch has more area than its shadow. For a plane z = ax + by, the factor is the constant √(1 + a² + b²). A roof with slope a = 1 (45°) has √2 ≈ 1.41 times the area of its footprint. Material estimates that ignore this under-order by 41%; builders know it in their bones, and now you know it as a formula.

Worked example. Mass of a hemispherical shell of radius 1 with constant density 3 kg/m². Area of hemisphere = 2πR² = 2π. Mass = 3 × 2π = 6π ≈ 18.8 kg. Trivial once area is known; the integral earns its keep when density varies, but the constant case is the check every varying case must reduce to.

> **Misconception:** "Orientation is a bookkeeping detail; flux magnitude is what matters." Sign is physical. Negative flux through a closed surface means net inflow: the enclosed region is accumulating whatever the field carries, or contains a sink. In a heat balance or a charge balance, flipping a sign turns a source into a sink and the engineering conclusion inverts. State the normal direction in every flux answer.

## 5.4 What flux is for

Flux is the language of conservation across boundaries. Mass flux through a pipe cross-section is the flow rate. Heat flux through a wall, in watts, sizes insulation and air conditioning. Electric flux through a closed surface measures enclosed charge (Gauss's law). Magnetic flux through a coil, and its rate of change, gives induced voltage (Faraday's law). In each case the pattern is identical: a field, a surface, a dot product with the normal, an integral. Learn the pattern once, here, and four later subjects become vocabulary rather than new mathematics.

A numerical feel for heat: a wall of area 20 m², heat flux density 5 W/m² (a decent insulated wall with a 10-degree difference), loses 100 W, about one old incandescent bulb. An uninsulated wall at 30 W/m² loses 600 W through the same area. The flux integral is where such numbers come from when temperature, and hence flux density, varies over the wall.

## Summary

Flux through a surface is ∫∫ F · n dS: normal component only, accumulated over area, with sign set by the chosen normal (outward for closed surfaces). Parametrization turns it into a double integral with r_u × r_v as the area vector. Scalar surface integrals ∫∫ f(x, y, z) dS accumulate density-like quantities without orientation. For graphs, dS carries the tilt factor √(1 + g_x² + g_y²).

**What you can now do:** compute flux for flat, spherical, and cylindrical surfaces, handle orientation and sign deliberately, compute scalar surface integrals in constant cases, and apply the tilt correction to sloped surfaces.

**Used later in:** Topic 8 (divergence theorem), heat transfer, electromagnetism (Gauss and Faraday), and fluid flow through control surfaces.

## Exercises

1. Constant field F = (2, 0, 3) crosses a flat surface of area 4 m² with normal n = (0, 0, 1). Find flux. Repeat with n = (1, 0, 0).
2. Wind v = (6, 0, 0) m/s blows through a window 1.5 m wide, 1.2 m high, facing the wind. Volume flow rate through the window? If the window is turned 60° away from facing the wind, what is the flow?
3. Flux of F = (0, 0, 5) upward through a disk of radius 2 in the plane z = 0. Then downward.
4. Flux of F = 2r outward through a sphere of radius 1. (r is the position vector.)
5. Flux of F = (x, y, z) outward through a sphere of radius 3, using F · n and area.
6. A roof is the graph z = 0.5x over a 10 m by 8 m footprint. Find its actual area.
7. Mass of a flat plate of area 2 m² with density varying so that average density is 7 kg/m². Then state the integral you would write if density were ρ(x, y) = 3 + x over the unit square.
8. Flux of F = (1, 2, 3) outward through a closed box. Without computing face by face, state the answer and justify it. (Hint: opposite faces.)

## Solutions

1. With n = (0, 0, 1): F · n = 3, flux = 3 × 4 = **12**. With n = (1, 0, 0): F · n = 2, flux = **8**. The y-component of F, here zero, would contribute to neither.
2. Area = 1.8 m², flow = 6 × 1.8 = **10.8 m³/s**. Turned 60°: normal component is 6 cos 60° = 3 m/s, flow = 3 × 1.8 = **5.4 m³/s**. Halved, as cos 60° = 0.5.
3. F · n = 5 upward, disk area 4π, flux = **20π ≈ 62.8**. Downward normal flips the sign: **−20π**. Same field, same disk, opposite convention.
4. On the sphere R = 1, F · n = 2, area 4π, flux = **8π ≈ 25.1**.
5. F · n = R = 3, area 4π × 9 = 36π, flux = **108π ≈ 339**. Check scaling: 4πR³ = 4π × 27 = 108π. Correct.
6. Tilt factor √(1 + 0.25) = √1.25 ≈ 1.118. Footprint 80 m², roof area ≈ **89.4 m²**. Ordering 80 m² of tile would leave the job short.
7. Mass = 7 × 2 = **14 kg**. For the varying case: ∫₀¹∫₀¹ (3 + x) dx dy = ∫₀¹ (3.5) dy = **3.5 kg**, since ∫₀¹ (3 + x) dx = 3.5. Average density 3.5 over area 1, consistent.
8. Flux = **0**. On opposite faces the outward normals are opposite while F is the same, so contributions cancel in pairs. Constant field, closed surface, zero net flux: nothing is created inside. Topic 8 generalizes this: divergence of a constant field is zero.

## Essay prompts

1. Why does only the normal component of a field contribute to flux? Answer physically, with rain on a roof, and then state the parallel fact for work along a path.
2. Explain to a shopkeeper why a steep roof and a flat roof over the same shop catch the same total rain, but the steep roof needs more tiles. Where does the extra tile area go, geometrically?
3. What would break if flux through a closed surface could be nonzero for a constant field? Trace the consequence for a sealed tank with steady flow through it.
