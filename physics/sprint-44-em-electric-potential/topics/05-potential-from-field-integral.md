# Topic 5 — Potential from the Field: The Integral

A surveyor who knows the slope at every step of a road can reconstruct the altitude change between its ends by adding slope times step length, with sign. Electrostatics has the same reconstruction: if E is known along a path, the potential difference between the endpoints is minus the integral of E along that path. This topic is the bridge from Gauss's law, which gives E for symmetric charge distributions, to potentials for those same distributions: line, sheet, plates, sphere.

The minus sign is the whole subtlety. Field points downhill in potential for a positive test charge, so moving with the field decreases V. Every calculation below is an exercise in respecting that sign and choosing a path where the integral is easy.

## The defining integral

Potential difference between points A and B is

$$ V_B − V_A = − ∫_A^B E · dl $$

where dl is a small displacement vector along the chosen path and the dot product picks out the component of E along the path. Derivation: work done by the field on charge q moving A to B is W = ∫ F · dl = q ∫ E · dl. Also W = −ΔU = −q(V_B − V_A). Cancel q. The result holds for any path, because the electrostatic field is conservative; if two paths gave different integrals, a charge taken around the closed loop would gain net energy from nothing. Equivalently, the line integral of E around any closed loop is zero in electrostatics. That statement will be revised when magnetic fields change with time, in the Faraday sprint; for static charges it is exact.

Path independence is a licence to choose the easiest path. Radial lines for point charges, straight perpendicular lines for sheets and plates, paths along equipotentials where E · dl = 0 for detours. Skilled problem solving here is path selection, not integral heroics.

> **Misconception:** "The integral must be evaluated along the actual trajectory of a charge." No. V_B − V_A is a property of endpoints and field. Any path gives the same integral. Choose the path that makes E simple, even if no charge would naturally travel it.

## Uniform field: the linear case

If E is uniform, the integral is E · (displacement), so

$$ ΔV = −E d cos θ $$

where d is displacement length and θ the angle between E and displacement. Moving with the field (θ = 0): ΔV = −Ed, potential drops. Moving against it: ΔV = +Ed. Moving perpendicular: ΔV = 0, motion along an equipotential, as Topic 4 required.

Example: E = 800 N/C uniform, displacement 0.050 m at 60 degrees to E. ΔV = −800 × 0.050 × 0.50 = −20 V. A charge of +2.0 μC making that move loses ΔU = qΔV = −4.0 × 10⁻⁵ J; the field does +4.0 × 10⁻⁵ J of work. Between parallel plates this gives V varying linearly across the gap, the equally spaced equipotentials of Topic 4.

## Point charge: recovering kQ/r

Take E = kQ/r² radially outward, path radial from r_A to r_B. Then E · dl = (kQ/r²) dr, and

$$ V_B − V_A = − ∫ kQ/r² dr = kQ(1/r_B − 1/r_A) $$

Setting A at infinity, V_A = 0, gives V(r) = kQ/r, Topic 3's formula, now derived rather than asserted. Note the mechanics: integral of 1/r² is −1/r, and the outer minus sign flips it again. Two sign flips, one correct result. Students who lose one flip get V = −kQ/r and predict positive charges attract test charges downhill; the limiting check, V positive near positive Q and vanishing at infinity, catches it instantly.

Numerical anchor: Q = +4.0 μC, moving from r = 0.10 m to r = 0.20 m: ΔV = kQ(1/0.20 − 1/0.10) = 8.99 × 10⁹ × 4.0 × 10⁻⁶ × (−5.0) ≈ −1.8 × 10⁵ V. Moving outward from a positive charge, potential falls, by a large amount because the starting point is close.

## Line, sheet, and plates from Gauss's law fields

Infinite line charge, linear density λ: E = 2kλ/r radially, from the Gauss sprint. Integrating from r_A to r_B:

$$ V_B − V_A = −2kλ ln(r_B/r_A) $$

The logarithm is the signature of a 1/r field. Note the reference problem: V cannot be set to zero at infinity, because ln r grows without bound as r increases; the infinite line has infinite total charge and infinite assembly energy. Choose a finite reference radius r₀ where V = 0, giving V(r) = −2kλ ln(r/r₀). Only differences are physical anyway. A coaxial cable is exactly this geometry with an outer conductor fixing the reference: potential between inner wire and shield is logarithmic in radii, which is why cable capacitance per metre depends on ln(b/a).

Infinite sheet, surface density σ: E = σ/(2ε₀) on each side, pointing away from the sheet for positive σ, constant in magnitude. Potential therefore varies linearly with distance from the sheet: V drops by E times distance travelled away from a positive sheet. Like the line, the infinite sheet cannot use infinity as reference; pick the sheet itself or a finite point. Real sheets are finite, and far away they look like point charges with V = kQ/r; the linear law is a near-field approximation, valid at distances small compared with sheet size.

Parallel plates with ±σ: E = σ/ε₀ between them, zero outside in the ideal model. Potential drops linearly from positive to negative plate, total ΔV = Ed across gap d. This is the capacitor relation in embryo: next sprint defines capacitance C = Q/ΔV and derives C = ε₀A/d from exactly this field and integral.

Conducting sphere: outside, E = kQ/r², so V = kQ/r as for a point charge. Inside, E = 0, so the integral from surface inward is zero and V stays at the surface value kQ/R. The integral definition makes the plateau automatic: no field, no change.

