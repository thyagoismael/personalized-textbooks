# 5. Induced Electric Fields: E Without Charges

Place a copper ring around a solenoid whose current is ramping up. Current flows in the ring. Now remove the ring. Is there still an electric field where the ring was, in empty space, with no charges nearby to create it? Yes. A changing magnetic field creates a circulating electric field, present whether or not a conductor detects it. This breaks the electrostatic rule that **E** comes only from charges and that going around a closed loop returns you to the same potential. It is the step that makes electromagnetism a field theory rather than action at a distance, and it leads directly to Maxwell's equations and light.

## 5.1 Non-conservative E

Electrostatic field: ∫ **E**·d**l** around any closed loop = 0; potential V exists; work between two points is path-independent. Induced field: ∫ **E**·d**l** around a loop = −dΦ_B/dt, generally nonzero. No single-valued potential exists for the total field when **B** changes. Consequences you must internalise: "the voltage between two points" can depend on the path your voltmeter leads take; Kirchhoff's voltage law in its naive form fails when changing flux threads the circuit loop (it survives in lumped-circuit form when flux is confined inside components like inductors, topic 8); energy per charge gained around a loop is supplied by whatever changes **B**.

The field form, using Stokes' theorem (PHYS-006), is

$$ curl E = −∂B/∂t $$

Read it locally: at each point, circulation of **E** per unit area equals minus the rate of change of **B** through that area. This is one of Maxwell's equations, already, in this sprint. The integral form is Faraday's law; the differential form says the effect is local, point by point, no loop required.

## 5.2 Symmetry calculation: solenoid and ring

Long solenoid radius R, field inside B(t) along axis, approximately zero outside. By symmetry induced **E** circles the axis, magnitude depending only on radius r. Apply Faraday to a circular path radius r.

Inside (r < R): flux = B πr². ∫ **E**·d**l** = E(2πr) = −πr² dB/dt, so

$$ E = −(r/2) dB/dt $$

growing linearly with r. Outside (r > R): flux = B πR² (field only inside solenoid), so E(2πr) = −πR² dB/dt,

$$ E = −(R²/(2r)) dB/dt $$

falling as 1/r. Maximum at r = R, both formulas agree there: E_max = (R/2)|dB/dt|. Sign indicates circulation opposing flux increase. Note **E** exists outside the solenoid where **B** is (ideally) zero — the changing flux inside creates field outside. This is not action at a distance in the final theory: in a real solenoid, fringing and propagation at speed c smooth the idealisation, but the induced **E** outside is real and measurable with a test ring.

**Worked check.** R = 0.050 m, dB/dt = 2.0 T/s. At r = R: E = 0.025 × 2.0 = 0.050 V/m. A ring at r = 0.10 m: E = (0.0025/(0.20)) × 2.0 = 0.025 V/m; EMF around ring = E × 2πr = 0.025 × 0.628 = 0.016 V. Cross-check flux: dΦ/dt = πR² dB/dt = π × 0.0025 × 2.0 = 0.016 Wb/s. Matches.

## 5.3 Betatron and particle acceleration

Induced **E** accelerates charged particles in circles: the betatron. Electrons orbit in a doughnut vacuum chamber while a changing **B** both guides them (magnetic force provides centripetal acceleration) and accelerates them (induced tangential **E**). Condition for stable orbit radius: average field inside orbit must be twice the field at the orbit — the betatron condition, derivable from momentum p = eBr and EMF around orbit. Betatrons reached hundreds of MeV and were used for radiotherapy and physics before synchrotrons took over. The principle survives in induction accelerators and in every transformer secondary, where induced **E** in the winding drives current without any battery.

## 5.4 Where is the voltage? Path dependence

Classic demonstration: a loop of two resistors R₁ and R₂ in series around changing flux, total EMF ε. Current I = ε/(R₁+R₂). Voltmeters connected across the same two junction points, but with leads routed on opposite sides of the flux region, read different values: one reads I R₁, the other −I R₂ (signs depending on lead orientation). Both are correct; each measures ∫ **E**·d**l** along its own lead path, and the paths enclose different flux. This is not instrument error. It is the operational meaning of non-conservative **E**. Practical rule: in circuits with changing flux, keep measurement leads twisted together so they enclose negligible area, or your reading includes induced pickup — every electronics technician fighting ground-loop hum is fighting this topic.

> **Misconception:** "Electric field lines must start and end on charges, so induced E is just the field of charges piled up in the wire." Electrostatic lines do; induced **E** lines are closed loops with no beginning or end. Remove the wire and the loops remain. Charges in a wire respond to the field; they do not create the induced part of it.

## 5.5 Energy flow preview

Where does energy travel from primary to secondary in a transformer, or from changing **B** region to a ring outside? Not through the wire interior primarily; through the electromagnetic field in surrounding space, described by the Poynting vector **S** = (1/μ₀) **E** × **B** (em-maxwell-equations). Induced **E** plus existing **B** gives energy flux. You do not need the full machinery yet; register the fact: fields carry energy, and induction is field energy conversion.

