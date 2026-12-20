# Topic 8 — Four-Vectors, Invariants, and the Geometry of Spacetime

The interval of Topic 6 suggests a deeper structure: events form a four-dimensional spacetime, and physical quantities that transform like (ct, x, y, z) under Lorentz transformations are **four-vectors**. Their invariant magnitudes are the absolute quantities of the theory. This closing topic defines four-vectors and the Minkowski inner product, derives the four-velocity, previews energy–momentum as a four-vector, and collects the invariants that later sprints on relativistic dynamics will use. The postulates of Topic 1 end as geometry.

## Four-vectors and the Minkowski product

A four-vector A has components (A⁰, A¹, A², A³) that transform under a boost along x exactly as (ct, x, y, z) do:

$$ A′⁰ = γ(A⁰ − βA¹) $$

$$ A′¹ = γ(A¹ − βA⁰) $$

with transverse components unchanged. The displacement between events, (cΔt, Δx, Δy, Δz), is the prototype. For any two four-vectors, the **Minkowski inner product**

$$ A · B = A⁰B⁰ − A¹B¹ − A²B² − A³B³ $$

is invariant, the same in all inertial frames, by the same algebra that proved interval invariance. In particular A · A is an invariant classifying A as timelike (positive), lightlike (zero), or spacelike (negative), in the sign convention of this sprint.

Not every set of four numbers is a four-vector; the transformation law is the definition. Quantities that obey it can be added, and their invariants computed, with confidence that every frame agrees. Quantities that do not — ordinary velocity, for instance — must be handled through the transformation rules of Topic 5.

## Four-velocity

Ordinary velocity u = dx/dt is not a four-vector, because dt is frame-dependent. Dividing instead by proper time τ, which is invariant, gives the **four-velocity**:

$$ U = (γ_u c, γ_u u_x, γ_u u_y, γ_u u_z) $$

where γ_u = 1/√(1 − u²/c²) for the particle's speed u in the frame used. Its invariant magnitude is U · U = γ_u²(c² − u²) = c², for every particle, in every frame. A particle at rest has U = (c, 0, 0, 0); a particle at 0.60c along x has U = (1.25c, 0.75c, 0, 0), and indeed (1.25c)² − (0.75c)² = (1.5625 − 0.5625)c² = c². As u approaches c, the components grow without bound while the invariant stays c² — the hyperbola of Topic 7 again, now in velocity space. Four-velocity points along the worldline, tangent to it, with magnitude fixed by geometry.

Rapidity parametrizes four-velocity neatly: for motion along x, U = (c cosh φ, c sinh φ, 0, 0) with β = tanh φ. Boosts add φ, which is why rapidity, not velocity, is the additive measure of motion. Two boosts of φ = 0.693 each (β = 0.60) combine to φ = 1.386, giving β = tanh(1.386) = 0.882, exactly the velocity-addition result of Topic 5, obtained here by simple addition.

## Energy–momentum preview

Multiplying four-velocity by the invariant rest mass m gives the **four-momentum** P = mU = (E/c, p_x, p_y, p_z), where

$$ E = γmc², p = γmu $$

Its invariant is P · P = m²c², or equivalently

$$ E² = p²c² + m²c⁴ $$

For a particle at rest, E = mc², the rest energy. For light, m = 0 and E = pc, with P lightlike. Conservation of energy and momentum in collisions is the statement that total four-momentum is conserved, one four-vector equation containing both laws, valid in every frame because both sides transform identically. The next sprint develops relativistic dynamics in full; here the point is structural: dynamics becomes geometry, and invariants such as rest mass are the frame-independent content.

A numerical taste: an electron (mc² = 0.511 MeV) moving at 0.80c has γ = 1.667, so E = 0.852 MeV and pc = γβmc² = 1.667 × 0.80 × 0.511 = 0.681 MeV. Check: E² − (pc)² = 0.726 − 0.464 = 0.262 MeV², and (mc²)² = 0.261 MeV², agreeing within rounding.

## Invariants collected

The sprint's absolutes can now be listed. The speed c is invariant. The interval Δs² and, for timelike separations, proper time Δτ are invariant. Proper length is invariant. Rest mass m and the combination E² − p²c² are invariant. Causal order of timelike- or lightlike-separated events is invariant. Against these stand the frame-dependent quantities: Δt, Δx, simultaneity, ordinary velocity components, energy, and momentum individually. Special relativity is not the claim that everything is relative; it is a precise sorting of quantities into the two columns, with the invariant column carrying the objective physics.

This sorting also explains the theory's name for its geometry: **Minkowski spacetime**, flat spacetime with the interval as its metric. General relativity curves this geometry; the local structure, light cones included, remains. Everything in this sprint is the flat case, exact when gravity is negligible over the region considered.

## Where the postulates led

Two postulates — same laws in all inertial frames, invariant c — forced the Lorentz transformation, which forced relative simultaneity, time dilation, length contraction, velocity addition, and the interval, which organized themselves into four-dimensional geometry. No step was optional, and each prediction is measured: clock comparisons, particle lifetimes, Doppler shifts, aberration, and accelerator dynamics all confirm the structure quantitatively. The remaining work of relativity is dynamics (next sprint) and gravity (later nodes), built on this kinematic foundation.

