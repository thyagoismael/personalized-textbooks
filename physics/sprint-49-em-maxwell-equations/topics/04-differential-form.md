# Topic 4 — Differential Form: What Divergence and Curl Mean

Integral laws talk about whole surfaces and loops. But a field at a point in a motor slot or an antenna does not care about your chosen surface; it obeys local rules. Shrink the closed surface to a tiny box around a point and the flux law becomes a statement about that point. Shrink the loop to a tiny rectangle and the circulation law becomes a statement about that point. The result is the **differential form** of Maxwell's equations, four equations involving divergence and curl. This is the form simulation software solves, the form from which waves are derived, and the form that makes charge conservation (Topic 6) a one-line proof. You met divergence and curl in PHYS-006; here they earn their keep.

## Divergence: net outflow per volume

The **divergence** of a vector field F, written ∇·F, is the net outward flux per unit volume in the limit of a tiny volume around the point:

$$ ∇·F = ∂F_x/∂x + ∂F_y/∂y + ∂F_z/∂z $$

Positive divergence means the point is a source: more field leaves than enters, like water from a spring. Negative divergence is a sink. Zero divergence means whatever flows in flows out; field lines pass through without beginning or ending. The **divergence theorem** connects the two views: flux through a closed surface equals the volume integral of divergence inside. Apply it to Gauss's law for E. Flux = ∫(∇·E)dV = Q_enc/ε₀ = ∫(ρ/ε₀)dV, where ρ is charge density in C/m³. Since this holds for every volume, the integrands match at each point:

$$ ∇·E = ρ/ε₀ $$

Charge density is literally the source density of E: where ρ is positive, E diverges outward; where negative, it converges. Gauss's law for B becomes

$$ ∇·B = 0 $$

everywhere: B has no sources or sinks at any point, the local version of "no monopoles". In matter form, ∇·D = ρ_free.

## Curl: circulation per area

The **curl** of F, written ∇×F, is a vector whose component along a direction is the circulation per unit area of a tiny loop perpendicular to that direction, in the limit of a small loop. In components:

$$ (∇×F)_x = ∂F_z/∂y − ∂F_y/∂z $$

and cyclic permutations for y and z. A paddle wheel placed in the field would spin about the curl axis, fastest when aligned with ∇×F; the magnitude is twice the local angular velocity of a fluid element, for a velocity field. **Stokes' theorem** connects views: circulation around a loop equals the surface integral of curl through any surface the loop bounds. Apply it to Faraday's law: ∫(∇×E)·dA = −d/dt ∫B·dA for every surface, so at each point

$$ ∇×E = −∂B/∂t $$

A changing B at a point is a local source of E circulation around that point. Ampère–Maxwell becomes, with **current density** J in A/m² (current per unit area, direction of positive charge flow):

$$ ∇×B = μ₀J + μ₀ε₀ ∂E/∂t $$

Current density and changing E are local sources of B circulation. In matter form, ∇×H = J_free + ∂D/∂t, and ∇×E = −∂B/∂t is unchanged.

## The four equations, differential form

| Law | Differential form | Local meaning |
|---|---|---|
| Gauss (E) | ∇·E = ρ/ε₀ | E starts/ends on charge |
| Gauss (B) | ∇·B = 0 | B never starts/ends |
| Faraday | ∇×E = −∂B/∂t | changing B curls E |
| Ampère–Maxwell | ∇×B = μ₀J + μ₀ε₀∂E/∂t | current, changing E curl B |

Notice the division of labour. Divergence equations constrain how field lines begin and end. Curl equations say how fields swirl and how they generate each other in time. A field in a source-free region (ρ = 0, J = 0) has zero divergence for both E and B, and each curl is set by the other's time derivative. That stripped-down system is exactly the wave system of Topic 8.

