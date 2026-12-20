# 3. Gravitational Potential Energy and Potential

Lifting a 20 kg sack of cement onto a 1.5 m platform in a shop takes work, and the sack can give that work back by falling. Near the ground you learned U = mgh. That formula is a local approximation. Lift the sack 400 km to a space station and mgh fails badly, because g itself weakens along the way. This topic replaces mgh with the exact expression, valid from the workshop floor to the Moon, and shows exactly where mgh comes from.

## Potential energy for inverse-square gravity

**Gravitational potential energy** U(r) is defined so that the work done by gravity moving a mass m from r₁ to r₂ equals U(r₁) − U(r₂), or equivalently the work you must do against gravity (slowly, no kinetic energy change) equals U(r₂) − U(r₁). Gravity is a **conservative** force: that work depends only on endpoints, not path. Integrating F = −μ m/r² (negative sign: inward) gives, choosing U = 0 at infinite separation,

$$U(r) = − G M m / r = − μ m / r$$

The negative sign is the content: a bound mass has negative potential energy relative to the zero at infinity. You must supply positive work +μ m/r to take it from r to infinity and rest there. That required work is the binding energy, and Topic 7 turns it into escape velocity.

**Gravitational potential** Φ (phi) is potential energy per unit mass: Φ(r) = U/m = −μ/r, units J/kg = m²/s². Like g = F/m, it is a property of place. The field is the (negative) slope of the potential: g_r = −dΦ/dr. Check: dΦ/dr = +μ/r², so −dΦ/dr = −μ/r², inward, correct. Where Φ changes steeply, g is strong; equipotential surfaces (constant Φ) are spheres around Earth, and moving along one costs no work — which is why an ideal circular orbit, staying at constant r, needs no engine to maintain its energy.

Constants: G = 6.674×10⁻¹¹ N·m²/kg², M_E = 5.97×10²⁴ kg, R_E = 6.37×10⁶ m, μ_E = 3.984×10¹⁴ m³/s².

## Numbers that set the scale

At Earth's surface, Φ = −μ_E/R_E = −3.984×10¹⁴/6.37×10⁶ ≈ −6.25×10⁷ J/kg = −62.5 MJ per kilogram. Every kilogram you own sits in a 62.5 MJ energy well relative to infinity. At 400 km altitude, Φ = −3.984×10¹⁴/6.77×10⁶ ≈ −58.9 MJ/kg. At geostationary radius 42,164 km, Φ ≈ −9.45 MJ/kg. The differences are the lifting costs: surface to 400 km costs ΔΦ ≈ 3.70 MJ/kg in potential energy alone. Compare mgh with constant g: 9.81 × 400,000 ≈ 3.92 MJ/kg — a 6% overestimate, because g weakens. Surface to geostationary: exact ΔΦ = 62.5 − 9.45 ≈ 53.1 MJ/kg; mgh would give 9.81 × 3.58×10⁷ ≈ 351 MJ/kg, wrong by a factor of 6.6. Approximation domains matter, and now you can see the boundary numerically.

Where does mgh come from? For a small height change h above R_E, ΔΦ = μ_E(1/R_E − 1/(R_E+h)) ≈ (μ_E/R_E²)·h = g·h, using 1/(1+x) ≈ 1−x for small x = h/R_E. So mgh is the first-order Taylor expansion of the exact U, valid when h is small compared with 6370 km. For a building, a hill, even a 10 km flight, mgh is excellent. For orbits, use −μ m/r.

## Energy conservation with gravity

Total mechanical energy E = K + U = (1/2)mv² − μ m/r is constant when only gravity acts (no drag, no thrust). This one equation governs falling, projectile arcs at large scale, and orbit shapes. Sign of E classifies the motion: E < 0 bound (ellipse, cannot reach infinity); E = 0 marginally unbound (parabola, arrives at infinity at rest); E > 0 unbound (hyperbola, arrives with speed to spare). Topics 6 and 7 are this paragraph with algebra.

Worked check — falling from rest at altitude: a mass dropped from rest at r = 2R_E reaches the surface with (1/2)mv² = μ m(1/R_E − 1/(2R_E)) = μ m/(2R_E), so v = √(μ_E/R_E) ≈ 7.91 km/s. That is the surface circular-orbit speed (Topic 4) appearing again — not a coincidence, both are √(μ/R_E). From infinity, impact speed would be √(2μ_E/R_E) ≈ 11.2 km/s, the escape speed in reverse. Energy bookkeeping gives these without integrating any trajectory.

## Worked example 1: cost of lifting to station altitude

Lift 1000 kg from surface to 400 km, ending at rest relative to Earth (ignore rotation and drag). ΔU = m ΔΦ = 1000 × 3.70×10⁶ = 3.70×10⁹ J = 3.70 GJ ≈ 1030 kWh. At R$0.80/kWh that energy, as electricity, costs about R$820. Yet launching 1000 kg to orbit costs millions of reais. The gap is not energy price; it is that the payload must also gain orbital kinetic energy (Topic 4: about 29.4 MJ/kg, eight times the potential gain), the rocket must lift its own fuel, and most energy leaves as exhaust heat. Potential energy is the small part of the launch bill. Knowing which term dominates is engineering judgement.

## Worked example 2: potential difference and a hydroelectric check

A dam drops water 100 m. Per kilogram, ΔU = mgh ≈ 981 J. A flow of 1000 m³/s is 10⁶ kg/s, so power = 10⁶ × 981 ≈ 9.8×10⁸ W ≈ 980 MW before losses. Itaipu-scale numbers come from exactly this multiplication: mass flow times g times head. Here mgh is the right formula (100 m against 6370 km), and using −μ m/r would give the same answer to five significant figures. Choose the formula whose approximation error is below your other uncertainties — turbine efficiency (~90%) dominates here, not gravity theory.