> **Misconception:** Four-vectors are just ordinary vectors with a time component attached, so their magnitude is the Euclidean sum of squares. The minus signs in the Minkowski product are essential; they encode the light-cone structure and make timelike, lightlike, and spacelike a frame-independent classification. A second misconception is that rest mass increases with speed. In modern usage mass m is invariant; what grows with speed are energy and momentum, E = γmc² and p = γmu. Older language about "relativistic mass" γm is avoided because it invites exactly this confusion.

## Worked examples

**Example 1 — Four-velocity and its invariant.** A particle moves at u = 0.80c along x. γ_u = 1.667, so U = (1.667c, 1.333c, 0, 0). Then U · U = (1.667² − 1.333²)c² = (2.778 − 1.778)c² = 1.000c², as required. In the particle's rest frame U = (c, 0, 0, 0) and U · U = c² trivially; the invariant agrees, while components differ completely.

**Example 2 — Inner product of two displacements.** Displacement A = (cΔt, Δx) = (10, 6) and B = (5, −3), in light-second units with transverse parts zero. A · B = 10 × 5 − 6 × (−3) = 50 + 18 = 68 (light-seconds)². Boost to a frame with β = 0.60, γ = 1.25: A′⁰ = 1.25(10 − 0.60 × 6) = 1.25 × 6.4 = 8.0; A′¹ = 1.25(6 − 0.60 × 10) = 0. B′⁰ = 1.25(5 − 0.60 × (−3)) = 1.25 × 6.8 = 8.5; B′¹ = 1.25(−3 − 0.60 × 5) = 1.25 × (−6) = −7.5. Then A′ · B′ = 8.0 × 8.5 − 0 × (−7.5) = 68. The product is unchanged, though every component changed.

**Example 3 — Energy and momentum of a fast proton.** A proton has mc² = 938 MeV. At γ = 10 (β = 0.995), E = 9380 MeV = 9.38 GeV, and pc = γβmc² = 10 × 0.995 × 938 = 9333 MeV. Kinetic energy is E − mc² = 9380 − 938 = 8442 MeV, about nine times the rest energy. Check the invariant: E² − (pc)² = 9380² − 9333² = (9380 − 9333)(9380 + 9333) = 47 × 18713 = 879,511 MeV², while (mc²)² = 938² = 879,844 MeV²; the small difference is rounding of β. Accelerators reach γ in the thousands, where E ≈ pc to high accuracy and particles behave almost like light in energy–momentum accounting, while remaining timelike.

## Exercises

1. A particle moves at 0.60c along y. Write its four-velocity components and verify U · U = c².
2. Four-vector A = (13, 5, 0, 0) in light-second units. Compute A · A, classify A, and find the boost β that makes A′¹ = 0. What is A′⁰ then?
3. An electron (mc² = 0.511 MeV) has total energy E = 1.022 MeV. Find γ, β, and pc.
4. A photon has energy 2.0 eV. Find its momentum magnitude in eV/c and state P · P. How does its four-momentum transform under a boost along its direction at β = 0.60? (Use the Doppler factor.)
5. Two particles have four-momenta (E/c, p) = (5, 3) and (5, −3) in units where c = 1 and energies are in GeV. Find the total four-momentum, its invariant, and the rest energy of the combined system.
6. Compute the rapidity of a particle at β = 0.99 and its γ from cosh φ, verifying γ = 7.09.

### Solutions

1. γ_u = 1.25. U = (1.25c, 0, 0.75c, 0). U · U = (1.5625 − 0.5625)c² = c². The direction of motion does not affect the invariant.
2. A · A = 169 − 25 = 144, positive, so A is timelike with magnitude 12. Setting A′¹ = γ(5 − β × 13) = 0 gives β = 5/13 = 0.385. Then A′⁰ = √144 = 12, since in that frame A = (12, 0, 0, 0). This is the rest frame of the corresponding displacement.
3. γ = E/(mc²) = 1.022/0.511 = 2.0. β = √(1 − 1/γ²) = √(1 − 0.25) = 0.866. pc = γβmc² = 2.0 × 0.866 × 0.511 = 0.885 MeV. Check: E² − (pc)² = 1.044 − 0.783 = 0.261 = (0.511)².
4. For a photon E = pc, so p = 2.0 eV/c and P · P = 0, lightlike. Boosting along its direction at β = 0.60 (frame chasing the photon) multiplies energy by √((1 − β)/(1 + β)) = 0.50, giving E′ = 1.0 eV and p′ = 1.0 eV/c. The invariant remains zero.
5. Total P = (10, 0) GeV units. P · P = 100 − 0 = 100, so the combined system's rest energy is √100 = 10 GeV. Each particle individually has rest energy √(25 − 9) = 4 GeV; the system rest energy exceeds 8 GeV because it includes their kinetic energy in the centre-of-momentum frame. Rest energy of a system is not the sum of rest energies.
6. φ = atanh(0.99) = 2.647. cosh(2.647) = (e^2.647 + e^(−2.647))/2 = (14.12 + 0.0708)/2 = 7.09. This matches γ = 1/√(1 − 0.9801) = 7.09.

## Essay prompts

1. Define four-vectors and the Minkowski inner product, and explain how invariants sort physical quantities into frame-dependent and frame-independent columns. Why is "everything is relative" a misdescription of the theory?
2. Starting from the two postulates, trace the logical chain to Minkowski geometry: transformation, simultaneity, interval, four-vectors. At which steps did experiment, rather than logic alone, decide between alternatives?
