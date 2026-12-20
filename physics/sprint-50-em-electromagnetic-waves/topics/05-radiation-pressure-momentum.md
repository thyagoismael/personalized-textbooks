# Topic 5 — Radiation Pressure and Momentum

A solar sail has no engine, no fuel, and no exhaust, yet sunlight pushes it. The push is feeble — about the weight of a paperclip spread over a football field — but in space, applied for years with no friction, feeble and continuous wins. The same push, vastly amplified, is what a laser uses to trap atoms and what radiation pressure inside a star helps support against gravity. This topic derives the push from momentum conservation: an electromagnetic wave carrying energy U also carries momentum U/c, and absorbing or reflecting the wave transfers that momentum to matter.

## Momentum carried by a wave

For a plane wave in vacuum, the momentum density — momentum per volume — is S/c², pointing along travel. Integrated over a packet of wave with total energy U, the total momentum magnitude is:

$$ p = U/c $$

This relation, p = U/c, is the zero-mass limit of the relativistic relation U² = (pc)² + (mc²)², and later the photon relation: a photon of energy hf carries momentum hf/c = h/λ. Classical electromagnetism and quantum theory agree on the momentum bookkeeping. You do not need photons for this topic; Maxwell's equations plus momentum conservation give p = U/c. But remember the formula, because optics, atomic physics, and relativity all reuse it.

Units check: U/c has units J/(m/s) = (kg·m²/s²)/(m/s) = kg·m/s, correct for momentum. Magnitude check: one joule of light carries momentum 1/(3.00 × 10⁸) = 3.3 × 10⁻⁹ kg·m/s. A 1 g mass moving at 3.3 μm/s carries the same. Light momentum is real and usually negligible, because c in the denominator is enormous. The art is knowing when "usually" fails: in space over long times, in precision measurement, and at laser intensities far above sunlight.

> **Misconception:** "Radiation pressure is just heating: the surface gets hot and expands, or gas pushes it." Heating is a separate, often larger, effect in air, and early experiments were confounded by it. True radiation pressure exists in vacuum, acts instantly with the light, and doubles on reflection compared with absorption at the same intensity — a signature no thermal effect reproduces cleanly. Crookes radiometer vanes spin mainly from gas effects, not from radiation pressure; do not cite it as proof.

## Pressure on absorbing and reflecting surfaces

**Radiation pressure** P_rad is force per area, unit pascal, Pa = N/m². Consider intensity I incident normally on a surface. In time Δt, energy per area IΔt arrives, carrying momentum per area IΔt/c. If the surface absorbs it all, that momentum is transferred to the surface. Force per area is momentum per area per time:

$$ P_rad = I/c        (complete absorption, normal incidence) $$

If the surface reflects perfectly, the wave's momentum reverses: from +U/c to −U/c, a change of 2U/c transferred to the surface:

$$ P_rad = 2I/c        (perfect reflection, normal incidence) $$

For partial reflection with reflectivity R, the fraction of intensity reflected, the pressure is P_rad = (1 + R)I/c, assuming the rest is absorbed and none transmitted. A transparent surface that transmits everything feels, ideally, no net pressure, although it can experience forces at each interface while the wave is inside; the net steady result for lossless transmission is zero momentum change. At oblique incidence, only the normal component of momentum reverses on reflection, giving a cos²θ factor for the normal pressure, with θ from the normal. Normal incidence is the case to master; state the angle assumption in every calculation.

Force follows from pressure times area, F = P_rad A, for uniform illumination. Equivalently, for total incident power P_inc absorbed, F = P_inc/c; reflected, F = 2P_inc/c. This power form is often fastest: a 1 W laser fully reflected exerts F = 2/(3.00 × 10⁸) = 6.7 × 10⁻⁹ N, about 7 nanonewtons. Small, and measurable with modern balances, torsion fibres, and levitated particles.

## Numbers: sunlight, sails, and stars