> **Misconception:** "V = 0 at infinity is a law of nature." It is a convention that works for finite total charge. Infinite lines and sheets break it, and circuit ground is a chosen node, not infinity. The law is ΔV = −∫E · dl; references are bookkeeping.

## Worked checks

**Check 1 — line charge.** λ = +20 nC/m. Potential change moving from r = 0.020 m to r = 0.080 m: ΔV = −2kλ ln(4) = −2 × 8.99 × 10⁹ × 20 × 10⁻⁹ × 1.386 ≈ −5.0 × 10² V. Moving away from a positive line, V falls. Magnitude check: E at 0.020 m is 2kλ/r ≈ 18,000 V/m, falling to 4500 V/m; average field times 0.060 m is of order 600 V. The logarithmic answer, 500 V, is in range.

**Check 2 — sheet.** σ = +2.0 μC/m², E = σ/(2ε₀) = 2.0 × 10⁻⁶/(1.77 × 10⁻¹¹) ≈ 1.13 × 10⁵ V/m. Moving 1.0 cm away from the sheet: ΔV = −E d ≈ −1130 V. Kilovolt drops over centimetres are normal near charged surfaces; compare air breakdown at 3 × 10⁶ V/m before trusting larger σ.

**Check 3 — non-uniform field given as a function.** Suppose E_x = 300/x V/m (x in metres) along the x-axis. From x = 0.10 m to x = 0.30 m: ΔV = −∫(300/x)dx = −300 ln 3 ≈ −330 V. Same logarithmic structure as the line charge, because the field has the same 1/x form. Recognising field forms is recognising integral forms.

## Calculation exercises

1. Uniform E = 800 N/C. Find ΔV for a displacement of 0.050 m (a) along E, (b) opposite E, (c) perpendicular to E, (d) at 60 degrees to E.
2. A charge of +2.0 μC moves 0.050 m at 60 degrees to a uniform E = 800 N/C. Find ΔU and field work.
3. Q = +4.0 μC. Find ΔV moving from r = 0.10 m to r = 0.20 m, and from r = 0.20 m to infinity.
4. Infinite line λ = +20 nC/m. Find ΔV from r = 0.020 m to r = 0.080 m. If V = 0 at r₀ = 0.10 m, find V at r = 0.020 m.
5. Infinite sheet σ = +2.0 μC/m². Find E, and ΔV moving 1.0 cm away from the sheet. What changes if σ is negative?
6. Parallel plates carry σ = ±2.5 μC/m², gap 5.0 mm. Find E between plates and ΔV across the gap. Which plate is at higher V?
7. Field along x-axis is E_x = 300/x V/m. Find ΔV from x = 0.10 m to x = 0.30 m, and the work an external agent does moving +1.0 μC slowly over that interval.
8. A conducting sphere radius 0.050 m carries Q = +1.0 μC. Using the integral, find V at the surface relative to infinity, V at the centre, and ΔV from surface to a point 0.15 m from the centre.

## Essay prompts

1. Derive ΔV = −∫E · dl from work and ΔU, and explain why path independence must hold in electrostatics. What would a nonzero closed-loop integral allow you to build, and why is that impossible?
2. Infinite line and sheet potentials cannot use infinity as reference. Explain why, what reference you would choose instead, and why no physical prediction suffers.
3. You know E everywhere from Gauss's law for a coaxial cable, a parallel-plate capacitor, and a charged sphere. Describe, for each, the easiest integration path to get ΔV, and why that path is legitimate.

## Solutions

1. (a) −40 V. (b) +40 V. (c) 0. (d) −20 V.
2. ΔV = −20 V. ΔU = 2.0 × 10⁻⁶ × (−20) = −4.0 × 10⁻⁵ J. Field work +4.0 × 10⁻⁵ J.
3. 0.10 to 0.20 m: ΔV ≈ −1.8 × 10⁵ V. 0.20 m to infinity: ΔV = −V(0.20) = −kQ/0.20 ≈ −1.8 × 10⁵ V. Equal drops, because 1/r halves each time r doubles.
4. ΔV ≈ −5.0 × 10² V. V(0.020) = −2kλ ln(0.020/0.10) = −359.6 × ln(0.20) ≈ +5.8 × 10² V relative to the reference radius.
5. E ≈ 1.13 × 10⁵ V/m away from sheet. ΔV ≈ −1130 V moving away. Negative σ: E points toward sheet; moving away is against E, ΔV = +1130 V.
6. E = σ/ε₀ = 2.5 × 10⁻⁶/8.85 × 10⁻¹² ≈ 2.82 × 10⁵ V/m. ΔV across gap = Ed ≈ 1410 V, positive plate higher.
7. ΔV = −300 ln 3 ≈ −330 V. External slow work W = ΔU = qΔV = 10⁻⁶ × (−330) = −3.3 × 10⁻⁴ J: the agent holds the charge back; the field does the positive work.
8. V_surface = kQ/R = 8.99 × 10⁹ × 10⁻⁶/0.050 ≈ 1.8 × 10⁵ V. Centre V is the same, E = 0 inside. At 0.15 m V = kQ/0.15 ≈ 6.0 × 10⁴ V, so ΔV surface to that point ≈ −1.2 × 10⁵ V.

## Summary

Potential difference is minus the line integral of E, path-independent in electrostatics, so choose the easiest path. Uniform fields give linear ΔV, point charges give kQ/r, lines give logarithms with a finite reference, sheets and plates give linear drops. You can now convert any Gauss-law field into a potential and handle reference choices honestly. Forward: Topic 6 runs the machine backwards, extracting E from V by differentiation, the gradient.
