# Topic 5 — Magnetic Force on a Current-Carrying Wire

Lay a copper wire across the poles of a strong magnet, pass a few amperes through it, and the wire jumps sideways. Reverse the current and it jumps the other way. This is the motor principle in its barest form, and it is also why busbars in a switchboard must be braced: under short-circuit currents of tens of kiloamperes, magnetic forces between conductors can bend copper bar and tear mountings. The force on the wire is nothing new — it is the Lorentz force of Topic 2 summed over the enormous number of charges drifting in the metal. This topic does that sum, states the result for straight and curved wires, and works the standard cases: force in a uniform field, force between parallel wires, and the balancing of magnetic force against weight.

## From charges to current

In a wire, the mobile charges drift slowly — for 1 A in a copper wire of cross-section 1 mm², the drift speed is about 7 × 10⁻⁵ m/s, a tenth of a millimetre per second — but there are about 8.5 × 10²⁸ conduction electrons per cubic metre. Each feels q**v** × **B**. Summing over all charges in a straight length L of wire carrying current I gives the compact result:

$$ F = I L × B $$

where **L** is a vector along the wire in the direction of conventional current, with magnitude equal to the length in the field. Magnitude:

$$ F = I L B sin θ $$

with θ the angle between wire and B. Direction by the right-hand rule: fingers along current, curl toward B, thumb along force. (Equivalent mnemonic in some workshops: Fleming's left-hand rule. Use whichever you can apply without sign errors; the cross product is the definition.) Note the formula uses conventional current direction, so the electron sign is already accounted for. You do not flip anything for electrons in a wire; I already points opposite their drift.

For a wire that is not straight, or B not uniform, divide the wire into short elements d**L** and integrate:

$$ F = I ∫ dL × B $$

Two useful consequences. In a uniform B, the integral over any path from point a to point b equals I (**L**_ab × **B**), where **L**_ab is the straight vector from a to b: only the endpoints matter, not the route. A semicircular wire in uniform B feels the same force as the straight wire joining its ends. And a closed loop in uniform B feels zero net force — the integral around a closed path vanishes — though it may feel a torque, which is Topic 6. That zero is why a motor coil in a uniform field rotates rather than being flung sideways, and why net force on a loop requires a non-uniform field, as in a loudspeaker or a magnetic levitation bearing.

## Magnitudes: motors and fault forces

A conductor of length 0.30 m carrying 5.0 A perpendicular to B = 0.40 T feels F = 5.0 × 0.30 × 0.40 = 0.60 N, the weight of about 60 g. One conductor is weak; a motor multiplies by turns and by many conductors, and trades force for rotation through a lever arm (Topic 6). A loudspeaker voice coil is the linear version: many turns of fine wire in a radial field, force proportional to current, cone attached. Force factor BL (with L the total wire length in the field) is a headline loudspeaker parameter for exactly this reason.

## Force between parallel wires

Wire 1 carrying I₁ makes a field at wire 2, distance d away, of magnitude B = μ₀I₁/(2πd) (Topic 1), directed perpendicular to the plane of the wires. Wire 2, carrying I₂ along its length, sits in that field perpendicular to B, so force per unit length on wire 2 is

$$ F/L = μ₀ I₁ I₂/(2πd) $$

Direction: parallel currents attract; antiparallel currents repel. Verify with the right-hand rule once, carefully, and the rule is yours. This force was once the basis of the ampere's definition (two wires 1 m apart carrying 1 A attract with 2 × 10⁻⁷ N/m); the SI now defines the ampere through the elementary charge, but the force law is unchanged.

> **Misconception:** "The force on a wire is the field pushing on the copper atoms." The field pushes on the moving charges; the charges, constrained inside the wire, transfer the push to the lattice through collisions and through the Hall-type charge separation of Topic 8. The distinction matters when you ask where the energy comes from in a motor: the magnetic force on each charge does no work (Topic 2), yet the wire moves and does work. Resolution: as the wire moves, the charges gain a velocity component with the wire, the magnetic force acquires a component opposing the current — the back-EMF — and the power supply does extra work against it. The energy comes from the supply, metered by the back-EMF. Topic 6 and the induction sprint (em-faraday-induction) complete this account.

## Balancing weight: a measuring instrument

Magnetic force can hold a wire against gravity, and the balance measures B. A horizontal wire of length L in the field, current adjusted until magnetic force equals weight mg, gives B = mg/(IL). For a wire of mass 0.020 kg (including its support), L = 0.20 m in the field, B = 0.50 T: I = mg/(LB) = 0.020 × 9.8/(0.20 × 0.50) ≈ 2.0 A. This current-balance idea, refined, measured μ₀ and defined electrical units for a century. In the workshop the same balance explains why a relay armature pulls in, why a solenoid plunger strokes, and why a DC motor's torque is proportional to current at fixed field.

## Worked checks

**Check 1 — angle.** Wire L = 0.30 m, I = 5.0 A, B = 0.40 T, θ = 30 degrees between wire and B. F = ILB sin θ = 5.0 × 0.30 × 0.40 × 0.50 = 0.30 N, half the perpendicular value. Only the component of L perpendicular to B counts, exactly as only v_perp counted for a charge.

**Check 2 — endpoints only.** A wire bent into a semicircle of radius 0.10 m carries 3.0 A in uniform B = 0.20 T perpendicular to the plane of the semicircle. Force magnitude: use the chord, length 0.20 m: F = IL_chord B = 3.0 × 0.20 × 0.20 = 0.12 N, direction perpendicular to the chord in the plane. Integrating element by element gives the same; the curved parts' sideways components cancel in pairs. If the wire formed a full closed loop, net force would be zero.

## Calculation exercises

1. A straight wire 0.25 m long carries 4.0 A perpendicular to B = 0.60 T. Find F. What if the wire is rotated to θ = 60 degrees to B? To θ = 0?
2. A wire carries 2.0 A in B = 0.35 T. The force on a 0.40 m length perpendicular to B is measured. Compute it, then find what current would give 1.0 N on the same length.
3. Two long parallel wires 5.0 cm apart carry 8.0 A in opposite directions. Find force per metre and state attract or repel. Repeat for the same direction.
4. Busbars 0.15 m apart carry a fault current of 30 kA in opposite directions. Find F/L. If clamps are spaced 0.50 m apart, roughly what force must each clamp interval withstand?
5. A horizontal wire, length in field 0.15 m, mass with support 0.030 kg, is balanced against gravity by current 1.5 A. Find B. Which way must the current flow relative to B for the force to be upward? Answer in words using the right-hand rule.
6. A rectangular loop 0.10 m by 0.050 m carries 2.0 A in uniform B = 0.30 T perpendicular to the loop plane. Find the force on each side and the net force. Then rotate the loop 90 degrees so B lies in its plane along the long sides; find forces again. (Topic 6 names what remains.)
7. A loudspeaker voice coil has total wire length 8.0 m in a radial field B = 0.80 T, arranged so force is axial. Find force at I = 0.50 A, and the BL product. What current gives 10 N?
8. A power line carries 500 A. A parallel telephone cable 2.0 m away carries (in the worst case) 0.10 A in the same direction. Find F/L between them. Is mechanical force the reason power and signal cables are separated? What is?

## Essay prompts

1. Explain to an electrician why switchboard busbars need bracing even though normal currents produce negligible force, using the I² scaling and a numerical fault example. Why does the force arrive as a sudden blow rather than a steady push?
2. The magnetic force on each charge does no work, yet a motor lifts a load. Resolve the paradox completely: follow one charge in a moving wire, identify the back-EMF, and state where the energy comes from and what limits the motor's speed.
3. Parallel currents attract, antiparallel repel. Derive the direction from first principles (field of one wire, force on the other) with a clear diagram described in words, then explain why a coaxial cable exerts no net magnetic force on its surroundings and radiates little interference.

## Solutions

1. F = ILB = 4.0 × 0.25 × 0.60 = 0.60 N. At 60 degrees: 0.60 × sin 60 ≈ 0.52 N. At θ = 0: zero.
2. F = 2.0 × 0.40 × 0.35 = 0.28 N. For 1.0 N: I = F/(LB) = 1.0/(0.40 × 0.35) ≈ 7.1 A.
3. F/L = 2 × 10⁻⁷ × 8.0 × 8.0/0.050 ≈ 2.6 × 10⁻⁴ N/m, repulsive for opposite currents. Same magnitude, attractive, for same-direction currents.
4. F/L = 2 × 10⁻⁷ × (3.0 × 10⁴)²/0.15 = 1200 N/m. Over a 0.50 m clamp spacing, about 600 N per interval, applied as an impulse. Bracing is structural, not cosmetic.
5. B = mg/(IL) = 0.030 × 9.8/(1.5 × 0.15) ≈ 1.3 T. Direction: force up means I × B points up; e.g. if B points horizontally away from you, current must flow to your left (verify: left cross away = up, using axes). Any equivalent correct pairing earns credit; the invariant is **L** × **B** vertical.
6. B perpendicular to plane: each side feels F = ILB in the plane, perpendicular to that side: long sides 2.0 × 0.10 × 0.30 = 0.060 N each, opposite directions; short sides 0.030 N each, opposite. Net force zero. B in plane along long sides: long sides parallel to B, no force; short sides perpendicular, F = 0.030 N each, opposite directions, separated by 0.10 m — a couple, i.e. pure torque, Topic 6.
7. F = ILB = 0.50 × 8.0 × 0.80 = 3.2 N. BL = 6.4 N/A (equivalently T·m). For 10 N: I = 10/6.4 ≈ 1.6 A.
8. F/L = 2 × 10⁻⁷ × 500 × 0.10/2.0 = 5.0 × 10⁻⁶ N/m, utterly negligible mechanically. Separation is for induced interference (changing current induces voltage in the signal loop, em-faraday-induction) and for safety and fault clearance, not for steady magnetic force.

## Summary

Summing q**v** × **B** over a wire's drifting charges gives **F** = I**L** × **B**, magnitude ILB sin θ, direction by the right-hand rule with conventional current. In uniform B only a wire's endpoints matter and a closed loop feels no net force. Parallel wires attract or repel with F/L = μ₀I₁I₂/(2πd), negligible at load currents and structural at fault currents. You can now compute conductor forces, size bracing and loudspeaker BL, and balance magnetic force against weight to measure B. Forward: Topic 6 turns the loop's zero net force into torque, the basis of motors and meters.
