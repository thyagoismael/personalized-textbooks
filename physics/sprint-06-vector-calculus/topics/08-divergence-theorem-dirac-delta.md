# 8. Divergence theorem and the Dirac delta

Topic 6 said outflow across a plane boundary equals total divergence inside. This topic is the three-dimensional version, the divergence theorem, and then an honest look at the one case that seems to break it: a point source, where divergence is zero everywhere except at a single point, yet flux out is nonzero. Resolving that paradox forces a new object, the Dirac delta. It is not a function, and pretending otherwise causes real errors. Handled correctly, it is the cleanest way to describe point charges, point masses, impulses, and concentrated loads — idealizations every engineer uses daily.

## 8.1 The divergence theorem

Let V be a solid region with closed boundary surface S, outward normal n. For a smooth field F,

$$ ∫∫_S F·n dS = ∫∫∫_V ∇·F dV $$

Flux out through the surface equals total divergence inside. Sources inside are exactly what flows out; sinks inside are exactly what flows in. Proof idea, third time now: chop V into tiny boxes, flux out of each box ≈ divergence × volume (Topic 2), sum, interior faces cancel in pairs, only the outer surface survives. Green, Stokes, and divergence are one idea in three geometries: interior cancellation leaves the boundary.

Worked example 1. F = (x, y, z), S sphere radius 2. Topic 5 computed flux directly: 32π. By the theorem: divergence 3, volume (4/3)π × 8 = 32π/3, product 32π. Agreement, now explained rather than coincidental.

Worked example 2. F = (x², y², z²), V the unit cube [0, 1]³. Divergence = 2x + 2y + 2z. Integral over the cube: ∫∫∫ 2x dV = 2 × (1/2) × 1 × 1 = 1, similarly for y and z, total 3. So flux out is 3. Direct check: face x = 1, n = (1, 0, 0), F · n = 1, area 1, flux 1. Face x = 0: F · n = −0 = 0. Same for y and z faces: total 1 + 1 + 1 = 3. Agreement. Note the faces at the origin contribute nothing because the field vanishes there; flux bookkeeping must still list them.

> **Misconception:** "The divergence theorem is a computational trick for spheres and cubes." It is a conservation statement. Whenever a quantity is neither created nor destroyed inside a region, flux out is zero; whenever flux out is nonzero, something inside is a source, and the theorem quantifies it. Mass balance on a tank, charge balance on a node, heat balance on a building: all are this theorem with different field names. Computation is the least of it.

## 8.2 Gauss's law and continuity, restated

Electric field E from charges obeys ∇·E = ρ/ε₀, where ρ is charge density and ε₀ ≈ 8.85 × 10⁻¹² in SI units. Integrate over a volume and apply the theorem: flux of E out of the closed surface equals total enclosed charge divided by ε₀. That is Gauss's law in integral form. For a point charge q at the centre of a sphere, symmetry gives E radial with magnitude depending only on r; flux = E(r) × 4πr² = q/ε₀, so E(r) = q/(4πε₀r²). Coulomb's law falls out of Gauss plus symmetry. Numbers: q = 1 microcoulomb (10⁻⁶ C) gives flux 10⁻⁶ / 8.85 × 10⁻¹² ≈ 1.13 × 10⁵ V·m, independent of sphere radius. At r = 0.1 m, E = flux/(4πr²) ≈ 1.13 × 10⁵ / 0.126 ≈ 9.0 × 10⁵ V/m. Large, as expected near a microcoulomb; air breaks down near 3 × 10⁶ V/m, so this is within a factor of three of sparking.

Continuity, Topic 2's ∂ρ/∂t + ∇·(ρv) = 0, integrates to: rate of mass decrease inside equals mass flux out through the surface. A tank draining: if mass inside drops at 2 kg/s, net mass flux out through all openings and walls is 2 kg/s. No exceptions, no fudge factor. Control-volume analysis in thermodynamics and fluid mechanics is this sentence with careful sign conventions.

## 8.3 The paradox of the point source

Consider F = r/r³, the inverse-square field. Topic 2 showed ∇·F = 0 at every point except the origin, where F is undefined. Yet flux through a sphere of radius R around the origin: F · n = 1/R² on the sphere, area 4πR², flux = 4π, independent of R. Divergence integral over the ball seems to be zero (integrand zero almost everywhere), flux is 4π. Contradiction?

No: the divergence theorem requires F smooth throughout V, and F blows up at the origin. The hypothesis fails, so the conclusion may fail, and it does, by exactly 4π. Apply the theorem instead to the shell between radii ε and R, where F is smooth: divergence zero there, so flux out of the outer sphere equals flux into the inner sphere, both 4π, consistent for any ε. All the source is concentrated at the single point. The mathematics needs a way to say: divergence is zero away from the origin, but its total integral over any volume containing the origin is 4π. That is the Dirac delta's job.

## 8.4 The Dirac delta, honestly

The **Dirac delta** δ(x) is defined by what it does inside integrals, not by pointwise values:

$$ ∫ δ(x − a) f(x) dx = f(a) $$

when the integration range includes a, and 0 when it does not. It "sifts out" the value of f at a. Informally: δ is zero away from 0, infinitely tall at 0, with total integral 1. No ordinary function does that; a function zero except at one point has integral zero. δ is a **distribution**, a generalized function defined by its action on test functions f. In three dimensions, δ³(r) sifts f(0) from a volume integral, and the point-source statement becomes

$$ ∇·(r/r³) = 4π δ³(r) $$

