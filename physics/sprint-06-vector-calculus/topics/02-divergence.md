# 2. Divergence

Put a small box in a flowing river and watch the water. If more water leaves the box than enters it, one of three things is happening: the water inside is getting less dense, there is a source inside (a spring, a leaking pipe), or you made an error. If exactly as much leaves as enters, the flow is locally balanced. Divergence is the number that measures this imbalance at a point: net outflow per unit volume, in the limit of a tiny box. It is the first of the two great local measurements of a field. The other, curl, is Topic 3.

## 2.1 The box argument

Take a small box with sides Δx, Δy, Δz centred at a point, and a velocity field v = (P, Q, R). Consider the two faces perpendicular to the x-axis. On the right face, fluid exits at rate approximately P(x + Δx/2) × (area ΔyΔz). On the left face, fluid enters; the outward flow there is −P(x − Δx/2) × ΔyΔz, negative because outward on the left is the −x direction. Net outflow through these two faces is approximately (∂P/∂x) Δx × ΔyΔz, by the definition of the partial derivative. Do the same for the y-faces and z-faces. Total net outflow ≈ (∂P/∂x + ∂Q/∂y + ∂R/∂z) × (volume ΔxΔyΔz).

Divide by the volume and shrink the box. The **divergence** of F = (P, Q, R) is

$$ ∇·F = ∂P/∂x + ∂Q/∂y + ∂R/∂z $$

The symbol ∇·F is read "div F". Note what it is: a scalar field, one number per point. Positive divergence means net outflow: a source. Negative means net inflow: a sink. Zero means locally balanced.

Units check. If F is velocity (m/s) and x is metres, each partial derivative has units (m/s)/m = 1/s. Divergence of a velocity field is per second: the fractional rate at which volume is being created at that point. A divergence of 0.1 /s means a small parcel grows by about 10% of its volume each second, unless density drops to compensate.

Worked example. F = (x², y², z²). Then ∇·F = 2x + 2y + 2z. At (1, 2, 3) this is 2 + 4 + 6 = 12 (in units of F per metre). Positive and large: strong source behaviour there. At (−1, −2, −3) it is −12: a sink. At the origin, zero. Check the intuition: the x-component x² is positive on both sides of the origin, so near x = 1, fluid moves right faster at the right face than at the left face; more leaves than enters. Correct.

> **Misconception:** "Positive divergence means the field points outward." No. Divergence compares outflow to inflow; it is about change, not direction. The constant field F = (100, 0, 0) points strongly in +x everywhere, but its divergence is 0: what enters any box leaves it. Conversely F = (x, y, z) points outward and has divergence 3, but F = (−x, −y, −z) points inward with divergence −3, and a field can point outward at a point while having negative divergence there if it weakens fast enough with distance. Direction and divergence are different questions.

## 2.2 The standard examples

**Radial field** F = (x, y, z): ∇·F = 1 + 1 + 1 = 3 everywhere. Every point is equally a source. This matches the picture: arrows lengthen as you move out, so more leaves any box than enters.

**Rotation field** F = (−y, x, 0): ∇·F = ∂(−y)/∂x + ∂(x)/∂y + 0 = 0 + 0 = 0. Rotation neither creates nor destroys volume. A rotating disk of water keeps its density. Correct.

**Inverse-square field** F = r/r³, where r = (x, y, z) and r = |r|. Compute one term: P = x/r³, and ∂P/∂x = 1/r³ − 3x²/r⁵. Adding the three cyclic terms gives 3/r³ − 3(x² + y² + z²)/r⁵ = 3/r³ − 3r²/r⁵ = 0, for every point except the origin, where F is not defined. So the gravity-like field has zero divergence everywhere it exists, despite pointing outward (or inward) everywhere. The weakening with distance exactly compensates the spreading of direction. This is not a coincidence; it is the mathematical heart of Gauss's law, and Topic 8 resolves the apparent paradox at the origin.

## 2.3 Incompressibility and conservation

A fluid is **incompressible** if its density stays constant as it moves: water, to excellent approximation; air at low speeds, approximately. For an incompressible flow, volume is conserved parcel by parcel, so

$$ ∇·v = 0 $$

everywhere. This one equation is a working constraint in pump and pipe engineering: it is why halving a pipe's cross-sectional area doubles the speed.

The general statement, allowing density ρ(x, y, z, t) to change, is the **continuity equation**:

$$ ∂ρ/∂t + ∇·(ρv) = 0 $$

Read it as bookkeeping. ρv is mass flux: kilograms crossing unit area per second. Its divergence is net mass leaving per unit volume per second. That must equal the rate of decrease of density inside, −∂ρ/∂t. Nothing is created; the equation is conservation of mass written locally. Every conservation law in physics — mass, charge, energy — has this shape: rate of change inside plus net outflow equals source, and the source term is zero unless something genuinely creates the quantity.

Worked example. Water flows in a pipe that narrows from area 0.02 m² to 0.005 m². Speed in the wide part is 1.5 m/s. Volume flow rate Q = area × speed = 0.02 × 1.5 = 0.03 m³/s, i.e. 30 litres per second. Incompressibility keeps Q constant, so speed in the narrow part is 0.03/0.005 = 6 m/s. Check the divergence statement: inside the narrowing section, ∂P/∂x is positive (speeding up along x), so ∂Q/∂y + ∂R/∂z must be negative to keep the sum zero; the flow converges sideways as the walls close in. The equation knows about the walls through the boundary conditions.

