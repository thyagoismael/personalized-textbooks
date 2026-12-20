# Topic 7 — Charged Disk and Sheet: When Field Stops Falling

Stand close to a large charged plastic sheet and move a centimetre away. The force on a test charge barely changes. Move a metre away from a small charged ball and force collapses by a hundredfold. Geometry decides falloff: point charge 1/r², line 1/r, sheet constant. That last result is the most important in applied electrostatics. It gives the uniform field between capacitor plates, the force holding powder coating to metal, and the field at a conductor surface. This topic derives it from the disk, honestly, with limits.

## Field of a uniformly charged disk on its axis

Disk radius R, uniform surface density σ, total charge Q = σπR². Field point on the axis at distance x from centre. Build the disk from rings: a ring of radius r and width dr has area 2πr dr, charge dq = σ2πr dr, and by Topic 6 contributes dE = k x dq/(r² + x²)^(3/2) along the axis. Integrate r from 0 to R. With substitution u = r² + x², the integral is elementary:

$$ E = (σ / (2 ε₀)) × [1 − x / √(x² + R²)] $$

directed away from the disk for positive σ, on either side, with direction flipping across the disk. Check limits, always. Far away, x >> R: expand x/√(x² + R²) ≈ 1 − R²/(2x²), bracket approaches R²/(2x²), so E approaches σR²/(4 ε₀ x²) = Q/(4π ε₀ x²) = kQ/x². Point charge recovered; the disk forgets its shape. Close to a large disk, x << R: x/√(x² + R²) approaches 0, bracket approaches 1, and

$$ E ≈ σ / (2 ε₀) $$

independent of x. The nearest patch of sheet dominates and looks infinite. Between these limits the bracket is the finite-size correction, same role as the fraction in the finite-line formula.

Numbers make the transition concrete. R = 0.10 m. At x = 0.010 m, bracket = 1 − 0.010/√(0.0001 + 0.010) = 1 − 0.0995 = 0.900. Field is 90 percent of the infinite-sheet value. At x = 0.10 m, equal to R, bracket = 1 − 0.707 = 0.293. At x = 1.0 m, bracket ≈ 0.00496, and point-charge formula takes over. Rule: within a tenth of the radius, sheet formula is good to about 10 percent; beyond several radii, point formula rules.

## Infinite sheet of charge

For an infinite sheet, or a large sheet near its centre away from edges,

$$ E = σ / (2 ε₀) $$

on each side, pointing away from the sheet if σ positive, toward it if negative, perpendicular to the sheet, same magnitude at all distances. The factor 2 is geometry: field escapes from both faces. Remember it, because a conductor surface gives σ/ε₀, twice as large, for a reason explained below. Confusing these two is the classic error of this topic.

Two parallel sheets, +σ and −σ, facing each other: between them fields add, E = σ/ε₀ pointing from positive to negative; outside, fields cancel, E ≈ 0, ignoring edges. That is the parallel-plate capacitor in one line. Real plates are finite, so edge **fringing** fields leak out near borders; design keeps plates large compared with separation so the uniform region dominates. Uniform E between plates is why charged particles there follow parabolic paths and why capacitor energy calculations, later node, are simple.

> **Misconception:** "A constant field with distance violates energy conservation; a charge would gain infinite energy." The infinite sheet is an idealisation with infinite total charge and energy. Real sheets are finite; field eventually falls as kQ/x², and total work to bring a charge from infinity is finite. Within the near region, work qEx grows linearly with x, exactly like gravitational potential energy mgh near Earth, another constant-field approximation with the same status.

## Conductor surface field

In electrostatic equilibrium, charge on a conductor resides on its surface, E inside the metal is zero, and just outside the surface E is perpendicular with magnitude

$$ E_surface = σ / ε₀ $$

where σ is local surface density. Why twice the sheet value? A small patch of surface contributes σ/(2 ε₀) on each side, like a sheet. The rest of the conductor's charge contributes another σ/(2 ε₀) outside, and cancels the patch's field inside, giving zero inside and σ/ε₀ outside. Gauss's law next node proves this in three lines; here, know the result and the factor-two story.

