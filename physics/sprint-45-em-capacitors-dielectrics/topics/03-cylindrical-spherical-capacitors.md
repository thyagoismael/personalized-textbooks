# Topic 3 — Cylindrical and Spherical Capacitors

A coaxial cable — the round cable feeding a television antenna or a laboratory oscilloscope — is a capacitor whether you want it or not: a central wire, an insulating layer, and an outer braided shield. Every metre of it has capacitance between core and shield, and that capacitance loads the signal. A high-voltage bushing, a spark plug, and a Van de Graaff terminal are also curved-geometry capacitors. Flat plates gave a uniform field and a one-line derivation. Curved geometry gives a field that varies with radius, so the method matters more than the final formulas: find E(r) from Gauss's law, integrate E to get V, then divide Q by V. That three-step method works for any symmetric geometry, and this topic is where you practise it until it is automatic.

## The general method

For any two-conductor system with enough symmetry:

- Put charge +Q on the inner (or one) conductor, −Q on the other.
- Use Gauss's law to find E in the gap as a function of position.
- Compute V as the line integral of E from one conductor to the other (magnitude).
- Capacitance is C = Q/V. Q should cancel; if it does not, you made an algebra error, because C is a property of geometry and material.

Keep the sign discipline simple: work with magnitudes, state directions in words. The potential decreases in the direction of E, from positive conductor to negative.

## Cylindrical capacitor (coaxial cable)

Consider a long solid cylinder of radius a carrying charge +Q, surrounded by a coaxial cylindrical shell of radius b > a carrying −Q, length L, with L much larger than b so end effects are ignored. By symmetry E is radial. Gauss's law with a coaxial cylindrical surface of radius r (a < r < b) gives E × (2π r L) = Q/ε₀, so

$$ E(r) = Q/(2\pi \varepsilon_0 L r) $$

pointing radially outward. The field falls as 1/r: strongest at the inner surface, weakest at the outer. This concentration at small radius is why high-voltage design avoids thin wires and sharp points — the field there reaches breakdown first.

Voltage is the integral from a to b:

$$ V = \int_a^b E\,dr = (Q/(2\pi \varepsilon_0 L)) \ln(b/a) $$

where ln is the natural logarithm. Therefore

$$ C = 2\pi \varepsilon_0 L / \ln(b/a), \qquad C/L = 2\pi \varepsilon_0 / \ln(b/a) $$

Capacitance per unit length is the useful cable specification. For a = 1.0 mm, b = 4.0 mm in vacuum or air: ln(4) = 1.386, so C/L = 2π × 8.85 × 10⁻¹²/1.386 ≈ 4.0 × 10⁻¹¹ F/m = 40 pF/m. Real coax with solid polyethylene dielectric (κ ≈ 2.3) gives roughly 90–100 pF/m, matching catalogue values. Note the logarithm: doubling b does not halve C; geometry enters weakly once the ratio is large. To raise C substantially you must bring b close to a, making ln(b/a) small.

Limiting case check: thin gap, b = a + d with d much smaller than a. Then ln(b/a) = ln(1 + d/a) ≈ d/a, and C ≈ 2π ε₀ L a/d = ε₀ × (2π a L)/d = ε₀A/d, the parallel-plate result with A the inner surface area. Curved geometry reduces to flat geometry when the gap is thin. If a derived formula fails such a limit, it is wrong.

> **Misconception:** "Use C = ε₀A/d for coax, with A the shield area and d = b − a." That is only the thin-gap approximation. When b is several times a, the field varies strongly across the gap and the logarithm is required. The approximation error is not a few percent in general; check the ratio d/a before using it.

## Spherical capacitor

Two concentric conducting spheres, inner radius a with +Q, outer radius b with −Q. Gauss's law gives, for a < r < b,

$$ E(r) = Q/(4\pi \varepsilon_0 r^2) $$

radially outward, exactly as for a point charge Q at the centre (the outer shell contributes no field inside itself). Integrating from a to b:

$$ V = (Q/(4\pi \varepsilon_0))(1/a - 1/b) = (Q/(4\pi \varepsilon_0))(b-a)/(ab) $$

so

