# Topic 3 — Energy Flow in Circuits

Flip a switch and a lamp metres away lights with no visible delay. The electrons in the wire drift at a fraction of a millimetre per second. They cannot be carrying the energy from the switch to the lamp like trucks. Something else moves fast, and it moves mostly outside the metal. This topic follows the Poynting vector through a battery, wires, and a resistor, and shows the total is exactly VI. The circuit laws you already know are the shadow of field energy flow.

## The drift-velocity problem

Current I in a wire of cross-section A, with n charge carriers per volume each of charge magnitude e, drifting at speed v_d, is I = neAv_d. For copper, n ≈ 8.5 × 10²⁸ m⁻³. With I = 1.0 A and A = 1.0 mm² = 1.0 × 10⁻⁶ m², v_d = 1.0/(8.5 × 10²⁸ × 1.602 × 10⁻¹⁹ × 1.0 × 10⁻⁶) ≈ 7.3 × 10⁻⁵ m/s. That is 0.073 mm/s. An electron takes hours to travel a metre. Its drift kinetic energy is negligible: total drift kinetic energy in a metre of that wire is about 2 × 10⁻¹⁶ J. Yet the lamp receives watts immediately. Conclusion: electrons are not energy couriers. They are the medium the field pushes on, locally, everywhere at once after the field pattern establishes itself at a large fraction of c.

Signal speed is field speed. In coaxial cable with solid polyethylene, waves travel at about 0.66c; 3.0 m delays a signal by about 15 ns. That delay, not drift, sets timing. At 50 Hz, wavelength is thousands of kilometres, so lumped theory works. At radio frequency, cable length versus wavelength is the whole game, Topic 7.

## Where S points in a simple circuit

Take a battery, two wires, and a resistor. Surface charges arrange themselves on conductors so that E exists both inside the resistor, driving current, and in the space around the wires, pointing roughly from the positive wire toward the negative wire. Current makes B circle each wire by the right-hand rule. Outside the wires, E across the gap and B around the wires give E × B pointing along the wires, from battery toward load, in the space between and around them. Energy flows there. The wires guide it, as banks guide a river, but the flow is in the field.

At the resistor, the picture turns inward. Model the resistor as a cylinder, radius r, length L, voltage V across it, current I through it. Inside, E = V/L along the axis. At the surface, B circles the axis with magnitude B = μ₀I/(2πr), from Ampère's law. E along the axis, B around it: E × B points radially inward. Magnitude at the surface: S = EB/μ₀ = (V/L) × I/(2πr). Total power flowing in through the cylindrical surface area 2πrL is P = S × 2πrL = VI. Exactly. No approximation. The Joule heat VI = I²R = V²/R enters through the side surface, carried by the field, not down the axis inside the metal.

Numbers: V = 10 V, I = 1.0 A, r = 2.0 mm, L = 10 mm. Then E = 1000 V/m, B at surface = μ₀/(2π × 0.002) = 1.0 × 10⁻⁴ T, S = EB/μ₀ = 0.10/(1.257 × 10⁻⁶) ≈ 8.0 × 10⁴ W/m² inward. Surface area = 2π × 0.002 × 0.010 = 1.26 × 10⁻⁴ m². Product: 8.0 × 10⁴ × 1.26 × 10⁻⁴ ≈ 10 W = VI. The flux density is large because the area is small. The total is ordinary.

Inside a good connecting wire, E is tiny, only enough to drive current against small resistance, so S inside the metal is small and points slightly inward, supplying the wire's own I²R loss. Most S is outside. Inside the battery, chemical forces drive charge against E, and S points outward from the battery into the surrounding space. Source, guide, load: S leaves the source, travels in the field along the conductors, enters the load through its surface.

## Coaxial cable: the clean calculation

A coaxial cable, inner radius a, outer radius b, voltage V between conductors, current I along the inner and back along the outer, is the textbook-clean case. Between conductors, E is radial, E(r) = V/(r ln(b/a)). B is azimuthal, meaning circling the axis, B(r) = μ₀I/(2πr). Then S = (1/μ₀)E × B points along the cable, magnitude S(r) = VI/(2πr² ln(b/a)). Integrate over the annulus cross-section, ∫ from a to b of S(r) 2πr dr, and the r dependence cancels to give P = VI. Geometry decides how S is distributed across the dielectric. Total power is VI regardless. Cable impedance, set by b/a and dielectric, matters for reflections; delivered power at matched load is still VI. Same identity holds for two-wire lines and circuit-board traces: geometry changes impedance, loss, and radiation, not net S flux into a load equals power absorbed.

## AC, reactive power, and sloshing

With alternating current, S can reverse during part of each cycle. In a pure capacitor or inductor, average power is zero: energy flows in, stores in the field, flows back out. That is reactive power, measured in var, and it is real field energy sloshing, not a fiction. In a resistor, V and I are in phase and S into it is always inward, averaging VI_rms. In a general load, average S flux gives real power in watts; the oscillating part gives reactive exchange. Power factor is, in field language, how much of the sloshing you must support in wires and transformers to deliver a given average flow. Utilities charge industrial customers for poor power factor because currents, and I²R losses, grow while average delivered power does not.

> **Misconception:** "Energy travels inside the wire at drift speed, and the field outside is a side effect." Drift speed is about 10⁻⁴ m/s and drift kinetic energy is about 10⁻¹⁶ J per metre in the example, while watts arrive with nanosecond-scale delay over metres. The Poynting calculation gives exactly VI flowing in the field outside the conductors and into the resistor surface. The field is the transport. The wire is the guide and, in the resistor, the brake.

