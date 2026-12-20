# 5. Contour Integrals and Cauchy's Theorem (Introduction)

Integrate 1/z around the unit circle and the answer is 2πi. Integrate z² around the same circle and the answer is 0. Integrate z² around any closed loop anywhere and the answer is still 0, while 1/z gives 2πi around any loop enclosing the origin once counterclockwise, and 0 around any loop that does not. This is Cauchy's theorem, and it is the pivot of complex analysis: for analytic functions, closed-loop integrals vanish, and all the interesting content is concentrated at singularities. This topic defines contour integrals, computes the basic examples honestly by parametrization, and states Cauchy's theorem with its conditions. Topic 6 cashes it in.

## What a contour integral is

A **contour** is a directed path in the complex plane, parametrized by z(t) for t from a to b. The **contour integral** of f along it is

∫ f(z) dz = ∫ f(z(t)) z′(t) dt,

an ordinary integral over the real parameter t, producing a complex number. This is the definition; everything else is technique for avoiding direct parametrization when possible. Direction matters: traversing the path backward negates the integral. If the path is closed (ends where it starts), we write ∫_C.

The standard parametrization of a circle of radius R centered at z₀, traversed once counterclockwise, is z(t) = z₀ + R e^(it), t from 0 to 2π, with dz = iR e^(it) dt. Note dz is a complex quantity: on the circle it is always tangent to the path, rotated 90° from the radius. That tangency is why 1/z integrates to something nonzero, as the next calculation shows.

## The two calculations that matter

First, f(z) = z² around the unit circle. z = e^(it), dz = i e^(it) dt. Integrand: z² dz = e^(2it) · i e^(it) dt = i e^(3it) dt. Integrate t = 0 to 2π: ∫ i e^(3it) dt = [e^(3it)/3] from 0 to 2π = (1 − 1)/3 = 0, since e^(6πi) = 1. The contributions around the circle cancel completely.

Second, f(z) = 1/z around the unit circle. Integrand: (1/e^(it)) · i e^(it) dt = i dt. The e^(it) factors cancel exactly. Integral: ∫₀^(2π) i dt = 2πi. No cancellation: at every point of the circle, f(z) dz points the same way in the complex sense, because 1/z rotates clockwise exactly as fast as dz rotates counterclockwise. This single number, 2πi, is the seed from which residue calculus grows.

Generalize: around a circle of any radius R centered at the origin, z = R e^(it), dz = iR e^(it) dt, integrand (1/(R e^(it))) · iR e^(it) dt = i dt again. Same answer 2πi, independent of R. Shrink the circle toward the singularity and the integral refuses to shrink — the signature of a pole. Similarly ∫_C zⁿ dz around the unit circle equals 0 for every integer n except n = −1, where it is 2πi. Verify n = −2: integrand e^(−2it) · i e^(it) = i e^(−it), integral over a full period is 0. Only the 1/z term survives. Remember this; Topic 6 is built on it.

> **Misconception:** "A closed-loop integral of a nice function should be zero because you return to the start, like a round trip." That intuition holds for integrals of exact differentials (conservative fields) and, by Cauchy's theorem, for analytic functions — but 1/z around the origin is the standing counterexample. The loop encloses a point where the function fails to be analytic, and the integral detects it. In physics language: circulation around a vortex or a current-carrying wire is nonzero for the same reason. The loop integral measures what is enclosed.

## Cauchy's theorem

**Cauchy's theorem:** if f is analytic at every point inside and on a closed contour C, then ∫_C f(z) dz = 0. Equivalently, the integral between two points is independent of path (within a region where f is analytic), and f has an antiderivative there.

Conditions matter. The function must be analytic throughout the interior, not just on the contour. 1/z is analytic on the unit circle itself but not inside it (the origin), so the theorem does not apply, and indeed the integral is 2πi, not 0. z² is analytic everywhere, so every closed integral vanishes, matching the direct calculation.

A useful corollary is **contour deformation**: you may deform a contour continuously without changing the integral, as long as the deformation does not cross a singularity. So ∫_C (1/z) dz around any loop enclosing the origin once counterclockwise equals 2πi — deform the loop into a small circle and use the computed value. A loop not enclosing the origin can be shrunk to a point without crossing the singularity, giving 0. A loop winding around the origin twice gives 4πi; clockwise gives −2πi. The integer counting net counterclockwise windings is the **winding number**. In general ∫_C dz/z = 2πi × (winding number around 0).

## Cauchy's integral formula

The deeper result: if f is analytic inside and on C, and z₀ is inside C, then

f(z₀) = (1/(2πi)) ∫_C f(z)/(z − z₀) dz.

The values of f inside are completely determined by its values on the boundary. This is the rigidity from Topic 4 made quantitative. It also explains the 1/z integral: with f(z) = 1, the formula says 1 = (1/(2πi)) ∫_C dz/(z − z₀), i.e. the integral is 2πi. Differentiating with respect to z₀ gives formulas for all derivatives: f′(z₀) = (1/(2πi)) ∫_C f(z)/(z − z₀)² dz, and similarly for higher derivatives. An analytic function is automatically infinitely differentiable — nothing like the real line, where once-differentiable need not imply twice.

Worked example. Compute ∫_C e^z/(z − 1) dz around the circle |z| = 2, counterclockwise. Here f(z) = e^z is entire and z₀ = 1 is inside. By the integral formula the integral equals 2πi · e¹ = 2πi e ≈ 17.08i. No parametrization needed. Contrast: ∫_C e^z/(z − 3) dz around |z| = 2. Now the integrand is analytic inside the contour (the pole at z = 3 is outside), so Cauchy's theorem gives 0. Same-looking integrals, opposite answers, decided entirely by whether the singularity is enclosed. Learning to ask "what singularities are inside?" before computing anything is the core skill of this topic.