Sunlight at Earth, I ≈ 1360 W/m² at top of atmosphere: absorption pressure = 1360/(3.00 × 10⁸) = 4.5 × 10⁻⁶ Pa. Reflection doubles it to 9.1 × 10⁻⁶ Pa. Compare atmospheric pressure, about 10⁵ Pa: radiation pressure is ten orders of magnitude smaller. On a sail of area 1000 m², perfect reflection gives F ≈ 9.1 × 10⁻³ N, about the weight of one gram. On a 100 kg spacecraft, acceleration a = F/m ≈ 9 × 10⁻⁵ m/s². Over one year, Δv = a t ≈ 9 × 10⁻⁵ × 3.16 × 10⁷ ≈ 2900 m/s, if orientation and distance stayed favourable. That is the sail proposition in one line: negligible force, unlimited time, no propellant.

Inside stars the intensity is incomparably larger, and radiation pressure gradient helps support the star against gravitational collapse, especially in massive stars. In the laboratory, focused lasers reach intensities of 10¹⁶ W/m² and far beyond, giving pressures of 10⁸ Pa and more, enough to compress matter in inertial-confinement fusion research. Optical tweezers use radiation pressure and gradient forces to hold micrometre particles and cells with piconewton forces. Same formula, P_rad of order I/c, across more than twenty orders of magnitude in I. Scaling, not new physics, separates a solar sail from a fusion target.

> **Misconception:** "A mirror feels more pressure because it gets hotter, or because reflected light pushes twice as hard on the way out as a separate event." The factor of two is momentum reversal in a single accounting: incident momentum +U/c, reflected momentum −U/c, difference 2U/c delivered to the mirror. A perfect mirror ideally does not heat at all. Temperature is irrelevant to the factor of two.

## Momentum conservation as the method

Every radiation-pressure problem is a momentum-conservation problem. Identify incident momentum per time, outgoing momentum per time in each direction, and the difference is force on the object. This method handles cases the two memorised formulas do not: partial reflection, transmission, oblique incidence, a sail angled to steer, a dust grain absorbing sunlight and re-radiating heat isotropically. Re-radiation matters for spacecraft thermal design and for dust in the Solar System: absorbed sunlight carries momentum in the Sun-to-grain direction; thermal re-emission, if isotropic in the grain frame, carries no net momentum, so the grain feels the full absorption push. If re-emission is directional, it adds its own recoil, like a slow photon rocket.

## Worked checks

**Check 1 — sunlight on a roof.** Roof area 50 m², I = 1000 W/m², assume absorption. F = IA/c = 1000 × 50/(3.00 × 10⁸) = 1.7 × 10⁻⁴ N. The roof's weight is of order 10⁴ N. Radiation force is eight orders smaller; ignore it in structural design, include it in spacecraft design. Knowing which regime you are in is the skill.

**Check 2 — laser levitation scale.** What reflected laser power supports a 1.0 mg particle against gravity? Need F = mg = 1.0 × 10⁻⁶ × 9.8 = 9.8 × 10⁻⁶ N. With F = 2P/c, P = Fc/2 = 9.8 × 10⁻⁶ × 3.00 × 10⁸/2 = 1470 W. That is why optical levitation uses tiny particles, tight focusing, and resonant enhancement, not milligram masses on watt lasers. The calculation kills a bad design in one line; that is its job.

**Check 3 — energy and momentum consistency.** A pulse of energy U = 3.0 J is absorbed. Momentum delivered p = U/c = 1.0 × 10⁻⁸ kg·m/s. If delivered to a free 1.0 kg mass, Δv = 1.0 × 10⁻⁸ m/s. If the same 3.0 J were kinetic energy of the 1.0 kg mass, v = √(2U/m) = 2.4 m/s. Energy is a poor guide to momentum when c is involved; always divide by c explicitly.

## Calculation exercises

