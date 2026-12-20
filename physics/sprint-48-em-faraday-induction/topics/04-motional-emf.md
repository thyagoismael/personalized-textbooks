# 4. Motional EMF: Moving Conductors in Magnetic Fields

An aircraft flying through Earth's magnetic field develops a voltage between its wingtips. A metal bar sliding on rails in a magnetic field drives current through a resistor. No field is changing in the laboratory; the conductor moves. This is **motional EMF**, and its mechanism is transparent: magnetic force q**v** × **B** pushes charges along the moving conductor until charge separation builds an electric field that balances it, or current flows if the circuit is closed. Motional EMF and transformer EMF (changing **B**) obey the same flux rule, but seeing the force mechanism prevents a family of errors.

## 4.1 EMF in a moving rod

A straight rod of length L moves at velocity **v** through uniform **B**, with rod, **v**, and **B** mutually perpendicular. Each charge q in the rod feels magnetic force qvB along the rod. Positive charges pile at one end, negative at the other, until the resulting electric field E inside the rod exerts qE opposing qvB. Equilibrium: E = vB, and potential difference between ends is

$$ ε = B L v $$

General form: ε = ∫ (**v** × **B**) · d**l** along the rod. Only the component of **v** × **B** along the rod counts. If the rod moves parallel to **B**, or along its own length, EMF is zero. Direction: **v** × **B** points toward the positive end for positive charge carriers.

**Worked check.** Rod L = 0.50 m, v = 4.0 m/s, B = 0.80 T, all perpendicular. ε = 0.80 × 0.50 × 4.0 = 1.6 V. Aircraft: wingspan 60 m, v = 250 m/s, vertical component of Earth's field say 4.0 × 10⁻⁵ T. ε = 4.0 × 10⁻⁵ × 60 × 250 = 0.60 V between wingtips. Real, but useless for power: any attempt to draw current requires closing a circuit through air or trailing wires, and the return path cuts flux too, cancelling the gain. Magnitude check passes; engineering check fails. Both checks matter.

## 4.2 Sliding bar on rails: the canonical circuit

Two parallel rails distance L apart, joined at one end through resistor R, with a conducting bar sliding at speed v, field **B** perpendicular to the rail plane. The loop area grows at rate L v, flux grows at rate B L v, so Faraday gives ε = B L v, matching the force derivation. Current I = B L v/R. Now the energy audit. The current-carrying bar in field **B** feels magnetic force F = I L B opposing the motion (Lenz). To keep v constant, an external agent pulls with F = I L B = B²L²v/R. Mechanical power in: F v = B²L²v²/R. Electrical power out: ε²/R = B²L²v²/R. Equal, exactly. The magnetic field itself does no net work — magnetic force on a charge is always perpendicular to its total velocity — it mediates conversion between the agent's work and electrical dissipation. This is the cleanest demonstration that induction is conversion, not creation.

If the agent stops pulling, the bar decelerates: kinetic energy converts to heat, current decays as v falls. This is a linear eddy brake, same physics as the falling magnet (topic 3) with geometry simplified.

**Worked check.** B = 0.60 T, L = 0.40 m, v = 5.0 m/s, R = 2.0 Ω. ε = 1.2 V, I = 0.60 A, drag F = I L B = 0.144 N, power = Fv = 0.72 W; ε²/R = 1.44/2.0 = 0.72 W. Consistent.

## 4.3 Rotating rod and disk: homopolar EMF

A rod pivoted at one end, rotating with angular speed ω in field **B** perpendicular to rotation plane, sweeps area at rate (1/2)L²ω. EMF between pivot and tip:

$$ ε = (1/2) B ω L² $$

Derive by integrating v × B along rod: at radius r, speed is ωr, contribution B ω r dr, integral 0 to L gives the result. A conducting disk rotating in axial field — Faraday's disk, the first generator — gives the same formula between centre and rim, with L the radius. Homopolar generators deliver huge currents at low voltage; they were used for aluminium smelting and railguns research. Note the subtlety: flux through a fixed external circuit attached by sliding contacts is constant, yet EMF exists. The flux rule applied naively to the wrong circuit contour fails; applied to the moving material circuit, or via **v** × **B** integration, it works. Moral: motional EMF is fundamentally ∫ (**v** × **B**)·d**l**; the flux rule is a theorem with conditions, not magic.

## 4.4 EMF in loops moving through non-uniform fields

A loop moving wholly inside a uniform field, without rotating or deforming, has constant flux and zero net EMF, though opposite sides develop opposing motional EMFs that cancel. Move it into a field gradient — entering a magnet's pole region — and flux changes; net EMF appears, direction by Lenz. This is how a coil on a moving vehicle passes a trackside magnet and generates a position pulse, and how guitar pickups work in reverse: vibrating steel string changes flux through a coil.

A loop falling through a field region under gravity, partially inside, reaches terminal velocity when magnetic drag I L B balances weight — a standard problem combining mechanics and induction. Set mg = B²L²v/R (for the part in field) and solve for v; check that electrical dissipation ε²/R equals mgv.

> **Misconception:** "Motional EMF means the magnetic field does work on charges, contradicting 'magnetic forces do no work'." The magnetic force on each charge is perpendicular to that charge's total velocity (drift plus conductor motion), so it does no net work. It redirects energy: the component along the rod drives current, the component opposing motion extracts mechanical work. The external agent pulling the bar pays the energy bill.

