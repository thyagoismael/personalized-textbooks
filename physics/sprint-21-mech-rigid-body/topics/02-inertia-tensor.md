# 2. The inertia tensor

Spin a brick about an axis through its faces and it rotates obediently. Spin it about a diagonal axis, through opposite corners, and it wobbles violently even on a perfect axle — the bearings feel large alternating forces. The mass distribution resists rotation differently in different directions, and a single number I cannot capture that. The object that can is a 3 × 3 matrix, the inertia tensor. This topic defines it, computes it, and shows what it does to angular momentum.

## 2.1 Why one number is not enough

In the rotation sprint, I = Σ mᵢ rᵢ² for a fixed axis, and L = Iω along that axis. That worked because the axis was fixed by an axle and symmetry usually kept L parallel to ω. In free three-dimensional rotation, neither holds. Given ω pointing one way, L generally points another way, because mass far from the x-axis contributes differently from mass far from the y-axis. The relation between two vectors that is linear — double ω, double L; add two ω's, add the L's — is exactly what a matrix encodes:

L = I ω,   Lᵢ = Σⱼ Iᵢⱼ ωⱼ.

Here **I** (bold, a tensor) is the inertia tensor about a chosen point, usually the CM. A tensor here means nothing mystical: a matrix whose components transform in a definite way when you rotate your coordinate axes (Section 2.4). You met matrices and eigenvectors in linear algebra; this is where they earn their keep in mechanics.

## 2.2 Components: moments and products of inertia

For point masses at positions (x, y, z) relative to the chosen point, the components are

I_xx = Σ m (y² + z²),   I_yy = Σ m (z² + x²),   I_zz = Σ m (x² + y²),
I_xy = I_yx = −Σ m x y,   I_yz = I_zy = −Σ m y z,   I_zx = I_xz = −Σ m z x.

For continuous bodies, sums become integrals over dm. The diagonal components are the familiar moments of inertia about the x, y, z axes: mass times squared distance to that axis. The off-diagonal components are **products of inertia**, with a minus sign that everyone forgets once. They measure how mass is correlated between two coordinates: mass concentrated where x and y have the same sign makes I_xy negative. The tensor is symmetric, Iᵢⱼ = Iⱼᵢ, always. Symmetry is what guarantees real principal moments and perpendicular principal axes in Topic 3.

A compact formula covers all components: Iᵢⱼ = Σ m (r² δᵢⱼ − xᵢ xⱼ), where δᵢⱼ is 1 if i = j and 0 otherwise, and r² = x² + y² + z².

Worked check. One mass m = 2.0 kg at (0.30, 0.40, 0) m, on a massless frame, about the origin. I_xx = 2.0 × 0.16 = 0.32, I_yy = 2.0 × 0.09 = 0.18, I_zz = 2.0 × 0.25 = 0.50 kg·m², I_xy = −2.0 × 0.30 × 0.40 = −0.24, I_yz = I_zx = 0. Spin it with ω = (10, 0, 0) rad/s. Then L = (I_xx × 10, I_yx × 10, 0) = (3.2, −2.4, 0) kg·m²/s. L is not parallel to ω; it is tilted by arctan(2.4/3.2) ≈ 37°. To keep ω fixed along x, bearings must supply a rotating torque that drags L around with the body. That is the brick-on-a-diagonal wobble, in numbers.

> **Misconception:** "The off-diagonal terms are small corrections you can usually ignore." They are zero only for special axis choices (principal axes, Topic 3) or special symmetry. For a general body about general axes they are the same size as the diagonal terms — in the example above, |I_xy| = 0.24 versus I_xx = 0.32. Ignoring them predicts L parallel to ω, which is false, and every conclusion built on it (no bearing forces, steady rotation) fails with it.

## 2.3 Computing tensors: symmetry, composite bodies, parallel axis

Three tools do most of the work. First, symmetry: if the body is symmetric under reflection in a plane, products involving the perpendicular coordinate vanish for axes aligned with that plane. A uniform rectangular block with axes along its edges through the CM has a diagonal tensor immediately: I_xx = (M/12)(b² + c²) for sides a (along x), b, c, and cyclic permutations. A solid cylinder about its symmetry axis: I_zz = (1/2) M R²; about a diameter through the CM: I_xx = I_yy = (M/12)(3R² + h²) for height h. A thin rod along x, length L: I_xx ≈ 0, I_yy = I_zz = (1/12) M L².

Second, additivity: tensors of parts about the same point add component by component. Holes count as negative mass. A machine part modelled as blocks and cylinders is summed this way in CAD software, which is why CAD mass-properties output shows a full tensor.

Third, the **parallel axis theorem** for tensors: shifting the reference point by a vector d from the CM adds M[(d·d)δᵢⱼ − dᵢdⱼ] to each component. For a single axis this reduces to the familiar I = I_CM + M d². The tensor version also shifts products of inertia, which matters when you compute about a mounting point instead of the CM.

Worked check. A uniform rod, M = 3.0 kg, L = 1.2 m, along x with one end at the origin, CM at x = 0.60 m. About the CM, I_yy = (1/12)(3.0)(1.44) = 0.36 kg·m². About the end, parallel axis: 0.36 + 3.0 × 0.36 = 1.44 kg·m², matching the known (1/3) M L² = 1.44. Two routes, one answer — the check that both formulas are remembered correctly.