1. Intensity I = 1500 W/m² falls normally on a perfectly absorbing surface. Find radiation pressure. Repeat for perfect reflection.
2. A 2.0 W laser beam reflects perfectly from a mirror. Find the force on the mirror. What force if the mirror absorbs instead?
3. A solar sail of area 200 m², reflectivity R = 0.90, faces sunlight I = 1360 W/m². Find force, and acceleration of a 50 kg craft.
4. How long must the craft in Exercise 3 accelerate, at constant a, to gain Δv = 1000 m/s? State two reasons the real time differs.
5. A pulse of energy 0.50 J reflects from a free mirror of mass 0.010 kg, initially at rest. Find mirror recoil speed, ignoring the tiny energy taken by the mirror.
6. Radiation pressure at a star's surface region corresponds to I = 6.0 × 10⁷ W/m². Find absorption pressure in Pa and in atmospheres, 1 atm = 1.013 × 10⁵ Pa.
7. A dust grain absorbs sunlight I = 1360 W/m² over cross-section A = 1.0 × 10⁻¹² m² and re-radiates isotropically. Find the force. Compare with solar gravity on a grain of mass 1.0 × 10⁻¹⁵ kg at Earth distance, using g_sun ≈ 0.0059 m/s².
8. A beam of power 100 W is absorbed by a surface. Find force. The same beam is then focused, same total power, smaller spot. What happens to total force, and to local pressure? Explain.

## Essay prompts

1. Derive P_rad = I/c and 2I/c from momentum conservation, stating assumptions. Then explain the partial-reflection formula (1 + R)I/c.
2. A solar sail's force is about the weight of a gram, yet it is a serious propulsion proposal. Make the quantitative case, and name the conditions — distance from Sun, sail mass per area, mission duration — that decide whether it wins.
3. Crookes radiometer vanes spin in partial vacuum, black side trailing. Explain why this is mainly a gas effect, not radiation pressure, and how you would design an experiment to measure true radiation pressure.

## Solutions

1. Absorption: P = I/c = 1500/(3.00 × 10⁸) = 5.0 × 10⁻⁶ Pa. Reflection: 1.0 × 10⁻⁵ Pa.
2. Reflection: F = 2P/c = 4.0/(3.00 × 10⁸) = 1.33 × 10⁻⁸ N. Absorption: half, 6.7 × 10⁻⁹ N.
3. P_rad = (1 + R)I/c = 1.90 × 1360/(3.00 × 10⁸) = 8.6 × 10⁻⁶ Pa. F = P_rad A = 8.6 × 10⁻⁶ × 200 = 1.7 × 10⁻³ N. a = F/m = 1.7 × 10⁻³/50 = 3.4 × 10⁻⁵ m/s².
4. t = Δv/a = 1000/(3.4 × 10⁻⁵) = 2.9 × 10⁷ s, about 340 days. Real time differs because I falls as 1/r² as the craft recedes, sail angle must change for steering, and reflectivity and mass change over time.
5. Momentum delivered = 2U/c = 1.0/(3.00 × 10⁸) = 3.33 × 10⁻⁹ kg·m/s. Recoil v = p/m = 3.33 × 10⁻⁷ m/s.
6. P = I/c = 6.0 × 10⁷/(3.00 × 10⁸) = 0.20 Pa, about 2.0 × 10⁻⁶ atm. Even stellar-surface radiation pressure is small in atmospheres; inside the star, intensities are far higher.
7. F = IA/c = 1360 × 10⁻¹²/(3.00 × 10⁸) = 4.5 × 10⁻¹⁸ N. Solar gravity: F_g = m g_sun = 10⁻¹⁵ × 0.0059 = 5.9 × 10⁻¹⁸ N. Comparable: for small grains radiation pressure rivals gravity, which shapes comet tails and dust dynamics.
8. F = P/c = 100/(3.00 × 10⁸) = 3.3 × 10⁻⁷ N. Focusing does not change total force if all power is still absorbed, because total momentum per time is P/c. Local pressure rises as area shrinks, since P_rad = I/c and I rises. Total force and local pressure are different questions.

## Summary

A wave of energy U carries momentum p = U/c. Normal incidence on an absorber gives radiation pressure I/c; perfect reflection gives 2I/c; partial reflection gives (1 + R)I/c. Sunlight pressure is micro-pascals, negligible for structures, decisive for sails, dust, and precision optics over long times. You can now compute force from power or intensity, handle reflection factors, and judge by magnitude whether radiation pressure matters in a given design. Forward: Topic 6 maps the whole family of waves, from radio to gamma rays, on one spectrum.
