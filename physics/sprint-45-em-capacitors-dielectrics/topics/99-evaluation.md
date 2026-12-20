# Evaluation — PHYS-045 Capacitors and Dielectrics

Answer all questions. Show your working: setup, formula, substitution, result with units, and one check (units, magnitude, limiting case, or conservation). A correct number with no working earns partial credit at most. Convert prefixes (pF, nF, μF, mF) to farads before substituting, or show prefix cancellation explicitly. In every dielectric question, state first whether Q or V is held fixed. Constants: ε₀ = 8.85 × 10⁻¹² C²/(N·m²), e = 1.602 × 10⁻¹⁹ C, air breakdown field about 3.0 × 10⁶ V/m. This evaluation is the only part fed back into the system; it is a measurement, not a verdict. Partial mastery is normal data.

## Calculation questions

1. A 22 μF capacitor is charged to 15 V. Find the separated charge Q and the number of electrons transferred between plates. The supply voltage is then doubled; state the new C, Q, and stored-energy ratio (final/initial).
2. Parallel plates of area 0.040 m² are separated by 0.80 mm of air (treat as vacuum). Find C. Charged to 250 V, find Q, σ on the positive plate, and E between plates, checking E by two routes.
3. A coaxial cable (air dielectric) has inner radius a = 0.80 mm, outer radius b = 3.2 mm, length 5.0 m. Find total capacitance, charge at 80 V, and maximum field (at the inner surface). Compare maximum field with average field V/(b−a).
4. A spherical capacitor has inner radius a = 4.0 cm, outer radius b = 5.0 cm, vacuum gap. Find C and Q at 500 V. Compare C with the isolated inner sphere alone and explain the difference in one sentence.
5. Capacitors 4.0 μF, 6.0 μF, and 12 μF are in series across 36 V. Find C_eq, the charge on each, and the voltage across each. Verify voltages sum correctly.
6. Network: an 8.0 μF capacitor in series with a parallel pair of 6.0 μF and 10 μF, across 48 V. Find C_eq, charge and voltage for the 8.0 μF capacitor, voltage across the parallel pair, and charge on each parallel capacitor.
7. A flash capacitor is 150 μF charged to 360 V. Find stored energy U and Q. Discharge takes 0.80 ms; estimate average discharge power. If it was charged from a fixed 360 V supply through a resistor, how much work did the supply do, and where did the non-stored part go?
8. Parallel plates area A = 0.020 m² have field E = 2.0 × 10⁶ V/m between them in air, separation d = 1.0 mm. Find energy density u, attractive force between plates, voltage, and total stored energy (check by ½CV² or u × volume).
9. A linear dielectric κ = 6.0 fills a plate capacitor; field inside the dielectric is E = 3.0 × 10⁵ V/m. Find P, bound surface density σ_b, free surface density σ_free, and D.
10. An isolated (disconnected) vacuum capacitor C₀ = 120 pF is charged to 140 V. A dielectric slab κ = 3.5 is inserted to fill the gap. Find initial Q and U; final C, V, and U; and state where the energy difference went. Then state, without full recalculation, what final Q and U would be if instead a 140 V battery had stayed connected during insertion.
11. Series layers between plates: 0.40 mm air (κ ≈ 1) and 1.6 mm dielectric κ = 4.0. Find the maximum total voltage before the air layer reaches breakdown field 3.0 × 10⁶ V/m. At that voltage, find E in the dielectric, voltage across each layer, and D.
12. Two series dielectric layers, each 1.0 mm thick: κ₁ = 2.0, κ₂ = 8.0, total applied voltage 900 V, no free charge at the interface. Find D, E₁, E₂, voltage across each layer, and energy density in each layer.

## Essay questions

1. A dielectric slab is inserted into a capacitor in two scenarios: isolated (Q fixed) and battery-connected (V fixed). For each, state what happens to C, Q, V, E, and U, derive the changes from formulas, and account for all energy (field, battery, mechanical work). Why does the slab get pulled in at all, given the ideal field between plates is uniform?
2. Series capacitor strings and series insulation layers share a failure pattern: one element takes disproportionate stress. Explain both cases — unequal capacitance / leakage in a capacitor string, and an air void in solid insulation — using common-Q / common-D reasoning. Give the engineering countermeasure in each case.
3. "Capacitors will replace fuel tanks because they charge fast." Evaluate with numbers: energy density of an air-gap capacitor at breakdown, of a good film dielectric (κ = 2.2, E_max = 3 × 10⁸ V/m), and of petrol (about 3 × 10¹⁰ J/m³). Where is capacitor energy stored, and what vehicle roles do capacitors genuinely fill?
4. Distinguish free charge, bound charge, E, and D. What does flux of D count, what does flux of E count, what determines force on a test charge and breakdown, and in what kind of problem is D-first reasoning the right method versus useless bookkeeping?

## Self-report

Answer briefly and honestly; this guides the next sprint and is not graded for correctness.

- Which topic (1–8) was hardest, and what exactly was hard: the concept, the algebra, prefixes, integrals, or knowing whether Q or V was fixed?
- Which calculation question took longest, and where did you get stuck, if anywhere?
- Rate your confidence from 1 (guessing) to 5 (could teach it) for: geometry formulas (plate, cylinder, sphere); series/parallel networks; energy and energy density; dielectrics at fixed Q versus fixed V; D and layered dielectrics.
- Did any misconception box describe an error you actually held at the start? Which one?
- How long did the sprint take you, roughly, and were the topic sizes right for one sitting each?
