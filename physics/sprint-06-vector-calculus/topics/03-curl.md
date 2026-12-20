# 3. Curl

Float a tiny paddle wheel in a river, axle vertical. In some places it spins fast, in others not at all, and in an eddy it spins backwards. Curl is the measurement that predicts that spin: a vector whose direction is the axle direction for fastest spin, and whose magnitude is twice the angular speed the paddle wheel would acquire. Divergence asked whether fluid is created at a point. Curl asks whether it rotates at a point. Together they describe the local behaviour of almost every field in physics.

## 3.1 Circulation per unit area

Take a small loop in the plane, say a rectangle Δx by Δy, and walk around it counterclockwise. Add up F · (step) along each side: this sum is the **circulation** around the loop, how much the field pushes you along your walk. Bottom side: P(x, y) Δx. Right side: Q(x + Δx, y) Δy. Top side, walked right to left: −P(x, y + Δy) Δx. Left side, walked top to bottom: −Q(x, y) Δy. Total ≈ (∂Q/∂x − ∂P/∂y) ΔxΔy. Divide by the area ΔxΔy and shrink the loop: circulation per unit area is ∂Q/∂x − ∂P/∂y.

In three dimensions there are three such quantities, one for each coordinate plane, and they assemble into a vector, the **curl**:

$$ ∇×F = (∂R/∂y − ∂Q/∂z, ∂P/∂z − ∂R/∂x, ∂Q/∂x − ∂P/∂y) $$

for F = (P, Q, R). The z-component is the circulation per unit area in the xy-plane, as derived. The x-component is circulation per unit area in the yz-plane, and so on, with signs fixed by the right-hand rule: curl your fingers in the direction of positive circulation, your thumb points along the positive component. A memory device is the determinant with rows (i, j, k), (∂/∂x, ∂/∂y, ∂/∂z), (P, Q, R), expanded formally. It gives the same formula; trust the formula above when in doubt.

Units: if F is velocity (m/s), curl has units 1/s, like an angular speed. Indeed for rigid rotation it is exactly twice the angular velocity vector. That factor of two is a permanent source of confusion, so fix it now: paddle wheel spin rate = (1/2)|curl| in the best orientation.

## 3.2 The standard examples

**Rotation field** F = (−y, x, 0), the disk rotating at angular speed 1 rad/s. Curl: z-component = ∂(x)/∂x − ∂(−y)/∂y = 1 − (−1) = 2. Other components zero. So ∇×F = (0, 0, 2). Magnitude 2, twice the angular speed 1, direction +z, the axle direction by the right-hand rule. Exactly as promised.

**Radial field** F = (x, y, z): every cross-partial is zero, so ∇×F = 0. Pure spreading, no rotation. A paddle wheel in a purely radial outflow does not spin; it is pushed outward evenly.

**Shear flow** F = (0, x², 0): fluid moves in +y, faster at larger x, like layers sliding past each other. Curl z-component = ∂(x²)/∂x − 0 = 2x. At x = 3, curl is (0, 0, 6), so a paddle wheel there spins counterclockwise at 3 rad/s. Check the intuition: the right side of the wheel is pushed in +y harder than the left side, so the wheel rotates counterclockwise. Correct. Note the lesson: the streamlines are straight lines, yet curl is nonzero. Curl measures local rotation of a fluid element, not curvature of streamlines.

Worked example. F = (y², x², 0). Curl z-component = ∂(x²)/∂x − ∂(y²)/∂y = 2x − 2y. At (2, 1): curl = (0, 0, 2), paddle wheel spins counterclockwise at 1 rad/s. At (1, 2): curl = (0, 0, −2), spins clockwise at 1 rad/s. On the line y = x, no spin. Check by symmetry: the field is symmetric under swapping x and y combined with reflection, which reverses rotation sense, so curl must vanish on the symmetry line. Consistent.

> **Misconception:** "Curl nonzero means the field lines are circles." The shear flow above has straight field lines and nonzero curl. The opposite also occurs: the field F = (−y, x)/(x² + y²) has circular field lines but zero curl everywhere except at the origin (verify it in Exercise 6). What matters is not the shape of the lines but whether the field strength varies across them in a way that twists a small element.

## 3.3 Irrotational fields and the gradient test

A field with ∇×F = 0 everywhere (in a region) is called **irrotational**. The key theorem: if F = ∇f for some scalar f, then ∇×F = 0. Proof in one line: the z-component is ∂²f/∂x∂y − ∂²f/∂y∂x, and mixed partials are equal. The converse holds in regions without holes: if ∇×F = 0 throughout a **simply connected** region (one where every loop can be shrunk to a point without leaving the region), then F is a gradient there. The hole caveat is real, not pedantry: the field (−y, x)/(x² + y²) has zero curl on the punctured plane, but it is not a gradient there, because going once around the origin accumulates circulation 2π. Topic 4 uses this.

So curl gives the practical test for conservative fields promised in Topic 1: compute ∇×F. If it is not zero, no potential exists. If it is zero and the region has no holes, a potential exists and work calculations collapse to endpoint arithmetic.

Two more identities, stated now and used for the rest of your physics life. First, the divergence of a curl is always zero: ∇·(∇×F) = 0, because mixed partials cancel in pairs. Second, the curl of a gradient is zero, as just shown. In the language of Topic 2: a curl field has no sources, and a gradient field has no rotation. Maxwell's equations are built from exactly these two facts plus two source terms.

