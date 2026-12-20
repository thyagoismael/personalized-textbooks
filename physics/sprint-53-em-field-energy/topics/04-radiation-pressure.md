# Topic 4 — Radiation Pressure

Sunlight pushes. The push is tiny on your skin, but it bends comet tails away from the Sun, perturbs satellite orbits enough that navigation must model it, and can propel a spacecraft with a large thin sail and no fuel. Radiation pressure is where energy flow becomes force. If a wave carries energy U and momentum U/c, then absorbing or reflecting it must change the momentum of the absorber. Pressure is that momentum change per area per time.

## Momentum carried by a wave

Topic 2 gave energy flux S and intensity I. A plane wave in vacuum also carries momentum density, momentum per volume, equal to S/c², pointing along travel. Since S = c u, momentum density is u/c. Total momentum in a wave packet of energy U is:

$$ p = U/c $$

Check units: joule divided by metre per second gives kg·m/s. Correct. This is not an analogy. It is required by Maxwell's equations and by relativity: for a massless carrier, E = pc. Topic 5 connects it to photons, p = h/λ.

When a wave hits a surface at normal incidence, meaning head-on, perpendicular to the surface, two ideal cases cover most estimates. Perfect absorption: wave momentum goes into the surface. Momentum delivered per area per time is intensity divided by c, so radiation pressure, force per area, is:

$$ P_rad = I/c \quad (absorption) $$

Perfect reflection at normal incidence: momentum reverses, change is twice the incoming momentum, so:

$$ P_rad = 2I/c \quad (reflection) $$

For partial reflectivity R, the fraction of intensity reflected, with the rest absorbed and no transmission, pressure is P_rad = (1 + R)I/c. Force is F = P_rad × A for area A facing the wave. At oblique incidence, angles and the normal component matter; normal incidence is the clean case and the sail design target.

Note the symbol clash. Pressure here is written P_rad to avoid confusion with power P. Units: (W/m²)/(m/s) = (J/s/m²) × (s/m) = J/m³ = N/m² = pascal, Pa. Energy density and pressure share units, which Topic 6 will exploit: for a wave, average u = I/c, so absorption pressure equals average energy density. That is not coincidence. It is momentum flux.

## Solar numbers

Sunlight at Earth, top of atmosphere, I = 1360 W/m². Absorption pressure = 1360/(3.00 × 10⁸) = 4.5 × 10⁻⁶ Pa. Reflection: 9.1 × 10⁻⁶ Pa. Atmospheric pressure is about 1.0 × 10⁵ Pa, ten orders of magnitude larger. Radiation pressure is negligible for weather and structures on Earth. It matters where gravity is weak, areas are large, mass is small, or time is long.

A perfectly reflecting sail of area 100 m² facing the Sun feels F = 9.1 × 10⁻⁶ × 100 = 9.1 × 10⁻⁴ N, about the weight of 0.09 gram on Earth. On an 80 kg craft that is acceleration near 1.1 × 10⁻⁵ m/s². Small, but continuous, with no propellant. Over a year, Δv = a t ≈ 1.1 × 10⁻⁵ × 3.16 × 10⁷ ≈ 360 m/s, if orientation and distance stayed fixed. They do not. Real sails tilt to steer, I falls as 1/r² from the Sun, and reflectivity is below one. The estimate sets scale, not a mission plan.

Larger, lighter sails do better. Area 500 m², reflectivity R = 0.85, mass 80 kg: pressure = 1.85 × 1360/c = 8.4 × 10⁻⁶ Pa, force = 4.2 × 10⁻³ N, acceleration = 5.2 × 10⁻⁵ m/s², Δv over a year at constant acceleration about 1650 m/s. Compare solar gravity at Earth, about 5.9 × 10⁻³ m/s² toward the Sun. Sail acceleration here is about one percent of solar gravity. Enough to alter an orbit over months, not enough to hover. Hovering against solar gravity by reflection alone would need area-to-mass ratio roughly one hundred times larger.

Lasers concentrate intensity. A 1.0 W beam perfectly reflected gives force F = 2P/c = 6.7 × 10⁻⁹ N, regardless of spot size, as long as all power hits and reflects. Absorption gives half. Optical tweezers use focused laser gradients, a different and subtler force, to trap micrometre particles. Radiation pressure proper is momentum flux, and P/c sets its scale. To get 1.0 N from reflected light you need P = Fc/2 = 1.5 × 10⁸ W. Light is a poor thruster per watt and an excellent one per kilogram of propellant, because propellant mass is zero.

> **Misconception:** "The Crookes radiometer, the glass bulb with black and white vanes spinning in light, proves radiation pressure directly." In the usual partial vacuum, it mostly proves thermal creep: gas molecules rebound faster from the hotter black side. True radiation pressure would push the reflecting side harder, opposite to the common rotation direction. Precision torsion balances in high vacuum do measure radiation pressure and confirm I/c and 2I/c. The toy is a heat engine, not a clean momentum meter.

## Dust, comets, and why small things feel it

Force scales with area, mass with volume. For a sphere, area-to-mass ratio grows as size shrinks. Micron dust in sunlight feels radiation pressure comparable to solar gravity, so comet dust tails curve away from the Sun, shaped by both forces and by the comet's motion. Ion tails, charged gas pushed by solar wind magnetic fields, point more directly away. Two tails, two mechanisms. Do not merge them.

The same scaling helps and hurts engineering. Solar arrays on satellites experience radiation torque that attitude control must counter. A proposed laser-sail probe uses a huge ground laser and a gram-scale sail, pushing area-to-mass ratio to extremes. Every design is the same equation, F = (1 + R)IA/c, traded against mass, reflectivity, heating, and pointing.

