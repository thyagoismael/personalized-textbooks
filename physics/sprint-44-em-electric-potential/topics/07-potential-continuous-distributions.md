# Topic 7 — Potential of Continuous Distributions

A charged ring, disk, rod, or sphere is not a point charge, but it is a crowd of tiny charges, each contributing k dq/r to the potential at a field point. Because potential is a scalar, the total is one integral with no components to resolve. This is the easiest integral in electrostatics, and often the only feasible route: the field integral for the same geometry may need vector decomposition, while the potential integral needs only distances.

The method is always the same. Slice the distribution into elements dq small enough to treat as points. Write the distance from a typical element to the field point. If symmetry makes that distance the same for many elements, exploit it. Integrate over the distribution with dq expressed through density: λ dl for a line, σ dA for a surface, ρ dV for a volume. Then check limits: far away, any finite distribution must approach V = kQ_total/r; at special points, symmetry results must match.

$$ V(P) = ∫ k dq / r $$

where r is the distance from element dq to point P, and V = 0 at infinity for finite distributions.

## Ring on its axis: constant distance

Ring radius R, total charge Q uniform. Field point on the axis at distance x from centre. Every element dq is the same distance √(R² + x²) from P, by symmetry. The integral is trivial:

$$ V(x) = kQ/√(R² + x²) $$

At the centre, V = kQ/R, nonzero even though E = 0 there: plateau again. Far away, x much larger than R, V ≈ kQ/x, the point-charge limit. Differentiate along the axis to recover the axial field: E_x = −dV/dx = kQx/(R² + x²)^(3/2), matching the previous sprint's ring field. One scalar integral plus one derivative replaces the vector integral.

Numbers: Q = +30 nC, R = 4.0 cm, x = 3.0 cm. Distance factor √(0.04² + 0.03²) = 0.050 m. V = 8.99 × 10⁹ × 30 × 10⁻⁹/0.050 ≈ 5.4 × 10³ V. At the centre V = kQ/R ≈ 6.7 × 10³ V. Potential varies gently along the axis near the centre while E grows from zero; slope, not value, is E.

## Disk on its axis: rings stacked

Disk radius R, uniform surface density σ, field point on axis at x. Build the disk from rings of radius r, width dr, charge dq = σ(2πr dr). Each ring contributes k dq/√(r² + x²). Integrate r from 0 to R:

$$ V(x) = (σ/(2ε₀)) ( √(R² + x²) − |x| ) $$

using k = 1/(4πε₀). At the centre of the disk face, x = 0: V = σR/(2ε₀). Far away, expand the square root: V ≈ (σ/(2ε₀))(R²/(2x)) = k(σπR²)/x = kQ/x. Correct limit. Near a large disk, x much smaller than R: V ≈ (σ/(2ε₀))(R − x), varying linearly with slope σ/(2ε₀), so E = σ/(2ε₀), the infinite-sheet field. The disk formula contains sheet and point-charge behaviour as limits; checking both is how you know the algebra is right.

Example: σ = +3.0 μC/m², R = 0.15 m, x = 0.015 m. σ/(2ε₀) ≈ 1.69 × 10⁵ V/m. √(R² + x²) − x = 0.1507 − 0.015 = 0.1357 m. V ≈ 2.3 × 10⁴ V. Differentiate if E is wanted; at this x/R ratio the field is about 90% of the infinite-sheet value, as computed in the previous sprint.

> **Misconception:** "Potential integrals need the same component-chasing as field integrals." No. dq/r is a scalar; there is nothing to resolve. The difficulty, when it comes, is geometry: expressing r and dq in one variable. Symmetry points, axes and centres, are chosen to make r simple.

## Rod: finite line, logarithmic potential

Rod length L, uniform λ, field point on the perpendicular bisector at distance a from centre. Elements at position y along the rod are at distance √(a² + y²). Integrating dq = λ dy from −L/2 to +L/2:

$$ V = 2kλ ln( (L/2 + √((L/2)² + a²))/a ) = 2kλ asinh(L/(2a)) $$

The logarithm echoes Topic 5's infinite-line result, but finite L keeps V finite with zero at infinity. For a much smaller than L, V ≈ 2kλ ln(L/a), growing slowly as the rod lengthens; the infinite-line divergence is visible as L grows. For a much larger than L, V ≈ k(λL)/a = kQ/a, point-charge limit.