Worked example. Is F = (2xy, x² + 3y², 0) conservative? Curl z-component = ∂(x² + 3y²)/∂x − ∂(2xy)/∂y = 2x − 2x = 0. Yes, on the whole plane. Find the potential: ∂f/∂x = 2xy gives f = x²y + g(y). Then ∂f/∂y = x² + g′(y) must equal x² + 3y², so g′(y) = 3y², g = y³. Potential f = x²y + y³. Check by differentiating back: ∇f = (2xy, x² + 3y²). Correct.

> **Misconception:** "If curl is zero at a point, the field is conservative near that point." Conservativeness is a property of a region, not a point. Curl must vanish throughout the region, and the region must have no holes. A single point tells you about one paddle wheel, nothing more.

## 3.4 Vorticity in real fluids

In fluid mechanics, curl of velocity has its own name: **vorticity**, written ω = ∇×v. It is the central quantity in the theory of turbulence, wakes, and lift. A wing generates lift because the flow around it has net circulation, equivalently a sheet of vorticity bound to the wing. A tornado is a concentrated tube of vertical vorticity. Engineers measure vorticity to find where energy is being dissipated in a pump or a pipe bend. When you later read that a flow is "irrotational", translate: vorticity zero, paddle wheels do not spin, and a velocity potential exists, which makes the mathematics far easier. Much of classical aerodynamics is the art of pretending real flows are irrotational except in thin layers near surfaces, where vorticity concentrates.

## Summary

Curl ∇×F is circulation per unit area, assembled into a vector by the right-hand rule; its magnitude is twice the spin rate of a tiny paddle wheel in the best orientation. Rigid rotation at angular speed Ω has curl 2Ω along the axle. Shear flow has curl despite straight streamlines. Gradient fields have zero curl, and zero curl on a region without holes guarantees a potential.

**What you can now do:** compute curl from components, predict paddle-wheel spin and direction, test a field for a potential and construct the potential, and state why holes in the domain matter.

**Used later in:** Topic 7 (Stokes' theorem), electromagnetism (∇×E and ∇×B), and fluid mechanics (vorticity, lift, turbulence).

## Exercises

1. Compute ∇×F for F = (0, 0, x²). At which points is it zero?
2. Compute ∇×F for F = (y, z, x). Is the result constant?
3. A rigidly rotating fluid has v = (−3y, 3x, 0). What is its angular speed, and what is ∇×v?
4. Is F = (x², y², z²) irrotational? If yes, find a potential.
5. Is F = (y, 0, 0) conservative? Answer using curl, then confirm by trying to build a potential and failing.
6. For F = (−y/(x² + y²), x/(x² + y²), 0), compute the z-component of curl at a general point (x, y) ≠ (0, 0). (Use the quotient rule carefully.)
7. Shear flow v = (5y, 0, 0) m/s, y in metres. Find vorticity and the paddle-wheel spin rate and sense.
8. Compute ∇·(∇×F) for F = (x²y, yz², zx) by first finding ∇×F, then its divergence. Confirm the identity.

## Solutions

1. ∇×F = (∂(x²)/∂y − 0, 0 − ∂(x²)/∂x, 0 − 0) = **(0, −2x, 0)**. Zero exactly on the plane **x = 0**.
2. Components: ∂x/∂y − ∂z/∂z = −1; ∂y/∂z − ∂x/∂x = −1; ∂z/∂x − ∂y/∂y = −1. So ∇×F = **(−1, −1, −1)**, constant everywhere.
3. Comparing with (−Ωy, Ωx, 0), angular speed Ω = **3 rad/s**. ∇×v = (0, 0, 3 − (−3)) = **(0, 0, 6)**, twice Ω along +z, as required.
4. Each cross-partial is zero, so **yes, irrotational**. Potential: f = **(x³ + y³ + z³)/3**. Check: ∇f = (x², y², z²). Correct.
5. Curl z-component = ∂0/∂x − ∂y/∂y = −1 ≠ 0, so **not conservative**. Attempt: ∂f/∂x = y gives f = xy + g(y); then ∂f/∂y = x + g′(y) must equal 0 for all x, impossible since g depends only on y. Failure confirms the curl test.
6. ∂Q/∂x where Q = x/(x² + y²): [(x² + y²) − x(2x)]/(x² + y²)² = (y² − x²)/(x² + y²)². ∂P/∂y where P = −y/(x² + y²): [−(x² + y²) + y(2y)]/(x² + y²)² = (y² − x²)/(x² + y²)². Difference: **0**. Circular field lines, zero curl away from the origin.
7. Vorticity z-component = ∂0/∂x − ∂(5y)/∂y = **−5 /s**, so ω = (0, 0, −5). Paddle wheel spins **clockwise** (viewed from +z) at 5/2 = **2.5 rad/s**. Check: upper layers move faster in +x, pushing the top of the wheel right, which is clockwise. Correct.
8. ∇×F = (∂(zx)/∂y − ∂(yz²)/∂z, ∂(x²y)/∂z − ∂(zx)/∂x, ∂(yz²)/∂x − ∂(x²y)/∂y) = (−2yz, −z, −x²). Divergence: ∂(−2yz)/∂x + ∂(−z)/∂y + ∂(−x²)/∂z = 0 + 0 + 0 = **0**. Identity confirmed.

## Essay prompts

1. Why does shear flow spin a paddle wheel even though every streamline is straight? Explain using the forces on opposite sides of the wheel, then state the general lesson about what curl measures.
2. Explain to a shopkeeper what vorticity is, using a stirred bucket of water and a small floating cross of straws. Why does the cross spin fastest near the centre of the swirl?
3. What would break if the curl of a gradient were not zero? Trace the consequence for a ball rolling on a hill and returning to its start by a different path.