$$ C = 4\pi \varepsilon_0 \, ab/(b-a) $$

Check the limits. As b grows without bound, ab/(b−a) approaches a, and C approaches 4π ε₀ a, the isolated sphere of Topic 1. Correct: a distant outer conductor is infinity. As the gap d = b − a becomes thin compared with a, ab ≈ a², so C ≈ 4π ε₀ a²/d = ε₀A/d with A = 4πa², again the parallel-plate limit. Both limits work, which is strong evidence the formula is right.

Numbers: a = 5.0 cm, b = 6.0 cm. C = 4π ε₀ × (0.050 × 0.060)/(0.010) = 1.11 × 10⁻¹⁰ × 0.30 ≈ 3.3 × 10⁻¹¹ F = 33 pF. The isolated inner sphere alone would be 5.6 pF; bringing a grounded shell 1 cm away multiplies capacitance by about six. Proximity of the return conductor is the whole game, in every geometry.

## Where the field is worst

In both curved geometries E is largest at the smallest radius: E_max = E(a). Breakdown therefore starts at the inner conductor surface. For a given voltage and outer radius, there is an optimum inner radius that minimises E_max; too thin a wire concentrates field, too thick leaves too little gap. Power engineering uses this optimisation in cable and bushing design, and grades insulation in layers to spread the field. You do not need the optimisation formula here; you need the instinct: curvature concentrates field, and E(a), not V/(b−a), decides breakdown in curved geometry. V/(b−a) is only the average field.

The same instinct explains lightning rods and corona: sharp points have tiny radius of curvature, enormous local E, and ionise air. It also explains why high-voltage terminals are smooth spheres and toroids. Geometry is field control.

## Worked checks

**Check 1 — coax voltage and field.** Coax a = 0.50 mm, b = 2.0 mm, air dielectric, charged to 100 V. C/L = 2π ε₀/ln(4) ≈ 40 pF/m as before (ratio is what matters). Charge per metre: Q/L = (C/L)V = 4.0 nC/m. Maximum field at r = a: E(a) = (Q/L)/(2π ε₀ a) = 4.0 × 10⁻⁹/(2π × 8.85 × 10⁻¹² × 5.0 × 10⁻⁴) ≈ 1.4 × 10⁵ V/m. Average field V/(b−a) = 100/0.0015 ≈ 6.7 × 10⁴ V/m. The peak is about twice the average. Designing from the average would understate the stress by a factor of two.

**Check 2 — spherical, two routes.** a = 2.0 cm, b = 4.0 cm, Q = 10 nC. C = 4π ε₀ × (0.020 × 0.040)/(0.020) = 1.11 × 10⁻¹⁰ × 0.040 ≈ 4.4 pF. V = Q/C = 10 × 10⁻⁹/(4.4 × 10⁻¹²) ≈ 2.3 × 10³ V. Direct integral: V = (Q/(4π ε₀))(1/a − 1/b) = (10 × 10⁻⁹/(1.11 × 10⁻¹⁰)) × (50 − 25) = 90 × 25 = 2250 V. Agreement confirms both algebra and arithmetic.

**Check 3 — thin-gap limit numerically.** Cylinder a = 10 mm, b = 10.1 mm, L = 1.0 m. Exact: C = 2π ε₀/ln(1.01) = 5.56 × 10⁻¹¹/0.00995 ≈ 5.6 nF. Plate approximation: ε₀ × 2πaL/d = 8.85 × 10⁻¹² × 0.0628/0.0001 ≈ 5.6 nF. Same to the precision shown, because d/a = 0.01. The limit is not decoration; it is a working approximation with a known domain.

## Calculation exercises

