# Topic 7 — Dielectric in a Capacitor, and Breakdown

Slide a slab of glass between the plates of a charged, disconnected capacitor and the voltage falls. Connect the same capacitor to a battery, slide the slab in, and extra charge flows from the battery while voltage stays put. Same slab, same capacitor, opposite observations — because in one case Q is fixed and in the other V is fixed. This topic is the disciplined bookkeeping of that difference, plus the limit that ends all dielectric design: **breakdown**, the field at which the insulator stops insulating. Master the fixed-Q versus fixed-V table and half the errors in electrostatics disappear.

## Capacitance with a dielectric

Fill the gap of a parallel-plate capacitor completely with linear dielectric κ. Bound charge σ_b = σ_free(1 − 1/κ) opposes the free-charge field, so net field is E = (σ_free − σ_b)/ε₀ = σ_free/(κ ε₀). At fixed free charge, E and therefore V = Ed fall by factor κ. Since C = Q/V with Q fixed, capacitance rises by κ:

$$ C = \kappa \varepsilon_0 A/d = \kappa C_0 $$

where C₀ is the vacuum capacitance. The same factor κ multiplies cylindrical and spherical formulas: C = 2πκ ε₀L/ln(b/a), C = 4πκ ε₀ab/(b−a), when dielectric fills the gap uniformly. Permittivity ε = κ ε₀ simply replaces ε₀ in geometry formulas. That replacement is valid for uniform linear dielectric filling the field region; partial filling needs the network methods below.

## Fixed Q versus fixed V: the table

Insert dielectric (κ > 1) into an initially vacuum capacitor. Two scenarios:

| Quantity | Isolated, Q fixed | Battery connected, V fixed |
|---|---|---|
| C | × κ | × κ |
| Q (free) | unchanged | × κ |
| V | ÷ κ | unchanged |
| E in gap | ÷ κ | unchanged |
| U | ÷ κ | × κ |

Derive each cell, do not memorise blindly. Isolated: Q fixed, C up by κ, V = Q/C down by κ, E = V/d down by κ, U = Q²/(2C) down by κ. The lost field energy does mechanical work pulling the slab in (fringing field at the slab edge exerts the force; energy bookkeeping gives its size without computing fringing). Connected: V fixed, C up by κ, Q = CV up by κ (battery supplies charge), E = V/d unchanged, U = ½CV² up by κ. Battery work is V × ΔQ = V × (κ−1)C₀V; stored energy gain is ½(κ−1)C₀V²; the other half of battery work does the mechanical pulling-in work if insertion is slow, or becomes kinetic energy and heat if the slab slams in. Energy accounts balance in both scenarios, with different payers.

Removing the dielectric reverses everything and requires external work against the attraction. A variable capacitor or electrostatic generator exploits exactly this: charge at high C, pull dielectric (or plates) apart at fixed Q, voltage rises, discharge at high V. Wimshurst machines and Van de Graaff generators are mechanical work converted to electrical energy through changing capacitance.

> **Misconception:** "Inserting a dielectric always increases stored energy because capacitance increases." At fixed Q, U = Q²/(2C) decreases. At fixed V, U = ½CV² increases. The formula you choose must match what the circuit holds fixed. This single error, in both directions, is the most tested trap in the subject.

## Partial filling: series and parallel layers

Dielectric filling only part of the gap reduces to Topic 4 networks. Two clean cases:

- **Half the area** filled (slab covering half the plates, full thickness): two capacitors in parallel, C = (ε₀(A/2)/d) + (κ ε₀(A/2)/d) = C₀(1 + κ)/2.
- **Half the thickness** filled (slab spanning full area, half the gap): two capacitors in series, 1/C = d/(2κ ε₀A) + d/(2ε₀A), giving C = C₀ × 2κ/(κ + 1).

For κ = 4: area-half gives 2.5C₀; thickness-half gives 1.6C₀. In the thickness case, field in the air layer is κ times field in the dielectric layer (same free-charge displacement, Topic 8), so the air gap breaks down first. A thin air void inside solid insulation is therefore the classic failure site: partial discharge in the void erodes material until full breakdown. Cable and transformer insulation engineering is largely void elimination. Remember the pattern: in series layers, the low-κ layer takes the high field.

