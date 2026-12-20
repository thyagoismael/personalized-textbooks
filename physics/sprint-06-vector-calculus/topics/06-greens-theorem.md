# 6. Green's theorem

Here is a small miracle with large consequences. Walk around the boundary of a region in the plane, accumulating F · dr as in Topic 4. Separately, add up the curl of F at every interior point, as in Topic 3. The two totals are equal. The boundary knows what the interior is doing, and the interior determines the boundary. Green's theorem is the two-dimensional case of this principle. Stokes' theorem (Topic 7) and the divergence theorem (Topic 8) are the same principle in three dimensions. If you understand why Green's theorem is true, the other two are notation.

## 6.1 Statement

Let C be a closed curve in the plane, traversed counterclockwise, bounding a region D. Let F = (P, Q). Then

$$ ∫_C P(x, y) dx + Q(x, y) dy = ∫∫_D (∂Q/∂x − ∂P/∂y) dA $$

The left side is circulation around the boundary. The right side is the integral over the region of the z-component of curl, which Topic 3 defined as circulation per unit area. So the theorem says: total circulation around the edge equals the sum of the microscopic circulations inside. Counterclockwise is the positive orientation: the region stays on your left as you walk. Walk clockwise and the left side changes sign while the right side does not; the theorem then needs a minus sign. Orientation errors are the main way this theorem is misused, so state the direction every time.

Why is it true? Chop D into tiny rectangles. For each rectangle, circulation around its edge is approximately (∂Q/∂x − ∂P/∂y) × area, by Topic 3's derivation. Now add the circulations of all rectangles. Every interior edge is shared by two rectangles and is traversed in opposite directions by them, so those contributions cancel exactly. Only the outer boundary survives. The sum of microscopic circulations equals the boundary circulation. That cancellation argument is the whole proof idea, and it recurs in Topics 7 and 8: interior contributions cancel, boundary remains. Conservation laws in physics are this argument applied to mass, charge, and energy.

## 6.2 Worked examples

Worked example 1. F = (−y, x), C the unit circle counterclockwise. Topic 4 computed circulation directly: 2π. By Green: ∂Q/∂x − ∂P/∂y = 1 − (−1) = 2, constant. Integral over the unit disk: 2 × area = 2π. Agreement. The theorem turns a parametrization exercise into an area computation.

Worked example 2. P = xy, Q = x², C the boundary of the unit square [0, 1] × [0, 1], counterclockwise. Integrand: ∂Q/∂x − ∂P/∂y = 2x − x = x. Integral over the square: ∫₀¹∫₀¹ x dx dy = 1/2. So circulation is 1/2. Check by direct computation, quickly. Bottom edge y = 0, x 0 to 1: P dx term is xy dx = 0, dy = 0. Right edge x = 1, y 0 to 1: dx = 0, Q dy = 1 dy, integral 1. Top edge y = 1, x 1 to 0: P dx = x dx, integral from 1 to 0 is −1/2. Left edge x = 0: Q = 0. Total: 0 + 1 − 1/2 + 0 = 1/2. The direct route took four integrals; Green took one. Choose accordingly, and use the direct route as a check when the stakes justify it.

Worked example 3, area from a boundary walk. Choose P = −y/2, Q = x/2. Then ∂Q/∂x − ∂P/∂y = 1/2 − (−1/2) = 1. Green's theorem gives

$$ Area(D) = (1/2) ∫_C (x dy − y dx) $$

Area from boundary data alone. This is how a planimeter works, how surveying software computes parcel areas from GPS boundary points, and how a CNC controller knows the area of a cut profile. For an ellipse x = a cos t, y = b sin t: x dy − y dx = (ab cos²t + ab sin²t) dt = ab dt. Integral 0 to 2π is 2πab, half is πab. The ellipse area formula, derived in two lines. Check with a = b = R: πR², the circle. Correct.

> **Misconception:** "Green's theorem computes circulation, so it is only about rotation." The area formula shows otherwise: with the right choice of P and Q, the same theorem computes area, and other choices compute moments of inertia, centroids, and fluid forces. The theorem is a conversion tool between boundary integrals and region integrals. Which side is easier depends on the problem; the skill is choosing.

## 6.3 The flux form

There is a second form, measuring outflow across the boundary instead of circulation along it. For F = (P, Q) and C counterclockwise with outward normal n:

$$ ∫_C F·n ds = ∫∫_D (∂P/∂x + ∂Q/∂y) dA = ∫∫_D ∇·F dA $$

Net outflow across the boundary equals total divergence inside: sources inside are exactly what flows out. This is the divergence theorem in two dimensions, and Topic 8 is its three-dimensional version. The two forms are the same theorem rotated 90 degrees: circulation of F equals flux of the rotated field, and curl becomes divergence. You do not need to memorize both as separate facts; you need to recognize which question is being asked, along or across.