## Worked checks

**Check 1 — mains load.** A heater at 230 V rms drawing 10 A rms in phase absorbs P = 2300 W average. That power crosses every closed surface around the heater as net inward S flux, averaged over a cycle. If voltage doubles at fixed resistance, current doubles and power quadruples. Field check: E and B both double, S = EB/μ₀ quadruples. Consistent.

**Check 2 — charging capacitor.** Plates radius 0.10 m, charging current 0.010 A. Near the rim, B ≈ μ₀I/(2πR) = 2.0 × 10⁻⁸ T, circling the axis. E in the gap points plate to plate. E × B points inward. As charge grows, u_E grows, and inward S flux supplies dU/dt. When charging stops, B vanishes, S vanishes, and stored energy sits in E. Limiting case correct.

**Check 3 — limiting case, perfect conductor.** Let wire resistance go to zero. E inside goes to zero, S inside goes to zero, yet power still reaches the load through outside fields. Superconducting cables do not need energy inside the metal. They need fields outside it, and cryogenics to keep resistance zero.

## Calculation exercises

1. Copper wire, A = 2.0 mm², I = 2.0 A, n = 8.5 × 10²⁸ m⁻³. Find drift speed. How long does an electron take to drift 1.0 m?
2. A resistor: V = 6.0 V, I = 0.50 A, radius 1.0 mm, length 20 mm. Find E inside, B at surface, S at surface, and total inward power.
3. A signal travels 10 m in cable at 0.80c. Find delay in nanoseconds. Compare with electron drift time over 10 m at 7.3 × 10⁻⁵ m/s.
4. A 9.0 V battery delivers 0.20 A for one hour. Find power and total energy. State where S points at battery, wires, and load.
5. Coaxial cable carries V = 50 V, I = 1.0 A. Find total power by the S integral result. If b/a doubles, what happens to total power at same V and I, and what happens to impedance qualitatively?
6. A capacitor charges with dU/dt = 0.30 W at some instant. What is net S flux through a closed surface around it, and which way?
7. An ideal inductor on AC has average power zero but peak stored energy 0.020 J at 50 Hz. Estimate peak rate of energy exchange, using dU/dt scale ωU with ω = 2π × 50. Comment.
8. A heater is 230 V, 10 A, power factor 1. A motor draws 230 V, 10 A, power factor 0.60. Find real power each, and why the motor burdens wiring more per watt delivered.

## Essay prompts

1. Explain to an electrician, without condescension, where the energy travels between battery and lamp, why the lamp lights fast, and why wire spacing and insulation still matter.
2. "If energy flows outside the wire, insulation thickness should not affect delivered power, so cable design is trivial." Attack this: distinguish total power identity from impedance, loss, breakdown, and radiation.
3. Reactive power is sometimes called imaginary. Argue, using S and stored field energy, that the sloshing is physically real even when average power is zero. Who pays for it, and why?

## Solutions

1. v_d = I/(neA) = 2.0/(8.5 × 10²⁸ × 1.602 × 10⁻¹⁹ × 2.0 × 10⁻⁶) = 7.3 × 10⁻⁵ m/s. Time for 1.0 m: 1.0/7.3 × 10⁻⁵ ≈ 1.4 × 10⁴ s, about 3.8 hours.
2. E = 6.0/0.020 = 300 V/m. B = μ₀ × 0.50/(2π × 0.0010) = 1.0 × 10⁻⁴ T. S = EB/μ₀ = 0.030/1.257 × 10⁻⁶ = 2.4 × 10⁴ W/m² inward. Area = 2π × 0.0010 × 0.020 = 1.26 × 10⁻⁴ m². P = 3.0 W = VI. Agrees.
3. Delay = 10/(0.80 × 3.00 × 10⁸) = 4.2 × 10⁻⁸ s = 42 ns. Drift time = 10/7.3 × 10⁻⁵ ≈ 1.4 × 10⁵ s, about 38 hours. Field transport and electron drift differ by twelve orders of magnitude in time.
4. P = 9.0 × 0.20 = 1.8 W. Energy = 1.8 × 3600 = 6480 J. S points out of the battery region, along the space around the wires toward the load, and into the load surface.
5. P = VI = 50 W. At same V and I total is unchanged. Larger b/a raises ln(b/a), raising characteristic impedance Z = (1/2π)√(μ/ε) ln(b/a), and redistributes S across the dielectric.
6. Net inward flux is 0.30 W, supplying growing field energy, assuming no resistive loss inside the surface. Outward flux would be −0.30 W in sign convention where outward is positive.
7. ωU_peak ≈ 314 × 0.020 ≈ 6.3 W peak exchange scale. Average zero, but wires carry current and S sloshes in and out at twice line frequency in energy terms. Equipment must be sized for the current.
8. Heater: 230 × 10 × 1 = 2300 W. Motor: 230 × 10 × 0.60 = 1380 W real, same 10 A current and same I²R wire loss. Per real watt, motor current and loss are higher. Hence power-factor correction with capacitors, which supply sloshing locally.

## Summary

In circuits, energy flows in the electromagnetic field outside the conductors, guided by them, from source to load, entering a resistor through its surface at total rate VI. Electron drift is slow and carries negligible kinetic energy; signal delay is set by field speed in the cable dielectric. AC reactive power is field energy sloshing in and out with zero average. **What you can now do:** compute drift speed, S at a resistor surface, cable delay, and explain VI as field flux. Forward: Topic 4 — fields in free flight also push. Radiation pressure.