Example: λ = +20 nC/m, L = 0.40 m, a = 0.10 m. V = 2 × 8.99 × 10⁹ × 20 × 10⁻⁹ × asinh(2.0). asinh(2.0) ≈ 1.444. V ≈ 5.2 × 10² V. Modest, because λ is nanocoulombs per metre. Compare the field at that point from the previous sprint, about 3.2 × 10³ N/C: V and E scales differ by a length, here roughly a.

On the rod's axis beyond one end, the integral is simpler: V = kλ ln((distance to far end)/(distance to near end)). Same logarithm, different geometry. Recognising ln of a ratio of distances as the fingerprint of line-charge potential saves re-deriving it each time.

## Spherical shell and solid sphere

Uniform spherical shell, charge Q, radius R. Outside: V = kQ/r, as if all charge at centre. Inside: V = kQ/R constant, E = 0. This follows from Gauss's law plus Topic 5 integration, and also from direct integral superposition; either route is valid, Gauss is faster. The constant interior potential is the Faraday cage plateau.

Uniform solid sphere, charge Q, radius R, volume density constant. Outside: V = kQ/r. At surface: kQ/R. Inside, E grows linearly with r, E = kQr/R³, and integrating inward from the surface gives

$$ V(r) = (kQ/(2R)) (3 − r²/R²),   r ≤ R $$

At the centre V = (3/2)kQ/R, one and a half times the surface value. Example: Q = +1.0 μC, R = 0.10 m. Surface V ≈ 9.0 × 10⁴ V; centre V ≈ 1.35 × 10⁵ V. The interior potential rises toward the centre even though E falls to zero there; slope vanishes at the centre, value peaks. Atomic nuclei and charged droplets are modelled this way; the 3/2 factor appears in nuclear Coulomb energy estimates.

> **Misconception:** "Inside a charged sphere V = 0 because E = 0." E = 0 means V is constant, not zero. The constant is set by the work done bringing charge from infinity to the surface. Forgetting the plateau value is the standard error; the integral from infinity fixes it.

## Choosing the method

Three routes to V, pick by geometry. Superposition integral ∫k dq/r: rings, disks, rods, arcs, any distribution where distance to P is manageable. Gauss plus line integral: spheres, cylinders, sheets, plates, where E is known by symmetry. Point-charge superposition: discrete assemblies. All three must agree where they overlap, and limit checks, far-field kQ/r, near-field sheet or line behaviour, centre symmetry, are mandatory finishing steps, not decoration.

Also keep the reference explicit. Finite distributions: V = 0 at infinity. Infinite line or sheet: finite reference, differences only. Mixing references mid-problem manufactures phantom voltages.

## Worked checks

**Check 1 — arc.** A semicircular arc radius R carries charge Q uniform. Potential at centre: every element is distance R away, so V = kQ/R, regardless of arc angle. Field at centre is not zero and depends on angle; potential does not care. Scalar superposition at its kindest.

**Check 2 — disk centre versus far field.** σ = 3.0 μC/m², R = 0.15 m. Centre V = σR/(2ε₀) ≈ 1.69 × 10⁵ × 0.15 ≈ 2.54 × 10⁴ V. Total Q = σπR² ≈ 2.12 × 10⁻⁷ C. At x = 1.5 m, ten radii away, V ≈ kQ/x ≈ 8.99 × 10⁹ × 2.12 × 10⁻⁷/1.5 ≈ 1270 V. Disk formula: (σ/(2ε₀))(√(0.0225 + 2.25) − 1.5) = 1.69 × 10⁵ × 0.00747 ≈ 1260 V. Agreement confirms the limit.

**Check 3 — rod far limit.** λ = 20 nC/m, L = 0.40 m, so Q = 8.0 nC. At a = 4.0 m on the bisector, point-charge estimate V ≈ kQ/a = 8.99 × 10⁹ × 8.0 × 10⁻⁹/4.0 ≈ 18 V. Exact: 2kλ asinh(0.050) ≈ 359.6 × 0.04998 ≈ 18.0 V. The rod is a point charge from far away, as it must be.

## Calculation exercises