Consequences are practical. Where surface curves sharply, σ concentrates, so E is largest at points and edges: **corona discharge**, lightning rods, and electrostatic precipitators all exploit or suffer this. Air breaks down near 3 × 10⁶ N/C, setting a maximum σ on a conductor in air of σ_max = ε₀E_break ≈ 8.85 × 10⁻¹² × 3 × 10⁶ ≈ 2.7 × 10⁻⁵ C/m². A sphere of radius 5 cm then holds at most Q = σ4πr² ≈ 8.3 × 10⁻⁷ C before corona leaks charge. High-voltage equipment uses large smooth spheres and rounded electrodes precisely to keep σ, hence E, below breakdown.

> **Misconception:** "Sheet field σ/(2 ε₀) and conductor field σ/ε₀ contradict each other." They describe different arrangements. An insulating sheet has field on both sides, half the flux each way. A conductor has zero field inside, so all flux exits one side, doubling the outside field for the same σ. Same law, different boundary conditions.

## Worked checks

**Check 1 — sheet magnitude.** σ = 1.0 μC/m². E = σ/(2 ε₀) = 10⁻⁶/(2 × 8.85 × 10⁻¹²) ≈ 5.6 × 10⁴ N/C each side. Units: (C/m²)/(C²/(N·m²)) = N/C. Force on 1.0 nC test charge: 5.6 × 10⁻⁵ N. Compare point charge: to get this field 1 cm from a point charge needs Q = Er²/k ≈ 6.3 × 10⁻¹⁰ C. Sheets produce strong fields with modest densities because charge surrounds the field point on all sides.

**Check 2 — disk transition.** σ = 1.0 μC/m², R = 0.10 m, so Q = σπR² = 3.14 × 10⁻⁸ C. At x = 0.010 m, E = 5.65 × 10⁴ × 0.900 ≈ 5.1 × 10⁴ N/C. At x = 1.0 m, point formula E = kQ/x² = 282 N/C; disk formula bracket 0.00496 gives 5.65 × 10⁴ × 0.00496 ≈ 280 N/C. Agreement confirms both limits and the bracket arithmetic.

**Check 3 — capacitor plates.** Plates carry σ = ±2.0 μC/m². Between: E = σ/ε₀ = 2.0 × 10⁻⁶/8.85 × 10⁻¹² ≈ 2.26 × 10⁵ N/C from + to −. Outside: approximately zero. An electron between plates accelerates at a = eE/mₑ ≈ 4.0 × 10¹⁶ m/s². Work moving a proton across a 1.0 mm gap: W = qEd = 1.602 × 10⁻¹⁹ × 2.26 × 10⁵ × 10⁻³ = 3.6 × 10⁻¹⁷ J. Next node names Ed the voltage: 226 V across that gap.

## Calculation exercises

1. An infinite sheet has σ = −3.0 μC/m². Find E magnitude and direction on each side. Force on a proton near it?
2. Disk R = 0.20 m, σ = 2.0 μC/m². Find E on axis at x = 0.020 m, 0.20 m, and 2.0 m. Compare last with point-charge value.
3. Two large parallel sheets σ = +4.0 μC/m² and σ = −4.0 μC/m². Find E between and outside. Then both sheets +4.0 μC/m²: find E between and outside.
4. A conductor surface has σ = 1.0 × 10⁻⁵ C/m². Find E just outside and inside. What σ gives breakdown field 3 × 10⁶ N/C?
5. A metal sphere radius 0.10 m in air: maximum charge before surface field reaches breakdown? Use E_surface = kQ/r² or σ/ε₀, show they agree.
6. Disk R = 5.0 cm, Q = 20 nC uniform. Find σ, then E at x = 1.0 cm and x = 50 cm on axis.
7. Plates σ = ±1.0 μC/m², separation 2.0 mm. Find E between, force on electron, and work done by field moving electron from negative plate to positive plate. Sign care: electron moves toward positive plate.
8. A large charged sheet σ = 5.0 μC/m² hovers above a grounded plate; estimate field between sheet and plate treating plate as image sheet −σ. State approximation limits.

## Essay prompts

1. Point, line, sheet: 1/r², 1/r, constant. Explain the pattern by geometry and spreading, and predict falloff for field inside a uniformly charged sphere, qualitatively.
2. Why is conductor surface field σ/ε₀ while insulating sheet field is σ/(2 ε₀)? Explain with patch-plus-rest argument and with flux intuition.
3. Lightning rods are pointed, high-voltage terminals are smooth balls. Both choices follow from σ concentration at curvature. Explain the opposite goals.