Integrate over a ball containing the origin: right side gives 4π, matching the flux. Integrate over a region excluding the origin: 0, matching zero divergence there. The paradox is resolved by enlarging what counts as a function, with rules.

Units discipline: δ(x) has units 1/(units of x), because ∫δ dx = 1 is dimensionless. So δ³(r) has units 1/volume, like a density. A point charge q at the origin is charge density ρ = q δ³(r): integrate over any volume containing the origin, get q. A point mass m: density m δ³(r). An impulse at time t₀: force F₀ δ(t − t₀), integral over time gives momentum change F₀. In each case the delta is the idealization of something very concentrated but finite: a small charged sphere, a short hammer blow. The idealization is valid when you only care about effects at distances or times large compared with the concentration scale. Inside that scale, the real finite object matters and the delta lies. Knowing where an idealization breaks is part of using it.

Worked example. ∫ from −1 to 2 of δ(x − 1)(x² + 3) dx = 1 + 3 = 4, since a = 1 is inside the range and f(1) = 4. ∫ from −1 to 2 of δ(x − 5)(x² + 3) dx = 0, since a = 5 is outside. ∫ δ(x + 2) e^x dx from −5 to 0 equals e⁻² ≈ 0.135, since a = −2 is inside. The mechanics are trivial once the definition is accepted; the content is in recognizing when a physical source is concentrated enough to model this way.

> **Misconception:** "δ(0) is infinity, so calculations with delta are approximate." No. Delta calculations are exact within the distribution rules: sifting is exact, and ∇·(r/r³) = 4πδ³(r) is an exact statement. What is approximate is the physical modelling choice to treat a small but finite source as a point. Confusing mathematical exactness with modelling approximation leads to distrusting correct results and trusting idealized ones too far. Keep the two apart.

## Summary

The divergence theorem equates flux out of a closed surface with total divergence inside; it is conservation of mass, charge, and heat in one statement. Gauss's law and Coulomb's law follow from it. The inverse-square field concentrates all its divergence at the origin, expressed exactly by ∇·(r/r³) = 4πδ³(r), where the Dirac delta sifts values in integrals and carries units inverse to its argument.

**What you can now do:** compute flux via divergence and vice versa, derive Coulomb's law from Gauss plus symmetry, evaluate delta sifting integrals, and state when a point-source idealization is legitimate and when it breaks.

**Used later in:** electromagnetism throughout, gravitation, heat and mass transfer, structural mechanics (point loads), and signal processing (impulses).

## Exercises

1. F = (x, y, z), V ball of radius 3. Flux out, via the divergence theorem.
2. F = (2x, −y, z²), V unit cube [0, 1]³. Flux out via divergence.
3. F = (0, 0, 7) constant, S any closed surface. Flux out? Justify two ways.
4. A point charge q = 2 microcoulombs. Flux of E through a sphere around it, any radius? E magnitude at r = 0.5 m? (ε₀ = 8.85 × 10⁻¹².)
5. Evaluate ∫ from −2 to 2 of δ(x − 1)(3x² + 1) dx.
6. Evaluate ∫ from 0 to 10 of δ(t − 3) × 5 dt, and interpret as an impulse: what momentum change does a force 5δ(t − 3) deliver?
7. Charge density ρ = q δ³(r − r₀) with r₀ inside V. Total charge in V? If r₀ is outside V?
8. Water enters a tank through one pipe at 0.03 m³/s and leaves through another at 0.025 m³/s. Rate of change of volume inside? Which theorem or equation are you using?

## Solutions

1. Divergence 3, volume (4/3)π × 27 = 36π, flux = **108π ≈ 339**. Matches Topic 5, Exercise 5.
2. Divergence = 2 − 1 + 2z = 1 + 2z. Integral over unit cube: ∫₀¹ (1 + 2z) dz = 1 + 1 = **2**. Flux out is 2.
3. **Zero.** First way: divergence of a constant field is 0, so the volume integral is 0. Second way: opposite faces cancel, as in Topic 5, Exercise 8.
4. Flux = q/ε₀ = 2 × 10⁻⁶ / 8.85 × 10⁻¹² ≈ **2.26 × 10⁵ V·m**, any radius. E at 0.5 m: flux/(4π × 0.25) = 2.26 × 10⁵ / π ≈ **7.2 × 10⁴ V/m**. Check with Coulomb: 9 × 10⁹ × 2 × 10⁻⁶ / 0.25 = 7.2 × 10⁴. Agreement.
5. a = 1 inside range, f(1) = 3 + 1 = **4**.
6. Integral = **5** (units: newton-seconds if the 5 carries newtons). Momentum change delivered: **5 kg·m/s**, all at t = 3 s in the idealization.
7. Inside: **q**. Outside: **0**. The sifting property in three dimensions; total charge counts only if the point is enclosed.
8. Volume increases at 0.03 − 0.025 = **0.005 m³/s**, 5 litres per second. This is the integrated continuity equation, equivalently the divergence theorem applied to the velocity field with sources accounted at the pipes.

## Essay prompts

1. Why does the divergence theorem not contradict the 4π flux of r/r³, even though its divergence is zero almost everywhere? Name the failed hypothesis and the object that repairs the statement.
2. Explain to a shopkeeper what a point charge idealization is, using a very small charged metal ball. When would the idealization mislead him, and when is it exact enough?
3. What would break in physics if flux out of a closed surface did not equal total source inside? Follow one consequence for a sealed tank and one for electric charge.