Heating is the hidden constraint. Absorbed fraction (1 − R)IA becomes heat. A sail with R = 0.85 in full sunlight absorbs 0.15 × 1360 = 204 W/m². It must radiate that away or overheat. High reflectivity is not vanity. It doubles momentum per photon and cuts heating at once.

## Worked checks

**Check 1 — pressure from fields.** Sunlight E₀ ≈ 1013 V/m at I = 1360 W/m². Average u = I/c = 4.5 × 10⁻⁶ J/m³. Absorption pressure equals that number in pascal. If your pressure estimate for sunlight comes out near 1 Pa, you have lost five orders of magnitude, likely by forgetting division by c.

**Check 2 — intensity for 1 Pa.** Absorption: I = P_rad c = 3.0 × 10⁸ W/m². That is about 220,000 times sunlight intensity, reached in focused lasers, not in ordinary illumination. Limiting case: I → 0 gives pressure → 0 linearly. No threshold.

**Check 3 — momentum audit.** Reflecting sail, area A, time t. Energy intercepted is IAt. Momentum delivered is (1 + R)IAt/c. For R = 1, momentum is 2U_intercepted/c. Each reflected portion reverses momentum U/c to −U/c. Audit passes.

## Calculation exercises

1. Find absorption and reflection pressure for I = 1000 W/m² sunlight at Earth's surface.
2. A sail of area 200 m², R = 0.90, faces I = 1360 W/m². Find pressure, force, and acceleration of a 100 kg craft.
3. A 10 W laser reflects perfectly off a mirror. Find force. Repeat for perfect absorption. How long at constant force to change momentum of a 1.0 kg mass by 1.0 kg·m/s, ignoring gravity?
4. What intensity gives absorption pressure 1.0 Pa? What laser power in a 1.0 mm² spot gives that intensity?
5. A dust grain presents area 1.0 × 10⁻¹² m², reflects sunlight I = 1360 W/m² perfectly. Find force. If its mass is 1.0 × 10⁻¹⁵ kg, find acceleration and compare with solar gravity 5.9 × 10⁻³ m/s².
6. A satellite panel area 10 m², R = 0.30, I = 1360 W/m², normal incidence. Find force and absorbed heating power.
7. Intensity doubles and area halves. What happens to force on a perfect reflector? What happens to pressure?
8. A sail must produce acceleration 1.0 × 10⁻³ m/s² at I = 1360 W/m², R = 1. Find required area per unit mass, in m²/kg.

## Essay prompts

1. Light carries momentum but has no mass. Explain how p = U/c avoids contradiction, using E = pc for massless carriers and one experimental consequence.
2. A solar sail is slow but needs no fuel. Evaluate it for a cargo probe to Mars versus a chemical rocket, using force, Δv over time, heating, and steering. State assumptions.
3. Why does radiation pressure matter for dust and satellites but not for buildings? Answer with area-to-mass scaling and competing forces, with numbers.

## Solutions

1. Absorption: 1000/c = 3.3 × 10⁻⁶ Pa. Reflection: 6.7 × 10⁻⁶ Pa.
2. Pressure = 1.90 × 1360/c = 8.6 × 10⁻⁶ Pa. Force = 8.6 × 10⁻⁶ × 200 = 1.7 × 10⁻³ N. Acceleration = 1.7 × 10⁻³/100 = 1.7 × 10⁻⁵ m/s².
3. Reflection: F = 2P/c = 20/(3.00 × 10⁸) = 6.7 × 10⁻⁸ N. Absorption: 3.3 × 10⁻⁸ N. Time for Δp = 1.0: t = Δp/F = 1.5 × 10⁷ s, about 170 days, reflection case. Light thrust is patient.
4. I = P_rad c = 3.0 × 10⁸ W/m². Spot area 1.0 mm² = 1.0 × 10⁻⁶ m², power = IA = 300 W. Focused lasers reach this; sunlight does not.
5. F = 2IA/c = 2 × 1360 × 10⁻¹²/(3.00 × 10⁸) = 9.1 × 10⁻¹⁸ N. Acceleration = 9.1 × 10⁻¹⁸/10⁻¹⁵ = 9.1 × 10⁻³ m/s², larger than solar gravity at Earth. Small grains can be blown outward. Scaling is the point.
6. Pressure = 1.30 × 1360/c = 5.9 × 10⁻⁶ Pa. Force = 5.9 × 10⁻⁵ N. Absorbed power = (1 − R)IA = 0.70 × 1360 × 10 = 9520 W. Heating dwarfs thrust as an engineering problem here.
7. Force F = 2IA/c: I doubles, A halves, F unchanged. Pressure 2I/c doubles. Pressure is per area; force needs area.
8. a = F/m = 2I(A/m)/c, so A/m = ac/(2I) = 10⁻³ × 3.00 × 10⁸/(2720) = 110 m²/kg. A 10 kg craft needs 1100 m² of perfect sail. That is the design difficulty in one number.

## Summary

A wave carries momentum p = U/c. At normal incidence, radiation pressure is I/c for absorption, 2I/c for reflection, (1 + R)I/c in general. Sunlight pressure is about 10⁻⁵ Pa, negligible for buildings, decisive for dust, sails, and precision orbits over long times. **What you can now do:** compute radiation force and acceleration, audit momentum, and judge sail claims by area-to-mass ratio and heating. Forward: Topic 5 — the same momentum, counted photon by photon.
