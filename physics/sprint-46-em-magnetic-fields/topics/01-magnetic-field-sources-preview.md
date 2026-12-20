# Topic 1 — The Magnetic Field and Where It Comes From

Hold a compass near a wire carrying direct current and the needle swings. Switch the current off and it returns to pointing roughly north. Put a small magnet on a refrigerator door and it stays, defying gravity, with no visible connection. Move a magnet toward a coil connected to a meter and, only while it moves, a current appears. These are the facts this sprint organises. The previous sprints dealt with charges at rest and the electric field **E** they make. Now charges move. Moving charge makes a second field, the **magnetic field**, symbol **B**, and that field pushes on other moving charges. Almost every motor, generator, loudspeaker, relay, and magnetic sensor you will ever repair works by that one sentence.

## What B is, operationally

**Magnetic field B** is a vector field: at every point in space it has a magnitude and a direction. Its SI unit is the **tesla**, symbol T. One tesla is large. The Earth's field at the surface is about 25 to 65 μT (microtesla, 10⁻⁶ T), depending on place. A refrigerator magnet produces a few millitesla (10⁻³ T) at its face, roughly a hundred times the Earth's field, which is why it wins against the compass. A strong laboratory electromagnet reaches 1 to 2 T. The magnets in an MRI scanner are 1.5 T or 3 T over a volume big enough for a body, which is an engineering achievement, not a casual number. Superconducting research magnets exceed 20 T. A smaller unit still in use on instrument datasheets is the **gauss**: 1 T = 10⁴ gauss, so the Earth's roughly 50 μT is about 0.5 gauss. Convert before calculating; mixing gauss and tesla is a factor-of-10⁴ error.

Operationally, B is defined by the force it exerts on a moving charge, which Topic 2 states in full: a charge q moving at velocity **v** feels **F** = q **v** × **B**. The cross product means the force is perpendicular to both v and B. For now, take the consequence: B's direction at a point is the direction in which a compass needle's north end points, and also the direction along which a moving charge feels no magnetic force at all. That second clause sounds odd but is the sharpest definition: shoot charges through a region in different directions; the one direction with zero deflection is the direction of B (or its exact opposite, settled by the compass or the right-hand rule).

## Field lines and poles

**Magnetic field lines** are drawn like electric field lines: tangent to B at each point, denser where B is stronger. Outside a bar magnet they leave the north pole, curve around, and enter the south pole. Inside the magnet they continue from south to north, closing the loop. That closure is the key difference from electrostatics: electric field lines begin and end on charges, but magnetic field lines have no beginnings or ends. There is no isolated **magnetic monopole**, no single north pole you can cut free. Cut a bar magnet in half and you get two smaller magnets, each with both poles. Cut again, same result, down to atomic scale. Every magnetic source is, at bottom, a dipole: a north-south pair that cannot be separated.

> **Misconception:** "The north pole of a magnet is a lump of magnetic charge, like a positive electric charge, and field lines start there." No. If that were true, cutting the magnet would isolate the lump. It never does. The lines pass through the magnet's interior; the pole is just where they exit the surface most densely. Treating poles as charges is a sometimes-useful approximation for force estimates between distant magnets, but it is not what is there.

## Sources preview: currents and magnetised matter

First, **electric currents**. A long straight wire carrying current I produces a field circling the wire, magnitude at distance r:

$$ B = μ₀I/(2πr) $$

where μ₀ = 4π × 10⁻⁷ T·m/A is the **permeability of free space**. Direction by the right-hand rule: thumb along conventional current, fingers curl along B. For I = 10 A at r = 0.050 m, B = (4π × 10⁻⁷ × 10)/(2π × 0.050) = 4.0 × 10⁻⁵ T = 40 μT, comparable to the Earth's field. That is why a compass held near a car battery cable deflects, and why current measurement by magnetic sensing (a clamp meter) works: the field outside the wire is proportional to the current inside it, no electrical contact needed.

Second, **magnetised matter**: permanent magnets and iron cores. Inside atoms, electrons have orbital motion and an intrinsic property called spin, each contributing a tiny magnetic dipole moment (Topic 7). In most materials these cancel. In ferromagnetic materials — iron, nickel, cobalt, and their alloys — neighbouring atomic moments align in domains, and a strong applied field can align the domains, giving a large net B. A permanent magnet is matter whose domains stay aligned after the aligning field is removed. So the honest summary is: all B comes from moving charge, either current you drive through copper or atomic-scale motion locked into a material. The next sprint makes this quantitative with Ampère's law; here, use the preview formulas as measuring sticks.

Two more preview results worth memorising by shape. At the centre of a circular loop of N turns, radius R, current I:

$$ B = μ₀NI/(2R) $$

Inside a long **solenoid** — a coil wound as a helix, n turns per metre, current I — the field is nearly uniform and parallel to the axis:

$$ B = μ₀nI $$

## Superposition, briefly

Magnetic fields **superpose**: the total B at a point is the vector sum of the fields from all sources, exactly as with E. Two magnets, a wire and the Earth, a motor and a steel frame — add vectors, not magnitudes. Cancellation is possible: a pair of coils (Helmholtz coils) can cancel the Earth's field in a small volume for sensitive experiments, and twisted-pair cable works because the two opposite currents' fields nearly cancel at a distance, reducing interference both emitted and received.

## Worked checks