Two mathematical identities do heavy lifting in this sprint. The divergence of a curl is always zero: ∇·(∇×F) = 0. The curl of a gradient is always zero: ∇×(∇f) = 0. The first identity, applied to Ampère–Maxwell, proves charge conservation in Topic 6. The second, applied to potentials, guarantees the gauge freedom of Topic 7. These are not physics; they are geometry. Physics enters by saying which fields have which divergence and curl.

> **Misconception:** "∇·E = 0 at a point means E = 0 there." No. Divergence measures net outflow, not field strength. A uniform field E = 1000 V/m everywhere has ∇·E = 0 and is far from zero. Sunlight in empty space has ∇·E = 0 and ∇·B = 0 at every point, yet the fields are present and carry energy. Zero divergence means no local source, not no field.

> **Misconception:** "Curl is about field lines being curved." Curved lines help, but curl is circulation per area. A field with straight lines whose magnitude varies sideways, like river flow faster in the middle, has curl: a paddle wheel off-centre spins. Conversely, a purely radial field with curved-looking geometry can have zero curl. Compute circulation, do not eyeball curvature.

## Worked checks

**Check 1 — divergence from a field.** Suppose E = (2.0 × 10⁵ x) x-hat V/m, with x in metres, in some region. ∇·E = ∂E_x/∂x = 2.0 × 10⁵ V/m². Then ρ = ε₀∇·E = 8.854 × 10⁻¹² × 2.0 × 10⁵ ≈ 1.8 × 10⁻⁶ C/m³. Positive charge density fills the region; E grows with x because more charge is enclosed as x increases. Units: ρ in C/m³, and ε₀ times V/m² is (C/(V·m)) × (V/m²) = C/m³. Correct.

**Check 2 — curl from a changing B.** A uniform B along z grows at ∂B/∂t = 0.50 T/s. Then ∇×E = −0.50 z-hat V/m². For a circular loop of radius 0.10 m in the xy-plane, Stokes: circulation = (∇×E)·area = −0.50 × π × 0.010 ≈ −0.016 V, matching Faraday's law from Topic 1 with A = πr². The differential and integral forms agree, as they must; they are the same law at different scales.

**Check 3 — current density from curl.** In a wire, suppose B circles the axis with B = (1.0 × 10⁻³ r) tesla at radius r in metres (inside a uniformly carrying conductor, B grows linearly with r). In cylindrical terms ∇×B along the axis is (1/r) d(rB)/dr = 2.0 × 10⁻³ T/m. Then J = (∇×B)/μ₀ = 2.0 × 10⁻³/(4π × 10⁻⁷) ≈ 1.6 × 10³ A/m², steady, so the displacement term is zero. Check against total current: for wire radius 0.010 m, I = Jπr² ≈ 1.6 × 10³ × 3.14 × 10⁻⁴ ≈ 0.50 A. And B at the surface = 1.0 × 10⁻⁵ T, while μ₀I/(2πr) = 4π × 10⁻⁷ × 0.50/(2π × 0.010) = 1.0 × 10⁻⁵ T. Consistent.

## Calculation exercises

1. E = (3.0 × 10⁴ y) y-hat V/m in a region. Find ∇·E and ρ there.
2. A region has uniform ρ = −2.0 × 10⁻⁶ C/m³. Find ∇·E. If E is radial and spherically symmetric about some centre, does |E| grow or shrink with r inside the region? (Use flux reasoning.)
3. B changes uniformly at ∂B/∂t = −2.0 T/s along z. Find ∇×E, and the EMF around a square loop of side 0.20 m in the xy-plane, with sign relative to counterclockwise circulation seen from +z.
4. In vacuum with no current, E along x changes at ∂E/∂t = 1.0 × 10¹² V/(m·s). Find the magnitude of ∇×B. Compare with μ₀J for J = 1.0 A/m².
5. A field F = (−y, x, 0) in units where coordinates are metres. Compute ∇·F and ∇×F. Describe the field pattern in words.
6. A field F = (x, y, z). Compute ∇·F and ∇×F. Which Maxwell source does this pattern resemble, E near charge or B near current?
7. Inside a charging capacitor gap, E is uniform and growing; J = 0. State ∇·E and ∇×B between the plates (away from edges), and reconcile ∇×B being nonzero with B varying across the gap as found in Topic 2.
8. Verify ∇·(∇×F) = 0 for F = (xy, yz, zx) by direct computation.

