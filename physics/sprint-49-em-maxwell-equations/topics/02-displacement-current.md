# Topic 2 — Displacement Current and the Charging Capacitor

Charge a capacitor through a resistor and watch a compass near the wire: the needle deflects while charge flows onto the plates, then relaxes when charging stops. Now move the compass so it sits beside the gap between the plates, where no charge crosses. Does it deflect during charging? Maxwell's theory says yes, by exactly the amount the wire current would suggest, as if something crossed the gap. That "something" is the **displacement current**, and it is not a flow of charge. It is a changing electric field, acting as a source of magnetic field. This topic derives why the term must exist, computes it, and removes the paradox that forced it into physics.

## The paradox, stated sharply

Take a wire carrying current I into one plate of a charging capacitor. Draw a circular Amperian loop C around the wire, near the capacitor. Ampère's law says ∫ B · dl = μ₀I_enc, where I_enc is the current through *any* surface bounded by C. Choose a flat surface cutting the wire: I_enc = I, so circulation is μ₀I. Now choose a balloon-shaped surface bounded by the same loop but bulging out so it passes between the capacitor plates: no conduction current crosses it, so I_enc = 0, and circulation should be zero. Same loop, same B, two answers. A law that depends on an arbitrary choice of surface is broken. For steady currents this never happens, because charge does not pile up anywhere and every surface bounded by C is crossed by the same current. Charging breaks it precisely because charge accumulates on the plate: current flows in and does not flow out.

Notice what the fix must look like. Between the plates there is a growing electric field E as charge accumulates. If a changing E counted as a source of B, with exactly the right coefficient, the balloon surface would register the same total as the flat surface, and the contradiction would vanish. Maxwell found that coefficient by demanding consistency, in 1861, before there was direct experimental proof. The magnetic field between charging plates was later measured and matched.

## Displacement current defined

The **displacement current** through a surface is

$$ I_d = ε₀ dΦ_E/dt $$

where Φ_E is the electric flux through that surface. Its unit is the ampere: ε₀ times (V/m per second) times area gives C/s. The name is historical and misleading; nothing is displaced in vacuum. In a dielectric there is also a contribution from shifting bound charge, packaged by using D instead of ε₀E, as Topic 3 shows. For now, vacuum: I_d is ε₀ times the rate of change of electric flux.

The corrected Ampère law, called the **Ampère–Maxwell law**, is

$$ ∫_C B · dl = μ₀ (I_enc + I_d) = μ₀ I_enc + μ₀ε₀ dΦ_E/dt $$

Both conduction current and changing electric flux make B circulate. Faraday's law said changing B makes E circulate; now changing E makes B circulate. The symmetry is restored, and more importantly the surface-choice paradox is gone, as the capacitor calculation below shows.

## The capacitor calculation

Consider an ideal parallel-plate capacitor, plate area A, charging with current I in the wires. Ignore fringing: E between the plates is uniform, perpendicular to the plates, with magnitude E = Q/(ε₀A) where Q is the charge on the positive plate (from PHYS-045, E = σ/ε₀). The electric flux through a surface between the plates spanning the full plate area is Φ_E = EA = Q/ε₀. Therefore

$$ I_d = ε₀ dΦ_E/dt = ε₀ × (1/ε₀) dQ/dt = dQ/dt = I $$