**Check 1 — wire versus Earth.** A starter-motor cable carries 100 A. At what distance does its field equal 50 μT? From B = μ₀I/(2πr), r = μ₀I/(2πB) = (2 × 10⁻⁷ × 100)/(5.0 × 10⁻⁵) = 0.40 m. Units: (T·m/A × A)/T = m, correct. Within about 40 cm of that cable, its field dominates a compass. Limiting case: double the current, double the distance; the 1/r falloff is slow, which is why magnetic interference reaches farther than intuition suggests.

**Check 2 — solenoid turns.** You need B = 0.010 T inside an air-core solenoid at I = 0.50 A. n = B/(μ₀I) = 0.010/(4π × 10⁻⁷ × 0.50) ≈ 1.6 × 10⁴ turns/m, or 16 turns per millimetre — impossible with ordinary wire in one layer, feasible only as many layers, which then changes the geometry. The calculation's job is to deliver that verdict early. With an iron core multiplying B by, say, 200, n drops to about 80 turns/m, trivial. That is why relays and solenoids have iron.

## Calculation exercises

1. Convert to tesla: (a) 0.5 gauss, (b) 250 gauss, (c) 1.5 × 10⁴ gauss. Convert 0.35 T to gauss.
2. A long wire carries 3.0 A. Find B at r = 2.0 cm and at r = 20 cm. By what factor does B fall, and why is it not the factor of 100 an inverse-square law would give?
3. A loop of N = 50 turns, R = 4.0 cm, carries 1.5 A. Find B at its centre.
4. A solenoid has 800 turns over a length of 0.20 m and carries 2.5 A. Find n and the interior B (air core).
5. What current in a single straight wire gives B = 1.0 mT at r = 1.0 cm? Comment on whether you would want that wire in a wall.
6. Two long parallel wires 10 cm apart carry 5.0 A in the same direction. Find B at the midpoint, and at a point 10 cm beyond one wire on the line joining them. State directions relative to the wires.
7. A solenoid with n = 2000 turns/m must produce 0.050 T (air core). Find the required current. If an iron core multiplies the field by 300 at the same current, what current then suffices (idealised)?
8. The Earth's field is 50 μT. A bar magnet gives 5.0 mT at its face, falling roughly as a dipole. Estimate the ratio at the face, and state why a compass 1 m away may still point north while one touching the magnet does not.

## Essay prompts

1. Explain to a shopkeeper why cutting a magnet in half never gives a lone north pole, and what that tells you about where magnetism really comes from.
2. "A stationary charge near a strong magnet must feel a force; the field is there." Attack this using the operational definition of B. What would you actually observe with a charged balloon near an MRI magnet, and what else (gravity, E fields, air currents) might fool you?
3. A clamp meter measures current without touching the conductor, but a compass near the same cable gives a wrong heading. Explain both from B = μ₀I/(2πr) and superposition. Why does twisting the pair of wires reduce both effects?

## Solutions

1. (a) 5 × 10⁻⁵ T. (b) 0.025 T. (c) 1.5 T. 0.35 T = 3500 gauss.
2. B = 2 × 10⁻⁷ × 3.0/r. At 0.020 m: 3.0 × 10⁻⁵ T. At 0.20 m: 3.0 × 10⁻⁶ T. Factor 10, because B from a line source falls as 1/r, not 1/r²; the source is extended, not a point.
3. B = μ₀NI/(2R) = (4π × 10⁻⁷ × 50 × 1.5)/(0.080) ≈ 1.2 × 10⁻³ T.
4. n = 800/0.20 = 4000 turns/m. B = μ₀nI = 4π × 10⁻⁷ × 4000 × 2.5 ≈ 0.013 T.
5. I = 2πrB/μ₀ = (2π × 0.010 × 1.0 × 10⁻³)/(4π × 10⁻⁷) = 50 A. That is a heavy current for house wiring; the field is easy, the heating is the problem.
6. At the midpoint each wire gives B = 2 × 10⁻⁷ × 5.0/0.050 = 2.0 × 10⁻⁵ T, but in opposite directions (fields circle each wire; between same-direction currents they oppose), so total B = 0. At 10 cm beyond one wire, distances are 0.10 m and 0.20 m, fields in the same direction: 1.0 × 10⁻⁵ + 0.50 × 10⁻⁵ = 1.5 × 10⁻⁵ T, perpendicular to the plane of the wires.
7. I = B/(μ₀n) = 0.050/(4π × 10⁻⁷ × 2000) ≈ 20 A. With the idealised core factor 300, about 0.066 A. Real cores saturate; the factor is not constant, a warning the next sprints quantify.
8. Ratio = 5.0 × 10⁻³/5.0 × 10⁻⁵ = 100 at the face. A dipole field falls roughly as 1/r³ at distance, so by 1 m the magnet's contribution can drop below the Earth's 50 μT, and superposition then points the needle north again. Near the face the magnet dominates by two orders of magnitude.

## Summary

B is a vector field measured in tesla, defined by its sideways push on moving charge, drawn as closed field lines with no monopoles, and sourced by currents and magnetised matter. Preview formulas B = μ₀I/(2πr), μ₀NI/(2R), and μ₀nI give honest magnitudes: tens of microtesla near wires and from the Earth, millitesla from small coils and fridge magnets, tesla only with iron or superconductors. You can now convert gauss, estimate fields from wires, loops, and solenoids, and use superposition to explain compass behaviour. Forward: Topic 2 states the force law **F** = q**v** × **B** in full; sources are derived in em-ampere-law.