General rule: layers side by side (same V) add as parallel; layers stacked along the field (same Q, same D) add as series.

## Breakdown and dielectric strength

Every dielectric has a **dielectric strength** E_max: the field above which it conducts catastrophically — avalanche ionisation in gases, molecular damage and carbonised paths in solids, bubble and streamer formation in liquids. Typical orders of magnitude (real values vary with thickness, purity, temperature, duration, and defects; treat as guidance, not guarantees):

| Material | κ (approx.) | E_max (MV/m, approx.) |
|---|---|---|
| Air (1 atm) | 1.0006 | 3 |
| Paper (dry) | 3–4 | 10–20 |
| Glass | 5–10 | 10–30 |
| Mica | 5–7 | 100–200 |
| Polypropylene film | 2.2 | 200–400 (thin film) |
| Ceramic (typical) | 10–100 | 10–30 |

Maximum voltage for a plate capacitor: V_max = E_max d. Maximum energy density: u_max = ½κ ε₀E_max². Note E_max enters squared: a material with modest κ but huge strength (polypropylene film) beats high-κ weak material for energy storage. Compute: polypropylene κ = 2.2, E_max = 3 × 10⁸ V/m gives u_max ≈ ½ × 2.2 × 8.85 × 10⁻¹² × 9 × 10¹⁶ ≈ 8.8 × 10⁵ J/m³. Air gives 40 J/m³. Film capacitors reach toward a megajoule per cubic metre of dielectric — still far below petrol, but enough for pulsed power in compact volume. Real designs derate: operate at a fraction of E_max to allow for defects, ageing, temperature, and voltage transients. A capacitor run at its rated voltage in a hot enclosure with ripple current ages fast; datasheet lifetime curves quantify this.

Breakdown is often irreversible in solids (a punctured film may self-heal if metallisation vaporises around the fault, a designed feature of metallised film capacitors) and self-restoring in gases and liquids if energy is limited. Lightning is air breakdown at planetary scale: field exceeds strength, a conducting channel forms, stored field energy dumps as heat, light, and thunder.

## Worked checks

**Check 1 — isolated insertion.** C₀ = 100 pF charged to 200 V, disconnected. Q = 20 nC, U = ½ × 100 × 10⁻¹² × 40,000 = 2.0 μJ. Insert κ = 5 slab: C = 500 pF, V = Q/C = 40 V, U = Q²/(2C) = 0.40 μJ. Energy fell by factor 5; 1.6 μJ of mechanical work was available pulling the slab in. If you restrained the slab and let it in slowly, you extracted that work.

**Check 2 — connected insertion.** Same capacitor on a 200 V battery. Insert κ = 5: C = 500 pF, Q rises to 100 nC, U = ½ × 500 × 10⁻¹² × 40,000 = 10 μJ. Battery supplied ΔQ = 80 nC at 200 V, work 16 μJ. Stored gain 8 μJ; other 8 μJ mechanical. Accounts balance.

**Check 3 — layered gap.** Plates d = 2.0 mm, half air, half κ = 4 dielectric (each 1.0 mm), applied V = 1000 V. Series layers: field ratio E_air/E_diel = κ = 4. Voltages: V_air + V_diel = 1000, with V_air = 4V_diel (equal thickness), so V_diel = 200 V, V_air = 800 V. E_air = 800/0.0010 = 8.0 × 10⁵ V/m, below air breakdown but carrying 80% of voltage in half the gap. Raise total to 4000 V and air layer reaches 3.2 × 10⁶ V/m: breakdown in the void, not the solid.

## Calculation exercises

