# Topic 8 — Energy and Momentum Conservation with Fields

A capacitor discharges through a resistor and warms it. A magnet pulls iron and gains kinetic energy. Light reflects off a sail and the sail accelerates. In each case, if you count only matter, energy and momentum seem to appear or vanish during the interaction. Count the fields, with density u, flux S, momentum density S/c², and stress, and the books balance at every instant, not only at start and finish. This closing topic states the conservation laws and audits several systems end to end.

## Poynting theorem: energy conservation

For any volume V bounded by closed surface, the **Poynting theorem** states:

$$ dU_field/dt + ∫_V J·E dV + ∫_S S·dA = 0 $$

Read it term by term. U_field = ∫_V u dV is field energy inside, u = (1/2)ε₀E² + B²/(2μ₀) in vacuum. J is current density, charge flow per area, and J·E is power per volume delivered by field to charges: positive in a resistor where field drives current and heats matter, negative in a battery where chemistry drives charge against field. ∫_S S·dA is net outward energy flux through the boundary. Sum zero means: field energy change, plus work done on charges, plus energy leaving, balances. Nothing is created.

Sign discipline matters. If field energy inside is falling, dU_field/dt is negative. That energy either does work on charges, J·E positive, or flows out, S flux positive, or both. If a resistor inside heats at 10 W in steady state, dU_field/dt = 0, ∫ J·E dV = 10 W, so outward S flux must be −10 W, meaning 10 W net inward. That is Topic 3 resistor calculation in theorem form.

Differential form is ∂u/∂t + ∇·S = −J·E, where ∇·S is net outflow per volume at a point. Conservation holds point by point. Energy does not teleport from battery to lamp; S traces its route through intervening space.

In matter, u and S need care. Vacuum formulas plus J·E still audit most devices if the boundary is drawn in air and material response is inside. Choose the volume to make the boundary simple, provided every crossing is counted.

## Momentum conservation and hidden momentum

Fields carry momentum density g = S/c² = ε₀E × B. Total field momentum is ∫_V g(x, y, z) dV. Momentum conservation says: rate of change of matter momentum plus field momentum equals momentum flux in through the boundary, described by Maxwell stress traction integrated over the surface, Topic 6. In a closed isolated system, total momentum, matter plus field, is constant.

Static crossed fields can hold field momentum even when nothing moves. Example: E = 1.0 × 10⁴ V/m, B = 0.10 T, perpendicular, over volume 1.0 × 10⁻³ m³. S = 8.0 × 10⁸ W/m² from Topic 2, g = S/c² = 8.9 × 10⁻⁹ kg/(m²·s), total field momentum in that volume about 8.9 × 10⁻¹² kg·m/s. Tiny, but nonzero in principle. A charged capacitor near a magnet can store such field momentum, balanced by **hidden momentum** in the magnet's internal currents, so total remains zero while the system sits still. Switch fields off and impulses appear. This is not a paradox. It is a warning that momentum bookkeeping must include fields and internal matter motion.

Angular momentum has a field version too. In the Feynman disk, charges around a solenoid rotate when current decays, taking angular momentum stored in crossed E and B. Principle: matter gains angular momentum with no external torque, look for field angular momentum that decreased.

Radiation carries momentum away, so an emitting antenna recoils in principle, and an absorbing surface is pushed, Topic 4. A perfectly collimated 1.0 W beam carries momentum flux P/c = 3.3 × 10⁻⁹ N equivalent. A dipole radiating symmetrically has net momentum flux near zero, pattern symmetric, though local S points outward everywhere. Symmetry can cancel vector totals while energy flux adds. Energy is scalar, momentum is vector. Audit them differently.

## Worked system audits

**Audit 1 — LC oscillation.** Capacitor C = 10 μF charged to 100 V: U = (1/2)CV² = 0.050 J, all electric. It discharges through inductor L = 10 mH, ideal, no resistance. At peak current, energy is all magnetic: (1/2)LI_max² = 0.050, so I_max = √(0.10/0.010) = 3.2 A. Between those instants, S flows from capacitor region to inductor region through surrounding space, guided by wires. With resistance, each cycle loses energy as ∫ J·E in the resistor, amplitude decays, total field plus heat conserved. Check limiting case: R = 0, oscillation continues, U_field constant, dU/dt = 0 over a cycle average and instant by instant if both E and B energy counted. Counting only capacitor energy makes it seem to vanish twice per cycle. Count both fields.

**Audit 2 — charging capacitor.** Battery delivers power VI. Part becomes stored field energy dU/dt, part heats series resistance, part may radiate if switching is fast. Poynting flux into a surface around capacitor equals dU/dt plus losses inside. At DC steady state after charging, I = 0, S = 0 around ideal capacitor, stored U = (1/2)CV² sits in E. Energy audit closes. Momentum audit: static E alone gives S = 0, no field momentum. Correct.

**Audit 3 — solar sail.** Sunlight I = 1360 W/m², sail area 500 m², R = 0.85, mass 80 kg, Topic 4 numbers: force 4.2 × 10⁻³ N, acceleration 5.2 × 10⁻⁵ m/s². Energy audit: intercepted power IA = 680 kW, reflected 578 kW, absorbed 102 kW becoming heat reradiated as infrared. Momentum audit: incoming momentum flux IA/c, reflected carries away R times that in opposite direction, net delivered (1 + R)IA/c. As sail speeds up, reflected light is redshifted in Sun frame, losing energy that becomes sail kinetic energy. At low speed that kinetic power, Fv, is tiny beside 680 kW. Most intercepted energy is reflected or reradiated, not converted to motion. Efficiency as energy converter is poor. Value is propellant-free momentum.