## Solutions

1. E = |σ|/(2 ε₀) = 3.0 × 10⁻⁶/1.77 × 10⁻¹¹ ≈ 1.7 × 10⁵ N/C, toward sheet on both sides. Proton force F = eE ≈ 2.7 × 10⁻¹⁴ N toward sheet.
2. σ/(2 ε₀) = 1.13 × 10⁵ N/C. x = 0.020: bracket 1 − 0.020/√(0.0004 + 0.040) = 1 − 0.0995 = 0.900, E ≈ 1.02 × 10⁵ N/C. x = 0.20: bracket 1 − 0.707 = 0.293, E ≈ 3.3 × 10⁴ N/C. x = 2.0: bracket 1 − 2.0/√(4.04) = 1 − 0.995 = 0.00496, E ≈ 560 N/C. Point: Q = σπR² = 2.51 × 10⁻⁷ C, kQ/x² = 8.99 × 10⁹ × 2.51 × 10⁻⁷/4.0 ≈ 564 N/C. Agreement.
3. Opposite sheets: between E = σ/ε₀ = 4.0 × 10⁻⁶/8.85 × 10⁻¹² ≈ 4.5 × 10⁵ N/C from + to −; outside ≈ 0. Both positive: between, fields oppose and cancel, E ≈ 0; outside, fields add, E = σ/ε₀ ≈ 4.5 × 10⁵ N/C pointing away on each side. Superposition of sheet fields, nothing more.
4. Outside E = σ/ε₀ = 10⁻⁵/8.85 × 10⁻¹² ≈ 1.13 × 10⁶ N/C perpendicular; inside 0. Breakdown σ = ε₀ × 3 × 10⁶ ≈ 2.7 × 10⁻⁵ C/m².
5. E_surface = kQ/r² = 3 × 10⁶ gives Q = 3 × 10⁶ × 0.010/8.99 × 10⁹ ≈ 3.3 × 10⁻⁶ C. Via σ: σ_max = 2.7 × 10⁻⁵ C/m², Q = σ4πr² = 2.7 × 10⁻⁵ × 0.126 ≈ 3.4 × 10⁻⁶ C. Same within rounding, as required since σ/ε₀ = kQ/r² for a sphere.
6. σ = Q/(πR²) = 20 × 10⁻⁹/(7.85 × 10⁻³) = 2.55 × 10⁻⁶ C/m². σ/(2 ε₀) = 1.44 × 10⁵ N/C. x = 0.010: bracket 1 − 0.010/√(0.0001 + 0.0025) = 1 − 0.196 = 0.804, E ≈ 1.16 × 10⁵ N/C. x = 0.50: bracket 1 − 0.50/√(0.2525) = 1 − 0.995 = 0.00496, E ≈ 714 N/C. Point check kQ/x² = 8.99 × 10⁹ × 20 × 10⁻⁹/0.25 = 719 N/C.
7. E = σ/ε₀ = 1.13 × 10⁵ N/C from + plate to − plate. Electron force magnitude eE = 1.8 × 10⁻¹⁴ N toward positive plate. Work by field moving electron across 2.0 mm toward positive plate: W = Fd = 1.8 × 10⁻¹⁴ × 2.0 × 10⁻³ = 3.6 × 10⁻¹⁷ J positive. Field does work; electron gains kinetic energy if free.
8. Image sheet −σ below grounded plate: between sheet and plate fields add like capacitor, E ≈ σ/ε₀ = 5.0 × 10⁻⁶/8.85 × 10⁻¹² ≈ 5.6 × 10⁵ N/C toward plate; above sheet fields roughly cancel. Limits: sheet must be large compared with gap, edges ignored, plate ideal conductor. Real finite sheet fringes at edges.

## Summary

Disk on axis: E = (σ/(2 ε₀))[1 − x/√(x² + R²)], becoming point-like far away and sheet-like close up. Infinite sheet: E = σ/(2 ε₀) each side, constant with distance. Opposite sheets give uniform E = σ/ε₀ between plates and near zero outside. Conductor surface: E = σ/ε₀ outside, zero inside, concentrated at sharp curvature. You can now choose point, disk, or sheet formula by geometry ratio and explain the factor of two. Forward: Topic 8 returns to the dipole, now in an external field, for torque and energy.
