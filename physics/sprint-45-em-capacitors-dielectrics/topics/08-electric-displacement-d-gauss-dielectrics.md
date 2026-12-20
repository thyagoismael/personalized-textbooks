# Topic 8 — Electric Displacement D and Gauss's Law in Dielectrics

In Topic 7, layered dielectrics kept producing the same pattern: the field E jumps at an interface, the low-κ layer carries high E, and free charge on the plates seems to control something that stays continuous across layers. That something has a name: **electric displacement**, symbol **D**. This topic introduces D honestly — what it is, when it helps, and when it is only bookkeeping. Engineers meet D in finite-element software, insulation design, and sensor physics. Physicists meet it as half of Maxwell's equations in matter. Neither group should treat D as a second physical field pushing charges; force on a charge is still qE, always.

## Definition

D is defined by

$$ \mathbf{D} = \varepsilon_0 \mathbf{E} + \mathbf{P} $$

where P is polarisation from Topic 6. For a linear dielectric, P = χ_e ε₀E, so

$$ \mathbf{D} = (1 + \chi_e)\varepsilon_0 \mathbf{E} = \kappa \varepsilon_0 \mathbf{E} = \varepsilon \mathbf{E} $$

Units of D: C/m², same as P and σ. In vacuum P = 0 and D = ε₀E, a rescaling of E with no new content. In matter, D packages free-charge effects and material response into one vector whose flux has a clean law.

## Gauss's law for D

Gauss's law for E counts all charge: flux of E through a closed surface equals (Q_free + Q_bound)/ε₀. Bound charge can be rewritten through P: total bound charge inside a volume equals minus the outward flux of P through its surface (polarisation pointing out leaves negative bound charge inside, by the surface-charge picture of Topic 6). Substituting into Gauss's law and rearranging gives

$$ \text{flux of } \mathbf{D} \text{ through closed surface} = Q_{\text{free, enclosed}} $$

Only free charge appears. That is the point of D: you, the experimenter, control free charge with batteries and wires; bound charge is the material's internal response, and D's law hides it. In differential form (vector calculus sprint), divergence of D equals free charge density ρ_free.

Apply it to parallel plates with dielectric: a pillbox surface enclosing part of the positive plate gives D = σ_free between plates, uniform, pointing from positive to negative. Then E = D/(κ ε₀) = σ_free/(κ ε₀), recovering Topic 7. In layered series dielectrics with no free charge at the internal interface, D is the same in both layers (flux continuity), while E = D/(κ ε₀) differs by layer: E_air/E_diel = κ_diel/κ_air. Topic 7's field ratio is now a one-line consequence instead of a derivation each time.

> **Misconception:** "D is the real field and E is derived," or the reverse slogan war. Operationally: E determines force on charges and breakdown; D determines free-charge bookkeeping and interface continuity. In symmetric problems D is found first from free charge, then E from material relation. In asymmetric problems neither is trivial, and D does not magically solve geometry. Use each for what it counts.

## Boundary conditions (introductory)

At an interface between two dielectrics, two conditions govern fields, stated here without full derivation:

- Normal component of D jumps by free surface charge density at the interface: D₂_normal − D₁_normal = σ_free. With no free charge at a dielectric–dielectric interface, D_normal is continuous.
- Tangential component of E is continuous across the interface (electrostatic field is conservative; a loop integral argument gives this). E_normal generally jumps, because κ differs.

These conditions are what finite-element solvers enforce at every material boundary, and what insulation designers use to grade fields: choose layer permittivities so no layer exceeds its strength, remembering E is highest where κ is lowest for series (normal-field) geometry, while tangential-field geometry shares E and stresses materials by strength alone. Orientation of interface relative to field changes the design rule. That distinction — series versus parallel layers from Topic 7 — is exactly normal versus tangential.

A worked pattern: a dielectric sphere or slab in an external field distorts field lines; D lines begin and end only on free charge, E lines also on bound charge. Drawing both clarifies which charges you placed and which the material supplied. In capacitor diagrams, D lines run plate to plate uninterrupted through dielectric; E lines partially terminate on bound surface charge. Same device, two accountings.

## When D helps and when it does not