The displacement current between the plates exactly equals the conduction current in the wire. The balloon surface now registers I_d = I, the flat surface registers I_enc = I (plus a negligible I_d in the wire's neighbourhood), and both give circulation μ₀I. Charge conservation is also respected in a deeper sense: the *total* current, conduction plus displacement, is continuous around the circuit even though conduction current alone stops at the plate. Topic 6 makes that statement exact.

Now compute B between the plates. For circular plates of radius R, symmetry says B circles the axis, with magnitude depending only on distance r from the axis. Apply Ampère–Maxwell to a circle of radius r smaller than R, lying between the plates. The electric flux through that circle is E times πr², a fraction r²/R² of the full flux, so the enclosed displacement current is I r²/R². Then B(2πr) = μ₀I r²/R², giving

$$ B = μ₀ I r / (2πR²) , r ≤ R $$

B grows linearly from zero on the axis to μ₀I/(2πR) at the edge, which is exactly the field the wire formula gives at distance R. Outside the plate radius, the full I_d is enclosed and B falls as μ₀I/(2πr), matching the wire. The field is continuous and sensible everywhere. No charge crosses the gap, yet B between the plates is as real as B around the wire, and a compass there would deflect.

## How big is displacement current in practice?

In a charging capacitor it equals the wire current by construction — that is the point. In ordinary circuits at low frequency, displacement current through stray capacitance is usually negligible next to conduction current, which is why circuit theory works without it. It stops being negligible when E changes fast or areas are large: radio antennas, where the "capacitor" is the antenna structure and the changing field launches a wave; high-speed digital lines, where displacement current through parasitic capacitance loads the driver; and any capacitor deliberately used at high frequency. Inside a real capacitor carrying alternating current, the displacement current in the dielectric is the whole story of how current "passes through" a component that blocks direct current. An AC circuit analysis that says current flows through a capacitor is, microscopically, talking about I_d in the gap and conduction current in the leads, equal in magnitude.

> **Misconception:** "Displacement current is charge leaking across the capacitor gap." No charge crosses an ideal gap; if it did, the capacitor would discharge. I_d is ε₀ dΦ_E/dt, a field quantity with units of current. It produces B exactly as conduction current does, but it transports no charge and dissipates no heat in vacuum.

> **Misconception:** "Maxwell added the term just to make the equations pretty." Symmetry suggested it, but the capacitor paradox forced it: without I_d, Ampère's law contradicts itself whenever charge accumulates. Prettiness was the hint, consistency was the proof, and measurement of B between plates was the confirmation.

## Worked checks

**Check 1 — I_d from a changing field.** Between plates of area 0.020 m², E grows at 1.0 × 10¹² V/(m·s). I_d = ε₀A dE/dt = 8.854 × 10⁻¹² × 0.020 × 1.0 × 10¹² ≈ 0.18 A. Units: (C²/(N·m²)) × m² × (N/C)/s = C/s = A, using V/m = N/C. The wire current charging this capacitor is therefore 0.18 A at that instant.

**Check 2 — B between plates.** Circular plates, R = 0.10 m, charging current I = 0.50 A. At r = 0.050 m, B = μ₀Ir/(2πR²) = (4π × 10⁻⁷ × 0.50 × 0.050)/(2π × 0.010) = 5.0 × 10⁻⁷ T. At the edge r = R, B = 1.0 × 10⁻⁶ T, matching μ₀I/(2πR). Small fields: half an ampere spread over a 10 cm plate makes a weaker B than the same current concentrated in a wire, because only part of I_d is enclosed at small r.

**Check 3 — rate of change of E.** For that capacitor, I_d = I = ε₀(πR²) dE/dt, so dE/dt = 0.50/(8.854 × 10⁻¹² × π × 0.010) ≈ 1.8 × 10¹² V/(m·s). If E reached 1.0 × 10⁶ V/m, near air breakdown, at that rate it would take about 5.6 × 10⁻⁷ s. Fast charging means violent field changes; the numbers are consistent with a brief pulse, not a steady state.

## Calculation exercises

1. A capacitor with plate area 0.050 m² has E between its plates increasing at 4.0 × 10¹¹ V/(m·s). Find I_d and the wire current.
2. Circular plates of radius 0.050 m charge with I = 2.0 A. Find B between the plates at r = 0.025 m and at r = 0.050 m.
3. For the capacitor in Exercise 2, find dE/dt between the plates.
4. A parallel-plate capacitor, A = 0.010 m², carries plate charge Q = 1.0 μC at some instant and is charging at I = 0.10 A. Find E between the plates and dE/dt. Verify I_d = I from your dE/dt.
5. An Amperian loop around a charging wire has circulation ∫ B · dl = 6.28 × 10⁻⁶ T·m. Find the total current (conduction plus displacement) through any surface bounded by the loop.
6. Between plates of radius R = 0.20 m, B at r = 0.10 m is measured as 2.0 × 10⁻⁶ T during charging. Find the charging current I.
7. A region of vacuum has E changing at 3.0 × 10¹⁰ V/(m·s) over an area of 0.20 m² perpendicular to E. Find I_d. Compare with a typical household current of 10 A and comment.
8. A capacitor is charged by a sinusoidal current I = I₀ sin(ωt) with I₀ = 1.0 A. At what phase is I_d between the plates maximum, and what is its maximum value? When is E between the plates maximum? (Q is the integral of I.)

## Essay prompts

1. Explain the charging-capacitor paradox to someone who trusts Ampère's law: where exactly do the two surfaces disagree, and why does the disagreement only appear when charge accumulates?
2. "Current flows through a capacitor in an AC circuit." Rewrite this sentence so it is microscopically accurate, distinguishing conduction current in the leads from displacement current in the gap. Why does circuit theory get away with the short version?
3. Maxwell added I_d on consistency grounds before direct measurement. What would physics look like if he had instead decided Ampère's law simply fails during charging? What predictions would be lost? (Topic 8 previews the biggest one.)

## Solutions

1. I_d = ε₀A dE/dt = 8.854 × 10⁻¹² × 0.050 × 4.0 × 10¹¹ ≈ 0.18 A. Wire current is the same, 0.18 A.
2. B = μ₀Ir/(2πR²). At r = 0.025 m: (4π × 10⁻⁷ × 2.0 × 0.025)/(2π × 0.0025) = 4.0 × 10⁻⁶ T. At r = R = 0.050 m: 8.0 × 10⁻⁶ T, equal to μ₀I/(2πR).
3. dE/dt = I/(ε₀πR²) = 2.0/(8.854 × 10⁻¹² × π × 0.0025) ≈ 2.9 × 10¹³ V/(m·s).
4. E = Q/(ε₀A) = 1.0 × 10⁻⁶/(8.854 × 10⁻¹² × 0.010) ≈ 1.1 × 10⁷ V/m — above air breakdown, so this is a vacuum or good-dielectric capacitor, or an unrealistic instant; the arithmetic still holds. dE/dt = I/(ε₀A) = 0.10/(8.854 × 10⁻¹⁴) ≈ 1.1 × 10¹² V/(m·s). Then I_d = ε₀A dE/dt = 0.10 A = I, as required.
5. I_total = circulation/μ₀ = 6.28 × 10⁻⁶/(4π × 10⁻⁷) = 5.0 A.
6. B = μ₀Ir/(2πR²) gives I = B × 2πR²/(μ₀r) = 2.0 × 10⁻⁶ × 2π × 0.040/(4π × 10⁻⁷ × 0.10) = 4.0 A.
7. I_d = 8.854 × 10⁻¹² × 0.20 × 3.0 × 10¹⁰ ≈ 0.053 A. Even a very fast field change over a large area gives a displacement current far below household conduction currents; ε₀ is small, which is why the effect hid for so long.
8. I_d = I at every instant, so I_d is maximum when sin(ωt) = ±1, with maximum value 1.0 A. E is proportional to Q = ∫I dt = −(I₀/ω)cos(ωt), so E is maximum a quarter cycle later, when I and I_d pass through zero. Field and its rate of change are 90 degrees out of phase.

## Summary

Ampère's law without a displacement term contradicts itself around a charging capacitor. Adding I_d = ε₀ dΦ_E/dt — a changing electric field acting as a source of B — removes the contradiction, makes total current continuous, and gives a calculable B between the plates, B = μ₀Ir/(2πR²) for circular plates. You can now compute displacement current, explain why it equals the wire current, and find B in the gap. Forward: Topic 3 writes the completed set, the Maxwell equations in integral form, including the matter fields D and H.