**Audit 4 — motor.** Electrical input becomes mechanical power τω plus copper, iron, and friction losses. Average field energy is constant in steady operation. Maxwell stress over the air gap gives torque. Output plus losses exceeding input beyond error means measurement is wrong.

> **Misconception:** "Conservation of energy and momentum apply to matter, and fields are just intermediaries that can be ignored between start and finish." Between start and finish is where devices live. Ignoring field energy makes LC oscillation, reactive power, radiation pressure, and hidden momentum look like violations. Including u, S, S/c², and stress makes every instant balance and predicts forces and delays correctly.

## Choosing a control volume

Method: draw a closed surface around the device, in air where possible. List crossings: S flux, mechanical work, heat, mass flow. List storage: field, kinetic, thermal, chemical. Write d(storage)/dt = in − out. For momentum, list matter momentum, field momentum ∫ S/c² dV, stress traction, external forces. Most errors are missing crossings or double counting wire power as both VI and S flux. Count each joule once.

Fast switching: currents changing in nanoseconds do not adjust fields instantly across a board. Radiation, displacement current, and interference appear. Conservation holds; lumped approximations fail.

## Calculation exercises

1. A volume has dU_field/dt = −50 W and ∫ J·E dV = 30 W. Find net outward S flux. Interpret.
2. Resistor steady state heats at 24 W. Field energy constant. Find ∫ J·E dV and net S flux, with sign for outward positive.
3. LC circuit: C = 10 μF, V_peak = 100 V, L = 10 mH. Find total energy and I_peak. If resistance dissipates 0.0010 J per cycle, how many cycles to lose half the energy, roughly, if loss per cycle stayed constant? State why it will not stay constant.
4. Sunlight volume 1.0 m³ at I = 1000 W/m²: find average field momentum in that volume, using g = S/c² with S = I average.
5. A 2.0 W collimated beam is absorbed. Find force. If reflected, find force. Momentum delivered in 60 s each case.
6. Battery 12 V, 2.0 A supplies a load. Load heats 20 W, field energy inside control volume grows 1.0 W, radiation leaves 0.50 W. Audit: what is unaccounted, and what could it be?
7. Crossed fields E = 1.0 × 10⁴ V/m, B = 0.10 T, volume 1.0 × 10⁻³ m³. Find S, g, and total field momentum. Compare momentum with a 1.0 g mass moving at 1.0 mm/s.
8. A motor takes electrical input 1000 W, mechanical output 850 W, copper and iron losses 120 W, friction 20 W, steady average field energy. Audit the balance and find missing power.

## Essay prompts

1. State Poynting theorem in words and symbols, define each term, and apply it to a charging capacitor and a resistor. Where do sign errors enter?
2. Hidden momentum and Feynman disk: explain qualitatively why field momentum and angular momentum must be counted, and what apparent paradox each resolves.
3. Choose a device you know, draw a control volume in words, list every energy crossing and storage term, and say how you would test the audit with meters.

## Solutions

1. Poynting: dU/dt + ∫J·E + outward flux = 0, so −50 + 30 + flux = 0, flux = 20 W outward. Field energy falls 50 W, 30 W heats or works on charges inside, 20 W leaves through boundary.
2. ∫J·E = 24 W delivered to charges, becoming heat. dU/dt = 0, so outward S flux = −24 W, meaning 24 W net inward. Matches Topic 3 surface integral VI.
3. U = 0.5 × 10 × 10⁻⁶ × 10⁴ = 0.050 J. I_peak = √(2U/L) = √(0.10/0.010) = 3.2 A. Half energy is 0.025 J loss; at 0.0010 J per cycle, about 25 cycles. Loss per cycle falls as amplitude falls, since I²R scales with stored energy, so decay is exponential, not linear.
4. g = I/c² = 1000/9.00 × 10¹⁶ = 1.1 × 10⁻¹⁴ kg/(m²·s). In 1.0 m³, momentum = 1.1 × 10⁻¹⁴ kg·m/s. Tiny density, large flux because it moves at c.
5. Absorption force = P/c = 6.7 × 10⁻⁹ N. Reflection: 1.33 × 10⁻⁸ N. Momentum in 60 s: absorption 4.0 × 10⁻⁷ kg·m/s, reflection 8.0 × 10⁻⁷ kg·m/s.
6. Input = 24 W. Accounted out plus storage: 20 + 1.0 + 0.50 = 21.5 W. Unaccounted 2.5 W. Candidates: wire heating outside load definition, mechanical work, heat conduction, measurement error, field energy outside chosen volume growing. Audit tells you to look, not what you will find.
7. S = EB/μ₀ = 1000/1.257 × 10⁻⁶ = 8.0 × 10⁸ W/m². g = S/c² = 8.9 × 10⁻⁹ kg/(m²·s). Total = gV = 8.9 × 10⁻¹² kg·m/s. Comparison mass momentum: 0.0010 kg × 0.0010 m/s = 1.0 × 10⁻⁶ kg·m/s, about 10⁵ times larger. Field momentum here is minute but conceptually required.
8. Output plus losses = 850 + 120 + 20 = 990 W. Input 1000 W, missing 10 W. Could be stray loss, windage, measurement uncertainty, or averaging over non-steady interval. A 1 percent gap is plausible measurement error; a 50 percent gap would indict the claim.

## Summary

Energy conservation with fields is Poynting theorem: field energy change plus work on charges plus outward S flux equals zero. Momentum conservation adds field momentum density S/c² and Maxwell stress flux at boundaries. Auditing a control volume, counting each crossing once, exposes impossible claims and resolves apparent paradoxes. **What you can now do:** audit circuits, LC oscillation, sails, and motors for energy and momentum, with signs and units checked. Forward: optics and quantum sprints reuse u, S, p = U/c, and photon bookkeeping; engineering appendix applies all eight topics to real systems.