1. A plate capacitor C₀ = 50 pF (vacuum) is filled with κ = 3.0 dielectric. Find C.
2. Isolated capacitor C₀ = 200 pF at 100 V; insert κ = 4.0 slab. Find final C, V, Q, U, and initial U.
3. Same capacitor held at 100 V by a battery during insertion. Find final C, Q, U, and battery work.
4. Half-area filling, κ = 6.0, C₀ = 80 pF. Find C.
5. Half-thickness filling, κ = 6.0, C₀ = 80 pF. Find C. Compare with exercise 4.
6. A film capacitor dielectric: κ = 2.2, thickness 5.0 μm, E_max = 3.0 × 10⁸ V/m. Find V_max for one layer and u_max.
7. Air-gap plates d = 0.50 mm. Find V_max using E_max = 3.0 × 10⁶ V/m. A κ = 5 solid of same thickness has E_max = 2.0 × 10⁷ V/m: find its V_max and ratio of u_max values.
8. Layers: 1.0 mm air in series with 2.0 mm κ = 3.0 dielectric, total V = 3000 V. Find E in each layer and voltage across each. (Same D; E_air = κE_diel.)

## Essay prompts

1. A student inserts a dielectric into an isolated capacitor and announces energy increased because C increased. Correct the error fully, with formulas and the mechanical-work account. Then state the scenario where energy does increase and who pays.
2. Explain why a tiny air void inside solid insulation is more dangerous than the solid itself, using series-layer fields. How does partial discharge turn a void into full failure over time?
3. Compare polypropylene film and a high-κ ceramic for pulsed energy storage using u_max = ½κ ε₀E_max². Why does E_max dominate, and what non-electrical factors still matter?

## Solutions

1. C = κC₀ = 150 pF.
2. Q = 200 × 10⁻¹² × 100 = 20 nC, fixed. C = 800 pF. V = 20 × 10⁻⁹/(800 × 10⁻¹²) = 25 V. U_initial = ½ × 200 × 10⁻¹² × 10,000 = 1.0 μJ. U_final = 0.25 μJ (÷κ).
3. V fixed 100 V. C = 800 pF. Q = 80 nC. U = ½ × 800 × 10⁻¹² × 10,000 = 4.0 μJ. Battery work: ΔQ = 60 nC at 100 V = 6.0 μJ; stored gain 3.0 μJ, mechanical 3.0 μJ.
4. C = C₀(1 + κ)/2 = 80 × 3.5 = 280 pF.
5. C = C₀ × 2κ/(κ + 1) = 80 × 12/7 ≈ 137 pF. Far less than area-half: series air layer limits the combination.
6. V_max = E_max d = 3.0 × 10⁸ × 5.0 × 10⁻⁶ = 1500 V. u_max = ½ × 2.2 × 8.85 × 10⁻¹² × 9.0 × 10¹⁶ ≈ 8.8 × 10⁵ J/m³.
7. Air: V_max = 3.0 × 10⁶ × 5.0 × 10⁻⁴ = 1500 V. Solid: V_max = 2.0 × 10⁷ × 5.0 × 10⁻⁴ = 10,000 V. u_max ratio = (κ_solid/κ_air) × (E_solid/E_air)² ≈ 5 × (6.67)² ≈ 220. Solid stores about 220 times the energy density.
8. Let E_diel = E, E_air = 3E. V = E_air(0.0010) + E(0.0020) = 0.003E + 0.002E = 0.005E = 3000, so E = 6.0 × 10⁵ V/m, E_air = 1.8 × 10⁶ V/m. Voltages: air 1800 V, dielectric 1200 V. Air layer, one third of thickness, takes 60% of voltage.

## Summary

Dielectric filling multiplies capacitance by κ. At fixed Q, V, E, and U fall by κ and the field does mechanical work; at fixed V, Q and U rise by κ and the battery pays double the stored gain. Partial filling is series or parallel networks; series air layers take disproportionate field and fail first. Breakdown field E_max caps voltage and, squared, caps energy density u_max = ½κ ε₀E_max². You can now run the fixed-Q/fixed-V table without error, handle layered gaps, and estimate ratings. Forward: Topic 8 introduces D, the field whose flux counts only free charge, making layered-dielectric problems systematic.