## 4.5 Measuring speed and flow

Motional EMF is a sensor principle. An electromagnetic flowmeter passes conducting fluid (blood, molten metal, water with ions) through a magnetic field; voltage across the pipe diameter is ε = B L v with L the diameter, proportional to flow speed, no moving parts, works for opaque and corrosive fluids. Magnetic speed pickups, ABS wheel sensors (variable reluctance), and rail track circuits all exploit flux change from motion. Calibration is linear in v, a practical virtue.

## Exercises

### Calculation

1. A rod 0.30 m long moves at 6.0 m/s perpendicular to B = 0.50 T and to its own length. EMF? If **v** is 30 degrees from perpendicular to **B** (still perpendicular to rod), EMF?
2. Sliding bar: B = 0.40 T, L = 0.25 m, R = 0.50 Ω, v = 8.0 m/s. Find ε, I, drag force, mechanical power, electrical power.
3. The bar in exercise 2 has mass 0.10 kg and is released at 8.0 m/s with no pulling force (rails long, friction negligible). Initial deceleration? Total kinetic energy eventually dissipated as heat?
4. Rotating rod L = 0.20 m, ω = 50 rad/s, B = 0.30 T. EMF pivot to tip. Tip speed? Compare B L v_tip with the correct EMF and explain factor.
5. Flowmeter: pipe diameter 0.10 m, B = 0.20 T, measured ε = 4.0 mV. Flow speed? Volume flow rate?
6. A rectangular loop (width into field direction 0.10 m, side length in field L = 0.20 m) falls at 3.0 m/s entering B = 0.50 T region, R = 1.0 Ω. While entering: ε, I, drag. Mass for terminal velocity at this speed?
7. Aircraft wingspan 40 m, speed 200 m/s, vertical B component 5.0 × 10⁻⁵ T. Wingtip EMF. Why can this not power the aircraft systems?
8. A bar slides so loop area decreases: B = 0.70 T into page, L = 0.30 m, v = 2.0 m/s shrinking loop. EMF magnitude and current direction in the bar (up or down, given rails horizontal, bar vertical)?

### Solutions

1. ε = BLv = 0.50 × 0.30 × 6.0 = 0.90 V. With angle: component of **v** perpendicular to **B** is v cos 30°? **v** × **B** magnitude = vB sin(angle between v and B). Angle = 60°, sin = 0.866, ε = 0.78 V.
2. ε = 0.40 × 0.25 × 8.0 = 0.80 V. I = 1.6 A. F = ILB = 1.6 × 0.25 × 0.40 = 0.16 N. P_mech = Fv = 1.28 W. P_elec = ε²/R = 0.64/0.50 = 1.28 W.
3. a = F/m = 0.16/0.10 = 1.6 m/s² initially, decreasing as v falls (drag proportional to v, exponential decay). Total heat = initial KE = (1/2)(0.10)(64) = 3.2 J.
4. ε = (1/2)BωL² = 0.5 × 0.30 × 50 × 0.040 = 0.30 V. v_tip = ωL = 10 m/s. BLv_tip = 0.60 V, double: speed varies along rod, average speed is v_tip/2.
5. v = ε/(BL) = 0.0040/(0.20 × 0.10) = 0.20 m/s. Area = π(0.050)² = 7.85 × 10⁻³ m². Flow = Av = 1.6 × 10⁻³ m³/s = 1.6 L/s.
6. ε = BLv = 0.50 × 0.20 × 3.0 = 0.30 V. I = 0.30 A. Drag = ILB = 0.30 × 0.20 × 0.50 = 0.030 N. Terminal when mg = 0.030, m = 3.1 × 10⁻³ kg. Heavier loop accelerates through; lighter slows.
7. ε = 5.0 × 10⁻⁵ × 40 × 200 = 0.40 V. Drawing current needs a closed circuit; return conductor experiences cancelling EMF, net loop flux change is what matters, and drag would extract the energy from propulsion anyway. No free power.
8. ε = BLv = 0.70 × 0.30 × 2.0 = 0.42 V. Flux into page decreasing; induced field into page; current clockwise viewed from front; in the vertical bar (right side, moving left), clockwise means current upward. Check with **v** × **B**: v leftward, B into page, v × B points up. Consistent.

### Essay prompts

1. Reconcile "magnetic forces do no work" with a generator delivering electrical power. Track one charge's velocity components and the external agent's role.
2. Faraday's disk produces EMF with constant flux through the external circuit. Does this violate Faraday's law? Explain what contour the flux rule requires and why the **v** × **B** integral is more fundamental here.
3. Design, on paper, a speed sensor for a bicycle wheel or a flow sensor for a water pipe using motional EMF. Give numbers, expected voltage, and two error sources.

## Summary

Motional EMF is ∫ (**v** × **B**)·d**l**; perpendicular rod: BLv; rotating rod: (1/2)BωL². Sliding-bar circuit obeys ε = BLv, drag F = ILB, and exact power balance Fv = ε²/R. Uniform-field translation of a rigid loop gives zero net EMF. Sensors exploit linearity in v.

**What you can now do:** compute motional EMF in rods, bars, disks; run the energy audit; find terminal velocities.

**Forward:** topic 5 covers the other mechanism, induced **E** from changing **B**; topic 6 combines rotation into generators.