> **Misconception:** "Potential energy is positive mgh, so U = −μ m/r must be a different, contradictory quantity, and negative energy is nonsense." No: potential energy is defined only up to an additive constant; only differences are physical. mgh sets zero at the ground; −μ m/r sets zero at infinity. Near the surface they differ by almost exactly the constant μ m/R_E, and their differences agree. Negative U simply means "bound relative to the chosen zero" — you must add energy to get out. Bank balances can be negative for the same bookkeeping reason.

## Exercises

1. Compute Φ at Earth's surface and at altitude 1000 km, in MJ/kg. What is ΔΦ between them?
2. A 500 kg satellite is raised from surface to 400 km altitude (ending at rest relative to Earth, idealised). Compute ΔU. Compare with mgh using g = 9.81.
3. Show that for h = 10 km, mgh and the exact ΔU per kg agree to better than 0.2%. Compute both.
4. A mass falls from rest at r = 3R_E to the surface. Find its impact speed, ignoring air. Compare with 7.91 and 11.2 km/s.
5. Compute U for a 1000 kg object at geostationary radius. How much work to move it from there to infinity, ending at rest?
6. An object at r = 2R_E has speed 4.0 km/s. Compute E per kg and state whether it is bound. What speed at that r makes E = 0?
7. Water falls 50 m through a turbine at 200 m³/s. Estimate power at 90% efficiency. State which potential-energy formula you used and why it suffices.
8. Φ(r) = −μ/r. Compute −dΦ/dr and confirm it gives the field of Topic 2, including direction. What are the units of Φ?

## Solutions

1. Φ_surface ≈ −62.5 MJ/kg. r = 7.37×10⁶ m: Φ = −3.984×10¹⁴/7.37×10⁶ ≈ −54.1 MJ/kg. ΔΦ ≈ 8.4 MJ/kg.
2. ΔU = 500 × 3.70×10⁶ ≈ 1.85×10⁹ J. mgh = 500 × 9.81 × 4×10⁵ ≈ 1.96×10⁹ J, about 6% high.
3. mgh per kg = 9.81 × 10⁴ = 98,100 J/kg. Exact: μ_E(1/R_E − 1/(R_E+10⁴)) ≈ 3.984×10¹⁴ × (10⁴/(6.37×10⁶ × 6.38×10⁶)) ≈ 98,000 J/kg. Difference ≈ 0.15%, of order h/R_E. Fine for any building or flight calculation.
4. (1/2)v² = μ_E(1/R_E − 1/(3R_E)) = (2/3)μ_E/R_E. v = √(4μ_E/(3R_E)) = √(4/3) × 7.91 ≈ 9.13 km/s. Between circular speed and escape speed, as expected: dropped from finite height, faster than from 2R_E (7.91), slower than from infinity (11.2).
5. U = −μ_E m/r = −3.984×10¹⁴ × 1000/4.2164×10⁷ ≈ −9.45×10⁹ J. Work to infinity = +9.45 GJ. Note this is less than the 62.5 GJ needed from the surface for the same mass.
6. E/m = (1/2)(4000)² − 3.984×10¹⁴/(1.274×10⁷) = 8.0×10⁶ − 3.13×10⁷ ≈ −2.33×10⁷ J/kg. Negative: bound. E = 0 needs (1/2)v² = 3.13×10⁷, v ≈ 7.91 km/s — escape speed at 2R_E, which equals surface circular speed. Patterns like this are checks, not coincidences.
7. Mass flow 2×10⁵ kg/s. Power = 0.90 × 2×10⁵ × 9.81 × 50 ≈ 8.8×10⁷ W ≈ 88 MW. mgh suffices: 50 m/R_E ≈ 8×10⁻⁶ fractional error, far below efficiency uncertainty.
8. dΦ/dr = +μ/r², so −dΦ/dr = −μ/r²: magnitude μ/r², negative sign meaning inward if r points outward. Matches g(r) = μ/r² toward the centre. Φ units: J/kg = m²/s².

## Essay prompts

1. Explain to a shopkeeper why lifting a sack to a shelf and launching a satellite are the same energy idea at different scales, and why mgh must be abandoned for the satellite. Give the factor by which mgh errs for geostationary altitude.
2. "Negative total energy means bound." Explain this without formulas first, then with E = (1/2)mv² − μ m/r. What does E = 0 correspond to physically?
3. Launch energy as electricity would cost under R$1000 per tonne to station altitude, yet launch costs millions. Account for the discrepancy term by term. Which terms are physics and which are engineering/economics?

## Summary

Exact gravitational potential energy is U(r) = −μ m/r with zero at infinity; potential Φ = −μ/r is energy per unit mass, and g is its negative slope. Surface Φ ≈ −62.5 MJ/kg; raising 1 kg to 400 km costs 3.70 MJ of potential energy. mgh is the small-h approximation, excellent locally, disastrous at orbital altitudes. Total energy E = (1/2)mv² − μ m/r is conserved under gravity alone, and its sign decides bound versus unbound motion.

What you can now do: compute lifting costs at any altitude, recover mgh as a limit, and classify motion by the sign of E.

Forward link: Topic 4 adds circular motion to get orbit speed; Topic 7 sets E = 0 to get escape velocity. Potential Φ returns in electromagnetism as electric potential, with the same mathematics.