D helps when free charge distribution is known and symmetry lets flux give D directly: plates, coax with dielectric, spherical layers, layered insulation. Then E = D/ε in each region, integrate for V, get C. Example: coax a to b filled with κ dielectric: D(r) = Q/(2πLr) from free charge alone, E = D/(κ ε₀), V integral gives C = 2πκ ε₀L/ln(b/a). The κ appears once, in the E step.

D does not help when free charge distribution itself depends on geometry in a complicated way — oddly shaped electrodes, partial dielectric with fringing, nonlinear ferroelectric where ε depends on E and history. Then numerical field solving is the tool, with D and E boundary conditions inside the solver. Knowing the limits of a method is part of knowing the method. Also, for nonlinear or hysteretic materials D = εE with constant ε is false; D = ε₀E + P remains the definition, with P a complicated function. Ferroelectric capacitors and piezoelectric sensors live in that regime.

Energy density in linear dielectric generalises to u = ½D·E = ½κ ε₀E², consistent with Topic 7's u_max. In nonlinear material, u is the integral of E dD along the charging path, and hysteresis loop area is loss per cycle — the same mathematics as magnetic hysteresis later.

## Worked checks

**Check 1 — plate values.** Plates with σ_free = 10 μC/m², dielectric κ = 5.0. D = σ_free = 10 μC/m² between plates. E = D/(κ ε₀) = 10 × 10⁻⁶/(5.0 × 8.85 × 10⁻¹²) ≈ 2.3 × 10⁵ V/m. P = D − ε₀E = 10 μC/m² − 2.0 μC/m² = 8.0 μC/m², matching σ_b = σ_free(1 − 1/κ) = 8.0 μC/m². All three accountings agree.

**Check 2 — two series layers.** Layer 1: κ₁ = 2.0, thickness 1.0 mm. Layer 2: κ₂ = 6.0, thickness 1.0 mm. Applied V = 800 V. D common: V = D/(ε₀) × (d₁/κ₁ + d₂/κ₂) = (D/ε₀)(0.0010/2 + 0.0010/6) = (D/ε₀)(6.67 × 10⁻⁴). So D = 800 × 8.85 × 10⁻¹²/(6.67 × 10⁻⁴) ≈ 1.06 × 10⁻⁵ C/m². E₁ = D/(κ₁ε₀) ≈ 6.0 × 10⁵ V/m, V₁ = 600 V. E₂ = D/(κ₂ε₀) ≈ 2.0 × 10⁵ V/m, V₂ = 200 V. Sum 800 V. Low-κ layer takes triple field and voltage.

**Check 3 — spherical layers.** Inner sphere a = 2.0 cm, dielectric κ = 4.0 from a to b = 4.0 cm, then vacuum outside to distant ground, free charge Q = 10 nC on inner sphere. D(r) = Q/(4πr²) everywhere outside a (free charge only). E in dielectric: D/(4ε₀); in vacuum: D/ε₀. Voltage of inner sphere: integral a to b of Q/(4π × 4ε₀r²) dr plus integral b to infinity of Q/(4πε₀r²) dr = (Q/(4πε₀))[(1/4)(1/a − 1/b) + 1/b] = (90)[(0.25)(50 − 25) + 25] = 90 × 31.25 ≈ 2800 V. Capacitance to infinity C = Q/V ≈ 3.6 pF. Without dielectric it was 2.2 pF (4π ε₀a); partial dielectric raised it, but vacuum region still limits. D-first method handled a mixed region cleanly.

## Calculation exercises

1. In a κ = 3.0 dielectric, E = 4.0 × 10⁵ V/m. Find D and P.
2. Plates σ_free = 6.0 μC/m², κ = 2.5 filling gap. Find D, E, P, σ_b.
3. Vacuum region E = 1.0 × 10⁶ V/m. Find D. A κ = 10 dielectric has the same D: find its E.
4. Series layers: κ₁ = 1 (air) 0.50 mm, κ₂ = 5.0 1.5 mm, V = 2000 V total. Find D, E in each, V across each.
5. Coax a = 1.0 mm, b = 4.0 mm, κ = 2.3, L = 1.0 m. Find C using D-method reasoning, and D at r = 2.0 mm when Q = 40 nC.
6. Interface with no free charge: D_normal = 8.0 μC/m² on both sides; κ₁ = 2.0, κ₂ = 8.0. Find E_normal each side.
7. Energy density: κ = 4.0, E = 5.0 × 10⁵ V/m. Find u using ½κ ε₀E² and using ½DE; confirm agreement.
8. A parallel-plate capacitor κ = 6.0, A = 0.010 m², d = 1.0 mm, V = 100 V. Find C, Q_free, D, E, P.

