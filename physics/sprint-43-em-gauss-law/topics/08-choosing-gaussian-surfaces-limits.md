# Topic 8 — Choosing Gaussian Surfaces, and the Limits of the Method

Gauss's law is always true for a closed surface, and that is its trap: "always true" does not mean it yields **E** at a point for a finite rod, dipole, or charge near a box corner, where no surface makes E constant. This topic is the decision procedure: classify symmetry, choose a matched surface, or conclude Gauss gives flux and induced charge only and use integration, superposition, or numerics. Stating the ratio justifying an approximation is most of practical electrostatics.

## The decision procedure

Ask three questions in order. **First, what symmetry does the charge distribution have, exactly or approximately?** Spherical: density depends only on r from a centre. Cylindrical: only on r from an axis, with length much larger than distances of interest. Planar: only on distance from a plane, with sheet size much larger than distances of interest. None: finite rod near its end, two point charges, dipole, irregular conductor, charge near a wall. **Second, can I choose a closed surface on which E has known direction and constant magnitude, piece by piece?** Sphere concentric with the centre; coaxial cylinder with caps; pillbox straddling the plane. The surface must pass through the point where E is wanted, and symmetry must fix E over the whole surface, not just at that point. **Third, can I compute Q_enc for that surface easily?** Uniform densities and simple fractions yes; complicated ρ(r) may need an integral for Q_enc, still often easier than integrating field contributions.

If all three answers are yes, E comes out algebraically, Topics 3 to 5. If symmetry fails, Gauss's law still gives total flux, enclosed charge from flux, induced charge on conductors, and proofs like E = 0 in metal and cavities. It does not give local **E**. Then the tools are: superposition of known pieces (point, line, sheet, sphere results added as vectors), direct integration over charge elements as in the previous sprint, image methods for conductors (later), or numerical field solving for real geometry. Choosing among these is engineering judgement, and stating why Gauss alone is insufficient is a correct, credit-worthy answer, not a failure.

Approximate symmetry needs a ratio and error estimate. Long wire: r/L small, correction (L/2)/sqrt(r² + (L/2)²). Wide disk: x/R small, field σ/(2ε₀) times [1 − x/sqrt(x² + R²)]. Far from finite distributions: point-charge field, corrections falling with size/distance. Near smooth conductor: pillbox small versus curvature radius, E = σ/ε₀ locally. "Approximately infinite" without a ratio is a guess; with one, an estimate.

| Distribution | Symmetry | Gaussian surface | E result |
|---|---|---|---|
| Point, shell, solid sphere | Spherical | Concentric sphere | kQ_enc/r² |
| Long wire, coaxial cylinders | Cylindrical | Coaxial cylinder | λ_enc/(2π ε₀ r) |
| Wide sheet, slab, plates | Planar | Pillbox | σ/(2ε₀) or σ/ε₀ by case |
| Dipole, finite rod, irregular body | None usable | Any closed surface | Flux only: Q_enc/ε₀ |

## Where the method stops, concretely

**Finite rod, point beyond its end.** No symmetry surface has constant E. Gauss gives flux through any enclosing surface, Q/ε₀, and nothing local. Integrate charge elements or use known finite-line formulas on the bisector; off-axis points need elliptic integrals or numerics. **Dipole inside a sphere.** Q_enc = 0, flux zero, yet **E** on the sphere is the dipole field, varying with angle, of order kp/r³. Gauss cannot recover that angular variation from one number, zero. **Point charge off-centre in a cube.** Total flux Q/ε₀ exactly; flux per face unequal and E on faces nonuniform. Only the centred case splits equally, and even then E varies over a face. **Irregular conductor with known total Q.** Outside field is not kQ/r² except far away; near the surface E = σ_local/ε₀ with σ_local unknown until the shape problem is solved, usually numerically. Gauss plus E = 0 inside still proves charge resides on the surface and cavity induction rules, Topics 6 and 7. **Dielectrics and time-varying fields**, preview: polarisable matter needs the **D** field counting free charge only (em-capacitors-dielectrics); with changing magnetic fields Gauss's law still holds as a Maxwell equation, but symmetry must include the changing field itself.