Worked example. F = (x, y), C unit circle. Flux form: divergence is 2, area is π, flux out is 2π. Direct: on the circle F · n = 1, circumference 2π, flux 2π. Agreement. Compare with Worked example 1: same circle, rotation field gave circulation 2π, radial field gives flux 2π. The symmetry is the rotation remark above, made concrete.

## 6.4 Holes and orientation

If D has a hole — an annulus, a plate with a drilled hole — the boundary has two components. The theorem still holds: outer boundary counterclockwise, inner boundary clockwise, so that the region is always on your left as you walk. The inner boundary contribution is not optional. Forgetting it is equivalent to pretending the hole is filled with material, which changes the answer by exactly the integral over the hole.

This resolves Topic 3's caveat. The field F = (−y, x)/(x² + y²) has zero curl everywhere except the origin. Apply Green to an annulus between radii 1 and 2: curl integral over the annulus is zero, so circulation around the outer circle minus circulation around the inner circle (both counterclockwise) is zero; they are equal. Direct computation gives 2π for each. The circulation does not shrink with the loop because the singularity at the origin is inside every loop. Zero curl in the region, nonzero circulation around the hole: no contradiction, because the region where curl is defined and zero does not include the origin, and the loop cannot shrink past it. Holes matter. That sentence will reappear in electromagnetism as the reason a current-carrying wire has a magnetic field circling it.

> **Misconception:** "If curl is zero, circulation around any loop is zero." False when the loop encloses a hole or singularity where the field is undefined or curl is not zero. The correct statement needs the whole interior, including everything the loop encloses, to be a region where the field is smooth with zero curl. Check what your loop encloses before concluding.

## Summary

Green's theorem: circulation around a counterclockwise boundary equals the integral of (∂Q/∂x − ∂P/∂y) over the enclosed region. Interior edges cancel; only the boundary survives. The flux form equates outflow across the boundary with total divergence inside. Area equals (1/2)∫ (x dy − y dx). Holes require inner boundaries traversed clockwise.

**What you can now do:** convert boundary integrals to region integrals and back, compute area from a boundary parametrization, apply the flux form, and handle regions with holes with correct orientations.

**Used later in:** Topic 7 (Stokes generalizes Green to curved surfaces), Topic 8 (divergence theorem), surveying and CNC area computation, and fluid circulation and lift.

## Exercises

1. Use Green to compute ∫ (−y dx + x dy) around a circle of radius 3, counterclockwise.
2. P = 0, Q = x². Compute circulation around the rectangle [0, 2] × [0, 1], counterclockwise, using Green.
3. P = y², Q = 0. Compute circulation around the unit square [0, 1] × [0, 1], counterclockwise, using Green. Then check the sign by thinking about which edges contribute.
4. Use the area formula to find the area enclosed by x = 3 cos t, y = 2 sin t.
5. Use the flux form: F = (2x, 3y), C boundary of unit square [0, 1] × [0, 1]. Find net outflow.
6. F = (x, y). Find flux out of a circle of radius 5 using the flux form, then directly.
7. Circulation of F = (−y, x)/(x² + y²) around a circle of radius 10, counterclockwise. Justify without parametrizing from scratch. (Use Section 6.4.)
8. A region D has area 7. For F = (−3y, 3x), find circulation around its counterclockwise boundary.

## Solutions

1. Integrand ∂Q/∂x − ∂P/∂y = 2. Area = 9π. Circulation = **18π ≈ 56.5**. Matches Topic 4, Exercise 3, by a shorter route.
2. Integrand = 2x − 0 = 2x. Integral over rectangle: ∫₀¹∫₀² 2x dx dy = [x²]₀² × 1 = **4**.
3. Integrand = 0 − 2y = −2y. Integral over unit square: ∫₀¹∫₀¹ −2y dy dx = **−1**. Sign check: P = y² pushes in +x, stronger at the top edge. Top edge is traversed right-to-left (counterclockwise), so the strong push opposes travel: negative contribution dominates. Correct.
4. Ellipse with a = 3, b = 2: area = πab = **6π ≈ 18.8**.
5. Divergence = 2 + 3 = 5, area 1, outflow = **5**.
6. Flux form: divergence 2, area 25π, flux = **50π ≈ 157**. Direct: F · n = 5 on the circle, circumference 10π, flux = 50π. Agreement.
7. **2π**, the same as for radius 1. By Green on the annulus between the two circles, where curl is zero, the circulations are equal. Radius does not matter; enclosing the origin does.
8. Integrand = 3 − (−3) = 6. Circulation = 6 × area = 6 × 7 = **42**. Shape of D is irrelevant, only its area, because the integrand is constant.

## Essay prompts

1. Why do interior edges cancel in the proof of Green's theorem, and why is that cancellation the same idea as conservation of mass in a network of pipes?
2. Explain to a shopkeeper how walking around his plot of land with a measuring device could determine its area without ever stepping inside. What must the device accumulate as he walks?
3. What would break if circulation around a loop enclosing a hole had to vanish whenever curl vanishes in the material? Consider the magnetic field around a current-carrying wire.