## Essay prompts

1. Explain what D counts and what E counts, to a colleague who says D is "just εE, so it adds nothing." Give a layered-dielectric example where D-first reasoning prevents an error.
2. Field lines: sketch in words D lines and E lines for a dielectric-filled plate capacitor. Where does each start and end, and why do the pictures differ?
3. State the two interface conditions and explain the design consequence: why series insulation grading cares about κ ratios while tangential-field insulation cares mainly about dielectric strength.

## Solutions

1. D = κ ε₀E = 3.0 × 8.85 × 10⁻¹² × 4.0 × 10⁵ ≈ 1.06 × 10⁻⁵ C/m². P = D − ε₀E ≈ 1.06 × 10⁻⁵ − 3.5 × 10⁻⁶ ≈ 7.1 × 10⁻⁶ C/m².
2. D = σ_free = 6.0 μC/m². E = D/(κ ε₀) = 6.0 × 10⁻⁶/(2.5 × 8.85 × 10⁻¹²) ≈ 2.7 × 10⁵ V/m. σ_b = P = σ_free(1 − 1/κ) = 6.0 × 0.60 = 3.6 μC/m².
3. D = ε₀E = 8.85 × 10⁻⁶ C/m². In κ = 10: E = D/(10ε₀) = 1.0 × 10⁵ V/m. Same D, field divided by κ.
4. V = (D/ε₀)(d₁/κ₁ + d₂/κ₂) = (D/ε₀)(0.00050 + 0.00030) = (D/ε₀)(8.0 × 10⁻⁴) = 2000. D = 2000 × 8.85 × 10⁻¹²/(8.0 × 10⁻⁴) ≈ 2.2 × 10⁻⁵ C/m². E_air = D/ε₀ ≈ 2.5 × 10⁶ V/m, V_air = 1250 V. E_diel = D/(5ε₀) ≈ 5.0 × 10⁵ V/m, V_diel = 750 V. Air layer near breakdown despite being thinner.
5. C = 2πκ ε₀L/ln(b/a) = 2.3 × 40 pF ≈ 92 pF (vacuum value 40 pF/m from Topic 3). D(r) = Q/(2πLr) = 40 × 10⁻⁹/(2π × 1.0 × 0.0020) ≈ 3.2 × 10⁻⁶ C/m², independent of κ.
6. E₁ = D/(κ₁ε₀) = 8.0 × 10⁻⁶/(2.0 × 8.85 × 10⁻¹²) ≈ 4.5 × 10⁵ V/m. E₂ = 8.0 × 10⁻⁶/(8.0 × 8.85 × 10⁻¹²) ≈ 1.1 × 10⁵ V/m. D continuous, E jumps by κ ratio.
7. u = ½ × 4.0 × 8.85 × 10⁻¹² × 2.5 × 10¹¹ ≈ 4.4 J/m³. D = κ ε₀E ≈ 1.77 × 10⁻⁵ C/m². ½DE = ½ × 1.77 × 10⁻⁵ × 5.0 × 10⁵ ≈ 4.4 J/m³. Agreement.
8. C = κ ε₀A/d = 6.0 × 8.85 × 10⁻¹² × 0.010/0.0010 ≈ 5.3 × 10⁻¹⁰ F = 530 pF. Q = CV = 53 nC. D = σ_free = Q/A = 5.3 μC/m². E = V/d = 1.0 × 10⁵ V/m. P = D − ε₀E = 5.3 − 0.885 ≈ 4.4 μC/m².

## Summary

D = ε₀E + P, and for linear dielectrics D = κ ε₀E. Flux of D counts only enclosed free charge, so in symmetric geometry D follows from free charge first, then E = D/(κ ε₀) region by region. D_normal is continuous across charge-free interfaces; E_tangential is continuous; E_normal jumps with κ. Energy density is u = ½DE in linear material. You can now solve layered and curved dielectric problems systematically and state D's limits for nonlinear or asymmetric cases. Forward: the next nodes leave electrostatics for magnetic fields (em-magnetic-fields), where moving charge creates a second field and capacitors become circuit elements in time-varying systems.