## 5.6 Pickup, shielding, and measurement practice

Induced **E** is also noise. A loop of test leads near a transformer or motor drive encloses changing flux and adds a false signal proportional to loop area and frequency. Twisted pairs work because successive half-twists enclose flux with alternating sign, cancelling pickup. Shielding with grounded foil blocks capacitive (electric) coupling but does little against low-frequency magnetic coupling; distance, small loop area, twisted wiring, and high-permeability shielding are the magnetic remedies. When a measurement shows 60 Hz hum, ask first what loop area your leads enclose and what changing flux threads it. That question, answered quantitatively with ε = A dB/dt, usually finds the fault faster than swapping instruments. The same estimate tells you whether pickup matters: 10 cm² loop in stray field changing at 0.01 T/s gives 10 μV, negligible for power work, fatal for microvolt sensor work.

## Exercises

### Calculation

1. Solenoid R = 0.040 m, dB/dt = 5.0 T/s. Induced E at r = 0.020 m, r = 0.040 m, r = 0.080 m.
2. A ring radius 0.10 m encircles flux changing at 0.030 Wb/s. EMF? Average tangential E along ring?
3. Two resistors 2.0 Ω and 4.0 Ω in a loop threaded by EMF 6.0 V. Current? Voltmeter readings across junctions with leads on each side (magnitudes)?
4. Inside a solenoid, B rises 0 to 1.0 T in 0.020 s, R = 0.10 m. E at rim during rise (assume constant rate). EMF around a single loop at rim?
5. An electron in a betatron orbit radius 0.50 m experiences tangential E = 10 V/m. Energy gain per revolution in eV? Revolutions to reach 100 MeV at that rate (ignore relativity corrections to rate)?
6. Induced E at distance r outside solenoid is 0.020 V/m at r = 0.20 m. What is it at r = 0.40 m, same dB/dt? EMF around each circular path?
7. A square loop side 0.10 m in B perpendicular, dB/dt = 3.0 T/s. EMF? If E were uniform along perimeter (it is not exactly, by symmetry argument state average tangential E).
8. Flux through a loop changes sinusoidally, Φ = 0.010 cos(100t) Wb. EMF amplitude? At what times is EMF zero and flux maximal?

### Solutions

1. Inside: E = (r/2)dB/dt = 0.010 × 5.0 = 0.050 V/m. At R: 0.020 × 5.0 = 0.10 V/m. Outside: E = (R²/(2r))dB/dt = (0.0016/0.16) × 5.0 = 0.050 V/m.
2. ε = 0.030 V. E_avg = ε/(2πr) = 0.030/0.628 = 0.048 V/m.
3. I = 6.0/6.0 = 1.0 A. Readings: I R₁ = 2.0 V one way, I R₂ = 4.0 V with opposite sign convention; magnitudes 2.0 V and 4.0 V, difference accounts for total EMF 6.0 V.
4. dB/dt = 50 T/s. E_rim = (0.10/2) × 50 = 2.5 V/m. EMF = E × 2πR = 2.5 × 0.628 = 1.57 V. Check flux: πR² dB/dt = π × 0.010 × 50 = 1.57 Wb/s.
5. Gain per rev = e × E × 2πr = e × 10 × 3.14 = 31 eV per revolution. To 100 MeV: 1.0 × 10⁸/31 ≈ 3.2 × 10⁶ revolutions.
6. E falls as 1/r: 0.010 V/m at 0.40 m. EMF = E × 2πr: at 0.20 m, 0.020 × 1.257 = 0.025 V; at 0.40 m, 0.010 × 2.51 = 0.025 V. Same EMF, same enclosed flux rate.
7. ε = A dB/dt = 0.010 × 3.0 = 0.030 V. Perimeter 0.40 m, average tangential E = 0.030/0.40 = 0.075 V/m.
8. ε = −dΦ/dt = 1.0 sin(100t) V, amplitude 1.0 V. EMF zero when sin(100t) = 0, t = 0, π/100, ... where cos = ±1, flux extremal. Derivative relationship again.

### Essay prompts

1. Explain why "voltage between two points" becomes ambiguous when magnetic flux changes, using the two-resistor loop. How do engineers restore unambiguous circuit analysis in practice?
2. Induced **E** exists where **B** is zero (outside ideal solenoid). Does this violate locality? Discuss idealisations, fringing fields, and finite propagation speed.
3. Compare electrostatic and induced electric fields: sources, line topology, potential, work around closed loop, energy source. Why does nature need both in one **E**?

## Summary

Changing **B** creates circulating, non-conservative **E**: ∫ **E**·d**l** = −dΦ_B/dt, locally curl **E** = −∂**B**/∂t. Solenoid example: E grows as r inside, falls as 1/r outside, maximal at rim. Potential and naive Kirchhoff fail when flux threads the loop; lead routing matters. Betatrons and transformer secondaries run on induced **E**.

**What you can now do:** compute induced E by symmetry, handle path-dependent voltage, and state Faraday's law in differential form.

**Forward:** em-maxwell-equations completes the set with displacement current; generators next.