> **Misconception:** "Divergence zero means nothing is happening." The rotation field has zero divergence and plenty is happening; the fluid circulates. Divergence zero means only that volume is locally conserved. A field can have zero divergence and strong curl, strong curl and zero divergence, both, or neither. They are independent measurements, like the temperature and the wind speed at a point.

## 2.4 Divergence of a gradient: the Laplacian

Apply divergence to a gradient field ∇f = (∂f/∂x, ∂f/∂y, ∂f/∂z). You get

$$ ∇·(∇f) = ∂²f/∂x² + ∂²f/∂y² + ∂²f/∂z² = ∇²f $$

This is the **Laplacian** of f. It measures whether f at a point is above or below the average of its surroundings. If ∇²f = 0, f is called **harmonic**: steady-state temperature in a solid with no internal heating, electric potential in empty space, and the height of a stretched membrane all satisfy it. You will meet it again in the PDEs sprint; here, just register that divergence and gradient compose into the most-used operator in applied mathematics.

Worked example. f = x² + y² + z². ∇f = (2x, 2y, 2z), and ∇²f = 2 + 2 + 2 = 6. Positive: f is a bowl, each point below the average around it (the bowl curves up in every direction). f = x² − y² gives ∇²f = 2 − 2 = 0: a saddle, curving up in x and down in y, balanced. Harmonic.

## Summary

Divergence ∇·F = ∂P/∂x + ∂Q/∂y + ∂R/∂z is net outflow per unit volume at a point: positive for sources, negative for sinks, zero for locally balanced flow. Incompressible flow has ∇·v = 0. The continuity equation ∂ρ/∂t + ∇·(ρv) = 0 is conservation of mass. The Laplacian ∇²f is the divergence of the gradient.

**What you can now do:** compute divergence from components, interpret its sign and units, test a flow for incompressibility, and explain why the inverse-square field has zero divergence away from its source.

**Used later in:** Topic 8 (divergence theorem), fluid mechanics, electromagnetism (Gauss's law ∇·E = ρ/ε₀), and heat conduction.

## Exercises

1. Compute ∇·F for F = (3x, −2y, 5z). Interpret the sign.
2. Compute ∇·F for F = (x²y, yz², zx) and evaluate at (1, 2, 3).
3. Is v = (2x, −2y, 0) incompressible? Describe the flow in words.
4. Is v = (x, y, −2z) incompressible? If a parcel starts as a cube, what happens to its shape?
5. Compute ∇·F for F = (sin x, cos y, 0) at (0, 0, 0) and at (π/2, π/2, 0).
6. A pipe of area 0.01 m² carries water at 2 m/s. It branches into two pipes of area 0.008 m² each. Assuming equal split, find the speed in each branch.
7. Compute the Laplacian of f = x³ + y³ at (1, 1). Is f harmonic there?
8. Charge density is zero in a region, and Gauss's law says ∇·E = ρ/ε₀. What is ∇·E in that region? Does that force E itself to be zero? Give a reason.

## Solutions

1. ∇·F = 3 − 2 + 5 = **6**, constant. Net outflow everywhere: source behaviour at every point, despite the y-component pointing inward.
2. ∇·F = 2xy + z² + x. At (1, 2, 3): 4 + 9 + 1 = **14**.
3. ∇·v = 2 − 2 + 0 = **0**, incompressible. Flow stretches outward in x and squeezes inward in y at the same rate: a stagnation-point flow, like water hitting a wall and spreading sideways.
4. ∇·v = 1 + 1 − 2 = **0**, incompressible. The parcel expands in x and y and contracts in z, keeping volume: a cube flattens into a pancake.
5. ∇·F = cos x − sin y. At (0, 0, 0): 1 − 0 = **1** (source). At (π/2, π/2, 0): 0 − 1 = **−1** (sink).
6. Flow rate Q = 0.01 × 2 = 0.02 m³/s. Each branch carries 0.01 m³/s through 0.008 m², so speed = 0.01/0.008 = **1.25 m/s**. Check: total out 2 × 0.008 × 1.25 = 0.02 m³/s. Balanced.
7. ∂²f/∂x² = 6x, ∂²f/∂y² = 6y, so ∇²f = 6 + 6 = **12** at (1, 1). Not harmonic there; f sits below its local average.
8. ∇·E = **0**. No, E need not vanish: a constant field E = (5, 0, 0) has zero divergence and is not zero. Zero divergence forbids sources in the region; the field can still pass through, produced by charges elsewhere.

## Essay prompts

1. Why is divergence a statement about change in the field rather than about the field itself? Use the constant field and the radial field as your two witnesses.
2. Explain to a shopkeeper why water speeds up when he partly blocks a hose outlet with his thumb, using only conservation of volume. Where does the extra speed's energy come from?
3. What would break in plumbing, and in physics, if water had ∇·v = 0.01 /s everywhere in a closed tank? Follow the volume for one minute and state the contradiction precisely.
