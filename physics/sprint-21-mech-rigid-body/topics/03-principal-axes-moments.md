# 3. Principal axes and principal moments

A tennis racket tossed spinning about the axis through its handle, or about the axis across its face, rotates steadily. Tossed about the third axis — in the plane of the strings, perpendicular to the handle — it flips unpredictably. Every rigid body, however irregular, has three special perpendicular directions through its centre of mass where rotation is clean: spin about one and angular momentum points along the spin, no wobble, no bearing forces. These are the principal axes, and finding them is an eigenvalue problem you already know how to solve.

## 3.1 Definition: eigenvectors of the inertia tensor

A **principal axis** is a direction n such that I n = I_p n for some number I_p, the **principal moment** about that axis. In other words, principal axes are eigenvectors of the inertia tensor and principal moments are its eigenvalues. If ω points along a principal axis, then L = I ω = I_p ω: angular momentum parallel to angular velocity, exactly the simple behaviour of the rotation sprint. In axes aligned with the three principal directions, the tensor is diagonal, diag(I₁, I₂, I₃), and all products of inertia vanish.

Why do three perpendicular principal axes always exist? Because the inertia tensor is real and symmetric, and the spectral theorem from linear algebra guarantees a full set of orthonormal eigenvectors with real eigenvalues. This is not a physical coincidence to memorise; it is a theorem about symmetric matrices, and the physics inherits it. Principal moments are non-negative (zero only for idealised rods or point masses about special axes), and they satisfy triangle inequalities: I₁ + I₂ ≥ I₃ and cyclic permutations, with equality for a flat planar body. If your computed moments violate these, you made an arithmetic error — a free check.

Convention in this sprint: order them I₁ ≤ I₂ ≤ I₃ when discussing stability, and say so. Some texts order differently; the physics does not care, but sign errors breed when conventions are unstated. Topic 6's intermediate-axis instability is about I₂, the middle value, whichever body axis carries it.

## 3.2 Finding them: symmetry first, algebra second

In practice, symmetry finds principal axes faster than algebra. Any symmetry axis of the body is a principal axis. Any axis perpendicular to a symmetry plane, through the CM, is principal. A uniform block: axes along the edges. A cylinder: its symmetry axis and any diameter. A sphere: every axis, all moments equal — the tensor is I times the identity, the maximally degenerate case. A disc: symmetry axis I₃ = (1/2) M R², any diameter I₁ = I₂ = (1/4) M R²; the equal pair means any perpendicular pair in the plane works.

When symmetry is absent, diagonalise. In two dimensions (or for a planar problem), the principal moments of the xy block are

I = (I_xx + I_yy)/2 ± √[((I_xx − I_yy)/2)² + I_xy²],

and the axis angle θ from the x-axis satisfies tan 2θ = 2 I_xy / (I_xx − I_yy). In three dimensions, solve det(I − λδ) = 0, a cubic, then find each eigenvector. Computers do this instantly; by hand, choose problems where symmetry reduces the work, as engineers do when they align CAD axes with symmetry planes before asking for mass properties.

Worked check. Suppose a body's tensor (kg·m²) has xy block [[5, −2], [−2, 2]] and I_zz = 6, other products zero, so z is already principal. Eigenvalues of the block: trace 7, determinant 10 − 4 = 6, so λ satisfies λ² − 7λ + 6 = 0, giving λ = 6 and λ = 1. Principal moments: 1, 6, 6. For λ = 1: (5 − 1)x − 2y = 0, so y = 2x, axis direction (1, 2, 0)/√5. For λ = 6: −x − 2y = 0, direction (2, −1, 0)/√5. The two are perpendicular, as promised: dot product 2 − 2 = 0. Check the triangle inequality: 1 + 6 ≥ 6, satisfied. Note I₂ = I₃ here, a degenerate pair like a disc's, so axes in that eigenplane are not unique.

> **Misconception:** "Principal axes are fixed in space, like north and east." No. They are fixed in the body and rotate with it. The whole difficulty of rigid-body dynamics is that the simple diagonal form lives in a rotating frame, while Newton's laws in their simplest form live in an inertial frame. Euler's equations in Topic 5 exist precisely to bridge that gap. Forgetting which frame a quantity lives in is the most common source of sign and direction errors in this subject.

## 3.3 The inertia ellipsoid and what the moments mean

Plot, in every direction n, a point at distance 1/√(I_n) from the CM, where I_n = nᵀ I n is the moment about that direction. The surface is an ellipsoid, the **inertia ellipsoid**, with semi-axes 1/√I₁, 1/√I₂, 1/√I₃ along the principal axes. Long axis of the ellipsoid means small moment: mass lies close to that axis, easy to spin. A long thin rod has a needle-like ellipsoid along itself. A flat disc has an oblate (flattened) ellipsoid. The ellipsoid is a picture of the tensor, and Topic 6 uses its geometry to explain torque-free motion without heavy algebra.

Classification by moments matters for stability and for naming: I₁ = I₂ = I₃ is a **spherical top** (not necessarily sphere-shaped; a cube qualifies). Two equal moments: a **symmetric top** (disc, cylinder, Earth approximately). Three distinct moments: an **asymmetric top** (brick, racket, most spacecraft). Each class has its own dynamics, in increasing order of trouble. The symmetric top precesses regularly; the asymmetric top flips about its intermediate axis.

