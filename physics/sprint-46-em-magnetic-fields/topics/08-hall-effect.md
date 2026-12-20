# Topic 8 — The Hall Effect

Pass a current through a flat strip of material, apply a magnetic field perpendicular to the strip, and a voltage appears across its width — sideways, where no battery is connected. Reverse the field and the voltage reverses. This is the **Hall effect**, discovered by Edwin Hall in 1879, decades before the electron was identified, and it remains the standard way to measure magnetic fields, sense current without contact, detect position and rotation in motors and vehicles, and determine whether a semiconductor's carriers are negative or positive. It is also the Lorentz force made visible inside a conductor: Topic 2's sideways push, balanced by an electric field the charges themselves create. This topic derives the Hall voltage, reads its sign, and works the sensor numbers.

## Derivation: sideways push, sideways pile-up

Take a flat conducting strip: current I along its length (x direction), width w across (y direction), thickness t (z direction). Apply B along z, perpendicular to the flat face. The drifting charge carriers, charge q, drift velocity v_d along the current (for electrons, drift is opposite conventional current; keep q signed and be careful), feel magnetic force q**v** × **B** sideways, along ±y depending on the sign of q. Carriers pile up on one edge of the strip. That pile-up is separated charge, so it creates a transverse electric field E_H across the width, which pushes back on the carriers with force qE_H. Pile-up continues until the two forces cancel:

$$ qE_H = qv_d B, E_H = v_d B $$

Now eliminate v_d using current. If n is the number of carriers per cubic metre, current density J = n|q|v_d and I = J × (cross-section) = n|q|v_d w t. Solving for v_d and substituting, the width w cancels:

$$ V_H = IB/(n|q|t) $$

Read the formula as a designer. Hall voltage grows with current and field, and is larger for thinner samples and fewer carriers. Metals, with n around 10²⁸ to 10²⁹ per cubic metre, give microvolt-scale signals; semiconductors, with n many orders smaller, give millivolts to volts. That is why Hall sensors are semiconductor devices, and why the effect was hard to measure in 1879 with metal foils and galvanometers.

## The sign tells you the carrier

The pile-up edge reveals the sign of q. With current and B fixed, electrons (q negative) accumulate on the opposite edge from positive carriers (holes, in semiconductor language). So the polarity of V_H distinguishes n-type from p-type material directly. Historically this was evidence that conduction in metals is by negative charges, and it later revealed that some semiconductors conduct as if by positive charges — holes, the absence of an electron in a nearly full band, behaving as a positive carrier. The Hall sign is not a convention to memorise; derive it each time from q**v** × **B** with your axes written down, and check by reversing B in your head: V_H must flip.

> **Misconception:** "The Hall voltage is induced by the changing field, like a generator." No. The Hall effect works with a perfectly static B and steady current; nothing changes in time. It is a force balance on drifting carriers, not electromagnetic induction. Confusing the two leads to expecting V_H to vanish for DC fields — the opposite of the truth, since DC field measurement is the Hall sensor's main job. Induction (em-faraday-induction) needs changing flux; Hall needs moving charge in a field.

## Magnitudes: metal versus semiconductor

Copper: n = 8.5 × 10²⁸ m⁻³. Strip thickness t = 1.0 mm, I = 0.10 A, B = 0.50 T. V_H = IB/(net) = 0.10 × 0.50/(8.5 × 10²⁸ × 1.602 × 10⁻¹⁹ × 1.0 × 10⁻³) ≈ 3.7 × 10⁻⁹ V. Nanovolts: unmeasurable in any ordinary setup, buried under thermal voltages at contacts. Even at I = 10 A and t = 0.10 mm, V_H rises only to about 3.7 μV. Metals are hopeless Hall materials, which is a statement about n, not about the effect.