## Essay prompts

1. Explain divergence and curl to a shopkeeper using water flow: spring, drain, paddle wheel. Then say what ∇·B = 0 and ∇×E = −∂B/∂t mean in that language, and where the water analogy breaks down for fields in vacuum.
2. Integral form needs symmetry to compute; differential form works point by point but usually needs a computer. Give one problem suited to each, and explain what goes wrong if you force the wrong tool onto each.
3. "A field with zero divergence and zero curl everywhere in a region must be zero." Attack or defend, with an example. What extra information (sources elsewhere, boundaries) decides the actual field?

## Solutions

1. ∇·E = ∂E_y/∂y = 3.0 × 10⁴ V/m². ρ = ε₀ × 3.0 × 10⁴ ≈ 2.7 × 10⁻⁷ C/m³.
2. ∇·E = ρ/ε₀ = −2.0 × 10⁻⁶/8.854 × 10⁻¹² ≈ −2.3 × 10⁵ V/m². Negative divergence: E converges; for spherical symmetry flux through a sphere of radius r is Q_enc/ε₀ with Q_enc negative and growing in magnitude as r³, so E points inward with magnitude growing like r inside the uniform charge.
3. ∇×E = −∂B/∂t = +2.0 z-hat V/m². EMF = curl times area = 2.0 × 0.040 = +0.080 V, positive meaning counterclockwise from +z, acting to replace the decreasing B flux.
4. |∇×B| = μ₀ε₀ ∂E/∂t = 4π × 10⁻⁷ × 8.854 × 10⁻¹² × 1.0 × 10¹² ≈ 1.1 × 10⁻⁵ T/m. μ₀J for J = 1.0 A/m² is 1.26 × 10⁻⁶ T/m. The displacement term here is about nine times larger; fast-changing E rivals real current as a source of B curl.
5. ∇·F = ∂(−y)/∂x + ∂(x)/∂y = 0. ∇×F = (0, 0, ∂x/∂x − ∂(−y)/∂y) = (0, 0, 2). The field circulates around the z-axis like solid-body rotation: no sources, constant curl. This is the pattern of B inside a uniformly carrying wire, scaled.
6. ∇·F = 1 + 1 + 1 = 3. ∇×F = 0. Pure source pattern, no circulation: like E near positive charge density, never like B, whose divergence is always zero.
7. Between ideal plates E is uniform, so ∇·E = 0 (no charge in the gap; charge sits on plates, at the boundary). ∇×B = μ₀ε₀∂E/∂t, nonzero and uniform, pointing along the axis. B itself circles the axis and grows with r (Topic 2); a circling field whose magnitude grows with r has exactly this constant axial curl, as Check 3 showed. Nonzero curl does not require B to be large, only to vary in the right way.
8. ∇×F = (∂(zx)/∂y − ∂(yz)/∂z, ∂(xy)/∂z − ∂(zx)/∂x, ∂(yz)/∂x − ∂(xy)/∂y) = (−y, −z, −x). Divergence: ∂(−y)/∂x + ∂(−z)/∂y + ∂(−x)/∂z = 0. Confirmed.

## Summary

Differential form states Maxwell's laws at a point: ∇·E = ρ/ε₀, ∇·B = 0, ∇×E = −∂B/∂t, ∇×B = μ₀J + μ₀ε₀∂E/∂t. Divergence is source density; curl is circulation density; the divergence and Stokes theorems guarantee equivalence with integral form. You can now compute divergence and curl of simple fields, read each equation as a local statement, and use the identities ∇·(∇×F) = 0 and ∇×(∇f) = 0. Forward: Topic 5 applies integral laws to interfaces to get boundary conditions, the rules fields obey where materials meet.