Worked check. A uniform block, M = 6.0 kg, sides 0.40 × 0.30 × 0.20 m, from Topic 2: moments 0.065, 0.10, 0.125 kg·m² about the x, y, z edge axes. Ordered: I₁ = 0.065 (axis along the longest side, mass closest to it), I₂ = 0.10, I₃ = 0.125 (axis along the shortest side). Asymmetric top. Prediction, to be tested in Topic 6: free spin about the y-axis (intermediate) is unstable; spin about x or z is stable. Throw a book spinning about each axis and check — with a book you do not mind dropping.

## 3.4 Principal axes in practice: balancing rotating machinery

A car wheel is balanced in two distinct ways. Static balance puts the CM on the axle. Dynamic balance makes the axle a principal axis, so L is parallel to ω and bearings feel no rotating couple. A wheel can be statically balanced yet dynamically unbalanced — mass distributed so the CM is centred but products of inertia about the axle are nonzero — and it will shake at speed while sitting perfectly still on a balancing knife-edge. Wheel-balancing machines spin the wheel and measure bearing forces to locate correction masses in two planes, because fixing products of inertia needs two planes, not one.

The same applies to crankshafts, turbine rotors, and washing-machine drums. Design rule: align the spin axis with a principal axis, or pay for it in bearing loads proportional to ω². At 3,000 rpm, ω² is about 98,700 s⁻², so a product of inertia of only 0.001 kg·m² produces a rotating torque near 99 N·m. Small asymmetries, squared speeds, large forces. That scaling, ω², is why high-speed machinery is balanced to tolerances that look obsessive until you run the numbers.

## Exercises — calculation

1. A tensor has xy block [[4, 0], [0, 9]] and I_zz = 10, products zero. State the principal moments and axes. Is it a symmetric or asymmetric top?
2. Find eigenvalues of [[3, −1], [−1, 3]] and the eigenvector directions.
3. A solid sphere M = 5.0 kg, R = 0.20 m. Give all principal moments. What class of top is it?
4. A thin rod M = 2.0 kg, L = 1.0 m along x. Give principal moments about the CM and classify.
5. Moments are I₁ = 2, I₂ = 5, I₃ = 6 kg·m². Check the triangle inequalities. Could these come from a planar body?
6. A disc M = 3.0 kg, R = 0.40 m. Principal moments? Which axis has the largest moment?
7. For the xy block [[5, −2], [−2, 2]] of Section 3.2, verify I_n = 1 for n = (1, 2, 0)/√5 by computing nᵀ I n.
8. A rotor spins at 6,000 rpm with a product of inertia about its axle of 0.0005 kg·m². Estimate the rotating bearing torque, scaling as I_product × ω².

## Exercises — essay

1. Why must principal axes exist for any rigid body? Connect the answer to a theorem about symmetric matrices, not to intuition about bricks.
2. A wheel is statically balanced but shakes at speed. Explain using products of inertia and L not parallel to ω, and why correction needs masses in two planes.
3. The inertia ellipsoid of a long rod is needle-like along the rod. Explain why, and what that predicts about spinning the rod about its own length versus about a transverse axis.

## Solutions

1. Moments 4, 9, 10 along x, y, z. All distinct: asymmetric top.
2. Eigenvalues 2 and 4. For λ = 2: x − y = 0, direction (1, 1)/√2. For λ = 4: direction (1, −1)/√2.
3. Each (2/5)(5.0)(0.04) = 0.080 kg·m². Spherical top.
4. I_xx ≈ 0, I_yy = I_zz = (1/12)(2.0)(1.0) ≈ 0.167 kg·m². Symmetric top (degenerate pair).
5. 2 + 5 = 7 ≥ 6, and the other two hold easily. Not planar: planarity needs equality, largest = sum of other two; 6 ≠ 7.
6. I₃ = (1/2)(3.0)(0.16) = 0.24 about the symmetry axis; diameters (1/4)(3.0)(0.16) = 0.12. Largest about the symmetry axis.
7. I n with unnormalised (1, 2): (5 − 4, −2 + 4) = (1, 2). Then nᵀ I n = (1 × 1 + 2 × 2)/5 = 1. Correct.
8. ω = 6,000 × 2π/60 ≈ 628 rad/s, ω² ≈ 394,000. Torque ≈ 0.0005 × 394,000 ≈ 197 N·m, rotating with the shaft. Large, from a tiny asymmetry.

## Summary

Principal axes are eigenvectors of the inertia tensor; principal moments are its eigenvalues. In principal axes the tensor is diagonal, L is parallel to ω for spin about one axis, and products of inertia vanish. Symmetry finds them quickly; diagonalisation finds them always. Bodies classify as spherical, symmetric, or asymmetric tops by how many moments coincide.

**What you can now do:** identify principal axes by symmetry or diagonalisation, order and sanity-check principal moments, classify tops, and explain dynamic imbalance.

**Forward:** Topic 4 writes kinetic energy and L in principal components. Topic 6 shows why the intermediate axis of an asymmetric top is unstable. Principal axes are the working frame for mech-rigid-body dynamics.