> **Misconception:** "If Gauss's law cannot give E here, the problem is unsolvable or the law is broken." Neither. One integral equation cannot determine a vector field point by point without symmetry; that is information counting, not failure. Coulomb integration, superposition, boundary-value methods, and numerical solvers exist precisely for the asymmetric cases, and Gauss's law remains a check on all of them: any correct field must give flux Q_enc/ε₀ through every closed surface. Use it as an audit even when it is not the solver.

A second misconception is choosing the Gaussian surface by the shape of the object rather than the symmetry of the field. A cube around a point charge matches nothing; a sphere does. A spherical surface around a line charge has E varying over it; a coaxial cylinder matches. Match surface to symmetry, not to the container the problem happened to mention, unless flux through that container is what is asked.

## Worked checks

**Check 1 — classify and compute.** Long wire L = 20 m, λ = 10 nC/m, point at midpoint r = 0.050 m. Ratio r/L = 0.0025, cylindrical symmetry excellent, E ≈ 2kλ/r ≈ 3.6 × 10³ N/C. Same wire, point r = 50 m: ratio large, point-charge regime, Q = λL = 2.0 × 10⁻⁷ C, E ≈ kQ/r² ≈ 0.72 N/C. Same object, two regimes, chosen by ratio.

**Check 2 — flux without field.** Dipole p = 1.2 × 10⁻¹¹ C·m inside a sphere radius 0.15 m centred on it. Q_enc = 0, flux = 0 exactly. Field on sphere along dipole axis: E ≈ 2kp/r³ = 2 × 8.99 × 10⁹ × 1.2 × 10⁻¹¹/0.003375 ≈ 64 N/C. On the equator, ≈ 32 N/C opposite direction. Strong local field, zero net flux, no contradiction. Anyone claiming E = flux/area = 0 has divided by area without symmetry.

**Check 3 — irregular conductor audit.** A metal tool of irregular shape carries Q = +2.0 μC, isolated. Flux through any surface enclosing it: Q/ε₀ ≈ 2.26 × 10⁵ N·m²/C. Field at a sharp tip: unknown from Q alone, needs σ_local, shape-dependent. Field far away, distance large compared with tool size, say r = 2.0 m for a 0.20 m tool: E ≈ kQ/r² ≈ 4.5 × 10³ N/C approximately, point-charge regime with corrections of order size/r. Three questions, three different tools, one law auditing all.

## Calculation exercises

1. Classify each as spherical, cylindrical, planar, or no usable symmetry, and name the Gaussian surface if any: (a) uniform charged sphere; (b) long coaxial cable midsection; (c) wide charged sheet near its centre; (d) two point charges; (e) finite rod near its end; (f) uniform slab.
2. A point charge +3.0 μC is inside a cube, off-centre. Find total flux. Can you find flux through the nearest face from Gauss alone? Why or why not?
3. A wire L = 20 m, λ = 10 nC/m. Find approximate E at midpoint r = 0.050 m and at r = 50 m, stating regime and ratio each time.
4. A disk R = 0.15 m, σ = 3.0 μC/m². At x = 0.015 m, sheet approximation error was 10 percent. Estimate x needed for 1 percent error using bracket [1 − x/sqrt(x² + R²)], approximately x/R for small x.
5. A dipole p = 1.2 × 10⁻¹¹ C·m is enclosed by a closed surface. Find net flux, and E on its axis at r = 0.15 m. Explain the apparent paradox in one sentence.
6. An irregular conductor carries Q = −4.0 μC. Find flux through an enclosing surface, E inside the metal, and approximate E at r = 3.0 m if the conductor is 0.30 m across. State what cannot be found from Q alone.
7. Two point charges +2.0 μC and −5.0 μC: a closed surface encloses only the +2.0 μC charge. Find flux. Does the outside −5.0 μC affect **E** on the surface? Does it affect flux?
8. A long cylinder radius 0.020 m carries λ = 50 nC/m on its surface. A student chooses a spherical Gaussian surface radius 0.10 m around a point on the axis to find E. Explain why this fails, choose correctly, and compute E at r = 0.10 m from the axis.