## 2.4 Changing axes, and the moment about any direction

Rotate your coordinate axes and the components change, but the physical tensor does not. If R is the rotation matrix taking old components to new, then I′ = R I Rᵀ. This is the same similarity transformation you met for linear maps, restricted to rotations. Quantities that do not change under it — the trace I_xx + I_yy + I_zz, the determinant, the eigenvalues — are properties of the body, not of your axes.

The moment of inertia about any unit direction n is I_n = nᵀ I n = Σᵢⱼ nᵢ Iᵢⱼ nⱼ. This is the I that appears in K = (1/2) I_n ω² when the body rotates about that fixed axis, and it is always positive for a real three-dimensional body. It also shows why I_zz for a planar body equals I_xx + I_yy (the perpendicular axis theorem): every mass has z = 0, so I_zz = Σ m(x² + y²) = I_yy + I_xx.

Worked check. Using the tensor of Section 2.2, the moment about the direction n = (0.6, 0.8, 0), pointing from origin to the mass: I_n should be near zero for rotation about the line through the mass itself, since the mass sits on that axis. Compute I n: first component 0.32 × 0.6 − 0.24 × 0.8 = 0.192 − 0.192 = 0; second −0.24 × 0.6 + 0.18 × 0.8 = −0.144 + 0.144 = 0. So I_n = 0. The tensor knows where the mass is. A single diagonal number could not encode this.

Units throughout: kg·m². The **radius of gyration** k about an axis, defined by I = M k², converts a moment into an effective distance, handy for comparing shapes of equal mass.

## Exercises — calculation

1. A 1.0 kg mass at (0, 0.50, 0) m. Write its inertia tensor about the origin.
2. Two 1.0 kg masses at (0.30, 0, 0) and (−0.30, 0, 0). Find I_xx, I_yy, I_zz about the origin.
3. For the tensor in Section 2.2, find L when ω = (0, 10, 0) rad/s, and the angle between L and ω.
4. A uniform block M = 6.0 kg, sides 0.40 × 0.30 × 0.20 m. Find the three principal moments about the CM (axes along edges).
5. A solid cylinder M = 2.0 kg, R = 0.10 m, h = 0.30 m. Find I about its symmetry axis and about a diameter through the CM.
6. Use the parallel axis theorem: the block of Exercise 4, I_zz about a vertical axis through one corner (parallel to the CM z-axis). The corner is offset by (0.20, 0.15) m in the xy-plane.
7. A thin disc M = 1.5 kg, R = 0.20 m in the xy-plane. Find I_xx, I_yy, I_zz about the CM, using the perpendicular axis theorem for one of them.
8. Given I = diag(2, 3, 6) kg·m² and ω = (1, 2, 2) rad/s, find L and |L|.

## Exercises — essay

1. Explain why L is generally not parallel to ω, using the mass-at-(0.30, 0.40, 0) example. What must bearings do if such a body is forced to spin about the x-axis?
2. The inertia tensor is symmetric. Why does that matter mathematically (eigenvalues, eigenvectors) and physically?
3. CAD software reports a full inertia tensor for a part. Explain what an engineer loses if only the three diagonal moments about arbitrary axes are reported.

## Solutions

1. I_xx = 1.0 × 0.25 = 0.25, I_yy = 0, I_zz = 0.25, all products zero. Diagonal diag(0.25, 0, 0.25).
2. Each mass: I_yy = I_zz = 0.09, I_xx = 0. Totals: I_xx = 0, I_yy = I_zz = 0.18 kg·m².
3. L = (I_xy × 10, I_yy × 10, 0) = (−2.4, 1.8, 0). |L| = 3.0. cos(angle) = 18/(10 × 3.0) = 0.60, angle ≈ 53°.
4. I_xx = (6.0/12)(0.09 + 0.04) = 0.065; I_yy = (0.5)(0.16 + 0.04) = 0.10; I_zz = (0.5)(0.16 + 0.09) = 0.125 kg·m².
5. Symmetry axis: (1/2)(2.0)(0.01) = 0.010. Diameter: (2.0/12)(3 × 0.01 + 0.09) = (1/6)(0.12) = 0.020 kg·m².
6. d² = 0.04 + 0.0225 = 0.0625. I_zz = 0.125 + 6.0 × 0.0625 = 0.125 + 0.375 = 0.50 kg·m².
7. I_zz = (1/2)(1.5)(0.04) = 0.030. By symmetry I_xx = I_yy, and I_zz = I_xx + I_yy, so each is 0.015 kg·m².
8. L = (2, 6, 12), |L| = √(4 + 36 + 144) = √184 ≈ 13.6 kg·m²/s.

## Summary

The inertia tensor is the symmetric 3 × 3 matrix in L = I ω. Diagonal components are moments about the axes; off-diagonal products of inertia, with their minus sign, encode mass correlation between coordinates and make L generally non-parallel to ω. Tensors add over parts, shift by the parallel axis theorem, and transform as I′ = R I Rᵀ under rotation of axes.

**What you can now do:** build inertia tensors for point masses and standard solids, shift reference points, compute L for a given ω, and find the moment about any direction.

**Forward:** Topic 3 diagonalises this tensor to find principal axes, the directions in which rotation behaves simply. The tensor is the core object of mech-rigid-body dynamics and of CAD mass properties.