Semiconductor: n = 1.0 × 10²² m⁻³, t = 0.50 mm, I = 1.0 A, B = 0.20 T. V_H = 1.0 × 0.20/(1.0 × 10²² × 1.602 × 10⁻¹⁹ × 5.0 × 10⁻⁴) ≈ 0.25 V. A quarter of a volt, trivially measured. Real Hall elements run at milliamperes, not amperes, giving millivolt signals amplified on-chip; integrated Hall sensors output volts proportional to B, ratiometric to supply, ready for a microcontroller. Sensitivity of a typical linear Hall sensor is of order 1 to 10 mV per millitesla. A digital Hall switch instead thresholds the signal: output flips when B crosses a few millitesla, giving clean position and speed pulses — the sensor in brushless motor commutation, bicycle speedometers, and phone flip covers.

## Applications and design reading

Current sensing: a Hall element near a conductor measures B proportional to I (Topic 1's wire field), isolated electrically from the conductor. Clamp meters and battery current sensors in vehicles work this way, measuring DC, which current transformers cannot. Position and speed: a magnet on a rotating shaft sweeps B past a Hall switch once per revolution or per pole; counting pulses gives speed, and three sensors at 120 degrees commutate a brushless motor. Field measurement: gaussmeters are calibrated Hall probes; the probe must be oriented perpendicular to B, since V_H responds to the component along the strip normal — rotate the probe and the reading follows cos of the angle, which is how you find a field's direction by maximising the reading. Materials science: Hall measurements give n and carrier sign, and combined with resistivity, carrier mobility. Each application is V_H = IB/(nqt) with a different variable treated as unknown.

## Worked checks

**Check 1 — finding n from V_H.** A strip t = 1.0 mm carries I = 0.20 A in B = 0.40 T; measured V_H = 2.0 μV. n = IB/(e t V_H) = 0.20 × 0.40/(1.602 × 10⁻¹⁹ × 1.0 × 10⁻³ × 2.0 × 10⁻⁶) ≈ 2.5 × 10²⁶ m⁻³. That is between metal and semiconductor — a heavily doped semiconductor or a poor metal. Units: A·T/(C·m·V) = (C/s)(N/(A·m))/(C·m·J/C) simplifies to 1/m³. Trust the algebra but verify once, as here.

**Check 2 — sensor sensitivity.** A Hall element n = 5.0 × 10²¹ m⁻³, t = 0.20 mm, driven at I = 5.0 mA. V_H per tesla: I/(net) = 5.0 × 10⁻³/(5.0 × 10²¹ × 1.602 × 10⁻¹⁹ × 2.0 × 10⁻⁴) ≈ 31 V/T, i.e. 31 mV per millitesla before amplification. In Earth's 50 μT field that is 1.6 mV — measurable, which is why Hall devices can serve as compasses, though magnetoresistive sensors usually win that job. In a motor's 0.10 T gap field, 3.1 V. Range and sensitivity trade through I and amplifier gain.

**Check 3 — sign derivation.** Current along +x, B along +z (out of the strip face toward you). Conventional current +x means electron drift −x. Force on electron: q**v** × **B** with q negative, v along −x, B along +z: (−x) cross (+z) = +y for v × B, times negative q gives −y. Electrons pile at the −y edge, making it negative; V_H measured as V(+y edge) − V(−y edge) is positive. For holes drifting +x with positive q: (+x) cross (+z) = −y, holes pile at −y edge, making it positive, V_H negative by the same lead definition. Opposite signs, as claimed. If your derivation gives the same sign for both, you dropped the electron's drift direction or its charge sign — the two standard slips.

## Calculation exercises

1. A semiconductor strip n = 2.0 × 10²² m⁻³, t = 0.40 mm, I = 0.50 A, B = 0.30 T. Find V_H.
2. A copper strip t = 0.20 mm carries I = 5.0 A in B = 1.0 T, n = 8.5 × 10²⁸ m⁻³. Find V_H and comment on measurability.
3. A Hall probe reads V_H = 12 mV at I = 10 mA, with element n = 1.0 × 10²² m⁻³, t = 0.30 mm. Find B.
4. From a measurement: I = 0.10 A, B = 0.60 T, t = 0.50 mm, V_H = 45 mV. Find n. Is this metal-like or semiconductor-like?
5. A strip width w = 5.0 mm shows V_H = 8.0 mV. Find E_H. If B = 0.40 T, find carrier drift speed from E_H = v_d B.
6. A Hall current sensor sits 1.0 cm from a long wire. The element gives 20 mV per millitesla at its terminals (after amplification). What output change corresponds to wire current changing by 10 A? Use B = μ₀I/(2πr).
7. A digital Hall switch triggers at B = 3.0 mT. A small magnet μ = 0.050 A·m² approaches along its axis. Estimate the trigger distance using the dipole axis formula. Why is this only an estimate at close range?
8. Two strips, same I, B, t: one n-type n = 1.0 × 10²² m⁻³, one p-type with hole density 4.0 × 10²² m⁻³. Compare V_H magnitudes and signs (same lead arrangement).

## Essay prompts

1. Explain the Hall effect to a technician replacing a crankshaft position sensor: what the sensor actually measures, why it works at zero speed while an inductive pickup does not, and what failures (gap, magnet damage, wiring) do to the signal.
2. "Hall voltage proves current is carried by positive charges moving with the current." Attack or defend using the sign derivation. How did the effect historically reveal carrier sign, and what is a hole, physically?
3. Design a DC clamp meter around a Hall element: where the element sits, what B it sees per ampere, how you would calibrate and zero it, and what errors stray fields and core saturation introduce. Compare with a shunt resistor for measuring battery current.

## Solutions

1. V_H = IB/(net) = 0.50 × 0.30/(2.0 × 10²² × 1.602 × 10⁻¹⁹ × 4.0 × 10⁻⁴) ≈ 0.117 V, about 0.12 V.
2. V_H = 5.0 × 1.0/(8.5 × 10²⁸ × 1.602 × 10⁻¹⁹ × 2.0 × 10⁻⁴) ≈ 1.8 × 10⁻⁶ V = 1.8 μV. Measurable only with careful low-noise amplification and offset cancellation; impractical as a sensor, fine as a physics demonstration.
3. B = V_H n e t/I = 0.012 × 1.0 × 10²² × 1.602 × 10⁻¹⁹ × 3.0 × 10⁻⁴/0.010 ≈ 0.58 T.
4. n = IB/(e t V_H) = 0.10 × 0.60/(1.602 × 10⁻¹⁹ × 5.0 × 10⁻⁴ × 0.045) ≈ 1.7 × 10²² m⁻³. Semiconductor-like, six orders below copper.
5. E_H = V_H/w = 8.0 × 10⁻³/5.0 × 10⁻³ = 1.6 V/m. v_d = E_H/B = 1.6/0.40 = 4.0 m/s. Fast drift implies low carrier density, consistent with a semiconductor.
6. ΔB = μ₀ΔI/(2πr) = 2 × 10⁻⁷ × 10/0.010 = 2.0 × 10⁻⁴ T = 0.20 mT. Output change = 0.20 × 20 mV = 4.0 mV. Small; practical clamp sensors use a magnetic core to concentrate flux through the element, multiplying sensitivity.
7. B = 1.0 × 10⁻⁷ × 2μ/r³ = 3.0 × 10⁻³ gives r³ = 1.0 × 10⁻⁷ × 0.10/3.0 × 10⁻³ ≈ 3.3 × 10⁻⁶, r ≈ 0.015 m = 1.5 cm. Estimate only, because at distances comparable to the magnet's size the dipole approximation fails and the near field depends on shape.
8. V_H magnitude inversely proportional to carrier density: p-type strip gives one quarter the magnitude, 0.25 times the n-type value. Signs opposite for the same current, field, and lead arrangement, because carrier charge sign flips the pile-up edge.

## Summary

In a current-carrying strip in perpendicular B, carriers pile sideways until the Hall field E_H = v_d B cancels the magnetic push, giving V_H = IB/(nqt) across the width. Sign reveals carrier type; magnitude is nanovolts in metals and millivolts to volts in semiconductors, which is why Hall sensors are semiconductor devices measuring field, current, position, and speed. You can now derive V_H, extract n from measurements, and read sensor sensitivities and trade-offs from the formula. Forward: em-ampere-law derives where B comes from — currents and magnetised matter — completing the force laws of this sprint with their sources.