## Essay prompts

1. "Gauss's law is always true but not always useful." Defend this with two examples where it gives flux but not field, and explain the information-counting reason symmetry is needed.
2. Write a decision procedure a technician could follow before choosing a formula for E: symmetry, ratios, regimes, and when to switch to integration or numerical solving. Include one worked classification.
3. A simulation of a charged irregular conductor gives E everywhere. How would you audit it using Gauss's law, conductor conditions, and far-field behaviour? What errors would each check catch or miss?

## Solutions

1. (a) Spherical, concentric sphere. (b) Cylindrical, coaxial cylinder. (c) Planar approximately, pillbox, if distance much smaller than sheet size. (d) No usable symmetry for total field; superposition of point fields; Gauss gives flux by enclosed charge only. (e) No usable symmetry near end; integrate. (f) Planar, pillbox.
2. Total flux = 3.0 × 10⁻⁶/ε₀ ≈ 3.4 × 10⁵ N·m²/C. Nearest-face flux cannot be found from Gauss alone: E varies over faces and split depends on charge position; only total is fixed. Integration or solid-angle calculation would be needed.
3. Midpoint r = 0.050 m, r/L = 0.0025, line regime: E ≈ 2kλ/r ≈ 3.6 × 10³ N/C. At r = 50 m, r/L = 2.5, far regime, Q = λL = 2.0 × 10⁻⁷ C, E ≈ kQ/r² ≈ 0.72 N/C, approximate with corrections of order L/r.
4. Bracket ≈ 1 − x/R for x much smaller than R. For 1 percent error need x/R ≈ 0.01, so x ≈ 0.0015 m = 1.5 mm. Sheet approximation is demanding: distance must be about a hundredth of radius for percent accuracy.
5. Net flux = 0 because Q_enc = 0. Axial field E ≈ 2kp/r³ ≈ 64 N/C. No paradox: flux is a whole-surface signed total that cancels, while local E is nonzero and angle-dependent; Gauss alone cannot recover local values without symmetry.
6. Flux = −4.0 × 10⁻⁶/ε₀ ≈ −4.5 × 10⁵ N·m²/C. E inside metal = 0 in equilibrium. Far field r = 3.0 m, size/r = 0.10, E ≈ k|Q|/r² = 8.99 × 10⁹ × 4.0 × 10⁻⁶/9.0 ≈ 4.0 × 10³ N/C toward the conductor, approximate. Local σ and near-surface E at specific points cannot be found from Q alone; shape determines them.
7. Flux = +2.0 × 10⁻⁶/ε₀ ≈ 2.26 × 10⁵ N·m²/C. Outside charge affects **E** at every point on the surface, by superposition, but contributes zero net flux, lines entering and leaving. Flux counts enclosed charge only.
8. Spherical surface around a line: E is radial from the axis, not from the sphere centre, and magnitude varies over the sphere, so E cannot come out of the integral. Correct surface: coaxial cylinder radius 0.10 m. E = 2kλ/r = 2 × 8.99 × 10⁹ × 50 × 10⁻⁹/0.10 ≈ 9.0 × 10³ N/C radially from axis, assuming length much larger than 0.10 m and point near midsection.

## Summary

Gauss's law always gives flux from enclosed charge; it gives **E** only when spherical, cylindrical, or planar symmetry, exact or ratio-justified approximate, makes E constant over a matched Gaussian surface. Otherwise use superposition, integration, or numerical methods, with Gauss as an audit. You can now classify distributions, choose surfaces, state approximation ratios and errors, and refuse invalid applications with reasons. Forward: electric potential (em-electric-potential) turns field into energy per charge, and conductors become equipotentials; capacitors and dielectrics (em-capacitors-dielectrics) then use every result in this sprint.