1. Coax with a = 1.0 mm, b = 3.0 mm, air dielectric. Find C/L in pF/m.
2. A coaxial cable has C/L = 100 pF/m and length 10 m, charged to 50 V (core positive). Find total C and Q.
3. Spherical capacitor a = 3.0 cm, b = 5.0 cm. Find C. Compare with the isolated inner sphere.
4. Spherical capacitor a = 10 cm, b = 11 cm, charged to 1000 V. Find C and Q.
5. Coax a = 2.0 mm, b = 8.0 mm, L = 2.0 m, Q = 80 nC on the core. Find C, V, and E at the core surface.
6. Show numerically: cylinder a = 5.0 mm, b = 15 mm, L = 1.0 m. Compute exact C and the plate approximation ε₀(2πaL)/(b−a). State the percentage error and why it is large.
7. A spherical capacitor must have C = 100 pF with inner radius a = 4.0 cm. Solve for b. (Hint: rearrange C = 4π ε₀ ab/(b−a).)
8. Coax a = 1.0 mm, b = 4.0 mm in air, breakdown field 3.0 × 10⁶ V/m at the core surface. Find the maximum voltage. Compare with the naive estimate E_max × (b−a).

## Essay prompts

1. Why does a thin wire inside a large tube break down at lower voltage than a thicker wire with the same outer tube and the same gap material? Answer with E(r), not with slogans about sharpness.
2. "Capacitance per metre of coax is a nuisance specification." Argue both sides: when does it hurt, and when is a known, controlled C/L exactly what an engineer wants?
3. Explain how the isolated-sphere and parallel-plate formulas are both contained in the spherical-capacitor formula. Why is checking limits a stronger test than checking one numerical case?

## Solutions

1. ln(3) = 1.099. C/L = 2π × 8.85 × 10⁻¹²/1.099 ≈ 5.1 × 10⁻¹¹ F/m = 51 pF/m.
2. C = 100 pF/m × 10 m = 1.0 nF. Q = CV = 1.0 × 10⁻⁹ × 50 = 50 nC.
3. C = 4π ε₀ × (0.030 × 0.050)/(0.020) = 1.11 × 10⁻¹⁰ × 0.075 ≈ 8.3 pF. Isolated: 4π ε₀ × 0.030 ≈ 3.3 pF. The nearby shell multiplies C by about 2.5.
4. C = 4π ε₀ × (0.10 × 0.11)/(0.010) = 1.11 × 10⁻¹⁰ × 1.1 ≈ 1.2 × 10⁻¹⁰ F = 120 pF. Q = CV ≈ 1.2 × 10⁻⁷ C = 120 nC.
5. C = 2π ε₀ × 2.0/ln(4) ≈ 8.0 × 10⁻¹¹ F = 80 pF. V = Q/C = 80 × 10⁻⁹/(80 × 10⁻¹²) = 1000 V. E(a) = Q/(2π ε₀ L a) = 80 × 10⁻⁹/(2π × 8.85 × 10⁻¹² × 2.0 × 0.0020) ≈ 3.6 × 10⁵ V/m.
6. Exact: C = 2π ε₀ × 1.0/ln(3) ≈ 51 pF. Approximation: 8.85 × 10⁻¹² × 2π × 0.0050 × 1.0/0.010 ≈ 28 pF. Error about −45%. Here d/a = 2, far from the thin-gap domain; the field varies by factor 3 across the gap.
7. C/(4π ε₀) = ab/(b−a). Left side: 100 × 10⁻¹²/(1.11 × 10⁻¹⁰) = 0.90 m. So 0.90(b − 0.040) = 0.040b, giving 0.86b = 0.036, b ≈ 0.042 m = 4.2 cm. A 2 mm gap. Plausible: large C needs small gap.
8. E(a) = V/(a ln(b/a)) (combining the formulas). So V_max = E_max a ln(b/a) = 3.0 × 10⁶ × 0.0010 × 1.386 ≈ 4200 V. Naive: 3.0 × 10⁶ × 0.0030 = 9000 V, more than double. Average-field design overstates the rating dangerously.

## Summary

Curved capacitors follow one method: Gauss's law for E(r), integrate for V, divide Q by V. Cylinder: C = 2π ε₀L/ln(b/a). Sphere: C = 4π ε₀ab/(b−a). Both reduce to ε₀A/d for thin gaps, and the spherical formula reduces to 4π ε₀a for a distant outer shell. Field peaks at the smallest radius, so breakdown is decided there, not by the average field. You can now compute coax capacitance per metre, spherical capacitance, peak fields, and judge when the plate approximation is legitimate. Forward: Topic 4 combines capacitors in series and parallel, where the same conservation and common-voltage ideas from Topic 1 become network rules.