Another example: ∫_C (z² + 1)/(z − i) dz around |z| = 2. f(z) = z² + 1, z₀ = i inside. Integral = 2πi · (i² + 1) = 2πi · 0 = 0. The zero here is accidental (f(z₀) = 0), not from Cauchy's theorem — the integrand is not analytic inside. Distinguish the reasons; in an exam or a derivation, the reason is the content.

## Path independence and antiderivatives

When f is analytic in a region with no holes (simply connected) and F′ = f there, then ∫ from A to B of f(z) dz = F(B) − F(A), exactly as in real calculus. Example: ∫ from 0 to 1+i of z² dz = [(1+i)³]/3 = (−2 + 2i)/3, along any path. Check plausibility by a specific path: along the real axis 0 to 1 gives 1/3; then vertically z = 1 + iy, y from 0 to 1, dz = i dy, integrand (1 + iy)² i = (1 + 2iy − y²)i = i − 2y − i y². Integrate: i − 1 − i/3 = −1 + 2i/3. Total: 1/3 − 1 + 2i/3 = (−2 + 2i)/3. Matches. But 1/z has no single-valued antiderivative on a region containing a loop around the origin — its would-be antiderivative is log z, multivalued, and going around the loop changes it by 2πi, exactly the contour integral. The failure of path independence and the multivaluedness of the logarithm are the same fact.

## Estimation: bounding contour integrals

Sometimes you need a bound, not a value. The **ML estimate**: |∫ f(z) dz| ≤ M · L, where M is the maximum of |f| on the contour and L is the contour length. Example: on |z| = 2, |e^z| ≤ e² ≈ 7.39 and L = 4π ≈ 12.57, so |∫_C e^z dz| ≤ 92.9 — true but useless, since the actual value is 0 by Cauchy. The estimate earns its keep in Topic 6, where integrals over huge semicircles must be shown to vanish: if |f| decays faster than 1/R on a semicircle of length πR, the ML bound goes to zero as R → ∞. That decay check is the technical heart of evaluating real integrals by residues.

## Exercises

1. Parametrize and compute ∫_C z dz around the unit circle counterclockwise. Then explain the result by Cauchy's theorem.
2. Compute ∫_C dz/(z − 2) around |z| = 1, and around |z| = 3. Justify each.
3. Compute ∫_C cos z/(z − π/2) dz around |z| = 2.
4. Compute ∫ from 0 to i of e^z dz along any path, using an antiderivative. Give rectangular form.
5. A contour winds around the origin twice clockwise. Compute ∫_C dz/z. What is the winding number?
6. Compute ∫_C (3z + 1)/(z + i) dz around |z| = 2.
7. Use the ML estimate to bound |∫ f(z) dz| where f(z) = 1/(z² + 4) on the semicircle |z| = R, R > 2, upper half-plane. Show the bound → 0 as R → ∞.
8. Explain why ∫_C z* dz around the unit circle is not covered by Cauchy's theorem, and compute it by parametrization. (On the circle, z* = 1/z.)

## Solutions

1. z = e^(it), dz = i e^(it) dt, integrand i e^(2it) dt, integral over full period = 0. Cauchy: z is entire, so closed integral is 0.
2. |z| = 1: pole at z = 2 is outside; integrand analytic inside, integral 0. |z| = 3: pole inside; by integral formula with f = 1, integral = 2πi.
3. f(z) = cos z, z₀ = π/2 ≈ 1.57 inside |z| = 2. Integral = 2πi cos(π/2) = 0.
4. Antiderivative e^z. e^i − e⁰ = (cos 1 + i sin 1) − 1 ≈ (0.540 − 1) + 0.841i = −0.460 + 0.841i.
5. Winding number −2. Integral = 2πi · (−2) = −4πi.
6. f(z) = 3z + 1, z₀ = −i inside. f(−i) = 1 − 3i. Integral = 2πi(1 − 3i) = 6π + 2πi ≈ 18.85 + 6.28i.
7. On |z| = R, |z² + 4| ≥ R² − 4, so M ≤ 1/(R² − 4). Length L = πR. Bound πR/(R² − 4) → 0 as R → ∞. This is exactly the decay needed in Topic 6.
8. z* is nowhere analytic (Topic 4), so Cauchy's theorem does not apply. On |z| = 1, z* = 1/z, so the integral equals ∫_C dz/z = 2πi. Directly: z* = e^(−it), dz = i e^(it) dt, integrand i dt, integral 2πi.

## Essay prompts

1. Cauchy's theorem says analytic functions have zero circulation around any loop not enclosing singularities. Connect this to a physical circulation — fluid vortex, magnetic field around a wire, electric field in electrostatics. Where does the analogy hold exactly and where does it break?
2. The integral formula determines interior values from boundary values. Why does nothing like this hold for general real functions of two variables? What property of analyticity is doing the work?
3. "The integral detects what is enclosed." Explain how a loop integral can measure a property of a point the path never touches, and why that is useful rather than spooky.

## Summary

Contour integrals are defined by parametrization: ∫ f(z(t)) z′(t) dt. ∫_C dz/z = 2πi around the origin once counterclockwise; ∫_C zⁿ dz = 0 for other integers n. Cauchy's theorem: analytic inside and on a closed contour implies integral zero. Cauchy's integral formula: f(z₀) = (1/2πi) ∫_C f(z)/(z − z₀) dz.

**What you can now do:** parametrize circles; compute basic contour integrals; decide integrals by locating singularities relative to the contour; apply the integral formula; bound integrals with ML estimates.

**Forward link:** Topic 6 names the coefficient that produces the 2πi — the residue — and uses it to evaluate real integrals that resist real methods.