1. Ring Q = +30 nC, R = 4.0 cm. Find V on axis at x = 3.0 cm and at the centre. Differentiate V(x) to get E_x at x = 3.0 cm.
2. Disk σ = +3.0 μC/m², R = 0.15 m. Find V on axis at x = 0.015 m and at the centre. State the far-field formula and estimate V at x = 1.5 m.
3. Rod λ = +20 nC/m, L = 0.40 m. Find V on the perpendicular bisector at a = 0.10 m using V = 2kλ asinh(L/(2a)).
4. Spherical shell Q = +2.0 μC, R = 5.0 cm. Find V inside, at the surface, and at r = 0.10 m. Find E at the same places.
5. Solid sphere Q = +1.0 μC, R = 0.10 m, uniform volume charge. Find V at surface and centre, and E at surface and centre.
6. A semicircular arc radius 0.10 m carries Q = +5.0 nC uniform. Find V at the centre. Does the answer change for a quarter arc with the same total Q?
7. Rod λ = +10 nC/m, length 0.30 m, field point on its axis 0.10 m beyond the near end. Use V = kλ ln(far distance/near distance) and evaluate.
8. Disk R = 0.10 m, Q = +20 nC uniform. Find σ, then V at centre of the face and on axis at x = 0.10 m.

## Essay prompts

1. Why is the potential integral easier than the field integral for a ring or disk, and what information do you lose by computing only V on the axis? How does differentiation recover part of it?
2. Every finite distribution looks like a point charge from far away, V ≈ kQ/r. Explain physically why shape details fade, and estimate how far is far enough for a rod of length L, in terms of L.
3. Inside a charged shell E = 0 but V is large; inside a solid sphere V peaks at the centre where E = 0. Explain both with work-from-infinity reasoning, not just formulas.

## Solutions

1. V(3.0 cm) ≈ 5.4 × 10³ V. V(centre) = kQ/R ≈ 6.7 × 10³ V. E_x = kQx/(R² + x²)^(3/2) = 8.99 × 10⁹ × 30 × 10⁻⁹ × 0.030/(0.0025)^(3/2) ≈ 6.5 × 10⁴ N/C along axis away from ring.
2. V(0.015 m) ≈ 2.3 × 10⁴ V. Centre V = σR/(2ε₀) ≈ 2.54 × 10⁴ V. Far field V ≈ kQ/x with Q = σπR² ≈ 2.12 × 10⁻⁷ C; at 1.5 m, V ≈ 1.27 × 10³ V.
3. V = 2kλ asinh(2.0) ≈ 5.2 × 10² V.
4. Inside and surface V = kQ/R = 8.99 × 10⁹ × 2.0 × 10⁻⁶/0.050 ≈ 3.6 × 10⁵ V. At 0.10 m V ≈ 1.8 × 10⁵ V. E inside = 0; surface E = kQ/R² ≈ 7.2 × 10⁶ N/C; at 0.10 m E ≈ 1.8 × 10⁶ N/C.
5. Surface V ≈ 9.0 × 10⁴ V; centre V = 1.5 times that, ≈ 1.35 × 10⁵ V. Surface E = kQ/R² ≈ 9.0 × 10⁵ N/C; centre E = 0.
6. V = kQ/R = 8.99 × 10⁹ × 5.0 × 10⁻⁹/0.10 ≈ 4.5 × 10² V. Quarter arc, same Q and R: same V, since all charge is still distance R from centre.
7. Near distance 0.10 m, far distance 0.40 m. V = kλ ln(4) = 8.99 × 10⁹ × 10 × 10⁻⁹ × 1.386 ≈ 1.25 × 10² V.
8. σ = Q/(πR²) = 20 × 10⁻⁹/(π × 0.010) ≈ 6.37 × 10⁻⁷ C/m². Centre V = σR/(2ε₀) ≈ (6.37 × 10⁻⁷/(1.77 × 10⁻¹¹)) × 0.10 ≈ 3.6 × 10³ V. At x = 0.10 m: V = (σ/(2ε₀))(√(0.020) − 0.10) ≈ 3.60 × 10⁴ × 0.0414 ≈ 1.49 × 10³ V.

## Summary

Potential of a continuous distribution is the scalar integral ∫k dq/r, with ring, disk, rod, shell, and solid sphere as the standard results, each checked by far-field and symmetry limits. Gauss-plus-integration handles symmetric cases; superposition integral handles the rest. You can now compute V for extended charges and differentiate along symmetry axes to recover E. Forward: Topic 8 turns potential differences into particle energies with the electron-volt and previews energy accounting in circuits, node em-circuits ahead.
