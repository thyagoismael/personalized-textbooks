# 8. Systems of Particles, Variable Mass, and Rockets (Introduction)

A rocket in empty space has nothing to push against, yet it accelerates. A garden hose jerks backward when water sprays out. A conveyor belt needs extra motor force just to accelerate sand dropped onto it, even at constant belt speed. These systems gain or lose mass, and the naive rule **F** = m**a** with changing m gives wrong answers if applied carelessly. The fix is to return to momentum bookkeeping for a clearly defined system, including the expelled or captured mass. Done right, you get the rocket equation, one of the most consequential formulas in engineering.

## The trap with variable mass

Newton's second law in momentum form, **F**_net = d**P**/dt, applies to a fixed set of particles. A rocket alone is not a fixed set: its particles change as exhaust leaves. If you write F = d(mv)/dt for the rocket body alone and set F = 0 in space, you get m dv/dt = −v dm/dt, predicting acceleration depends on v itself, which cannot be right — physics cannot depend on which inertial frame you chose, and v is frame-dependent. The error: the system boundary leaked momentum carried by exhaust. Include rocket plus exhaust as the system, total momentum is conserved, and the correct equation emerges. Whenever mass crosses your system boundary, account for the momentum it carries.

## Rocket equation derivation

Work in an inertial frame, one dimension, no external forces (deep space). At time t: rocket mass m, velocity v. In a short interval, it expels a small positive mass of exhaust, −dm (dm is negative since rocket mass decreases), at speed u relative to the rocket, backward. Exhaust velocity in the inertial frame: v − u (to first order). Momentum conservation:

Before: mv.
After: (m + dm)(v + dv) + (−dm)(v − u).

Expand, cancel mv, drop the second-order product dm·dv: 0 = m dv + u dm. So m dv = −u dm, or dv = −u dm/m. Since dm is negative, dv is positive. Integrate from initial mass m₀ to final mass m_f:

Δv = u ln(m₀/m_f).

This is the **Tsiolkovsky rocket equation**. Δv depends on exhaust speed u (relative to rocket) and the mass ratio, logarithmically. Logarithms are brutal: doubling Δv at fixed u requires squaring the mass ratio. To gain Δv = 2u needs m₀/m_f = e² ≈ 7.4; Δv = 3u needs e³ ≈ 20. Most of a launch vehicle's mass is propellant, and staging — dropping empty tanks — exists to avoid carrying dead mass through the logarithm. Note Δv does not depend on burn rate or thrust profile (absent gravity and drag); only u and mass ratio matter. Thrust determines how fast, not how much total velocity change is available.

## Thrust and momentum flux

Thrust is momentum delivered per second to the exhaust, hence to the rocket by reaction. If mass flow rate is |dm/dt| (kg/s expelled) at relative speed u, thrust magnitude is

F_thrust = u |dm/dt|.

Units: (m/s)(kg/s) = kg·m/s² = N. This is the same momentum-flux idea as rain on a roof (Topic 2, Exercise 8) and a water jet on a vane. With gravity, a vertical rocket's equation becomes m dv/dt = F_thrust − mg (plus drag), and hovering requires thrust equal to weight while mass drains away. Specific impulse, the engineer's figure of merit, is essentially u expressed in seconds: I_sp = u/g₀. Chemical rockets: u ≈ 2.5–4.5 km/s. Ion thrusters: u of tens of km/s but tiny thrust. The rocket equation explains the trade: high u saves propellant mass but usually means low thrust, useless for lifting off Earth, ideal for slow deep-space cruise.

## Accreting mass: belts, rain, snow

The mirror problem: mass joining a moving system. Sand falls vertically onto a horizontal conveyor belt moving at speed v, and ends up moving with the belt. Horizontally, sand arrives with zero momentum and leaves the loading zone with momentum per second (dm/dt)v. The belt motor must supply that momentum flux as extra force F = v dm/dt, even though belt speed is constant. Energy audit: motor power Fv = v² dm/dt, but sand kinetic energy gain rate is only (1/2)v² dm/dt. Half the work becomes heat in the inelastic capture — sand grains skidding up to belt speed. Variable-mass capture is a perfectly inelastic collision in continuous form, with the same energy loss structure as Topic 5. Raindrops sweeping up mist, a snowplough, a chain being lifted link by link: all need this momentum-flux care.

> **Misconception:** "A rocket pushes against the ground or the air, so it cannot work in vacuum," and "F = ma with m decreasing is enough." Both wrong. The rocket pushes against its own exhaust; vacuum actually helps by removing back-pressure and drag. And the correct law is momentum conservation for rocket plus exhaust; applying d(mv)/dt to the rocket alone gives frame-dependent nonsense. Define the system, track momentum crossing its boundary, and the physics follows.

## Worked example 1: mass ratio for orbit

A rocket with exhaust speed u = 3.0 km/s must achieve Δv = 9.0 km/s (roughly low Earth orbit including losses). Mass ratio: ln(m₀/m_f) = 9.0/3.0 = 3, so m₀/m_f = e³ ≈ 20. Only 5% of launch mass can be structure plus payload; 95% propellant, in a single stage — practically impossible, hence staging. With two stages each providing 4.5 km/s, each needs ratio e^1.5 ≈ 4.5, and the first stage drops its tanks before the second burns. Check limiting behaviour: Δv = u requires ratio e ≈ 2.72; small Δv relative to u needs ratio near 1 + Δv/u. The exponential is the tyranny every launch vehicle design negotiates.

## Worked example 2: thrust and acceleration

An engine expels 10 kg/s at u = 3000 m/s. Thrust = 10 × 3000 = 30,000 N. On a 5000 kg rocket in space, initial acceleration = 30,000/5000 = 6.0 m/s². As propellant burns, mass falls and acceleration rises at constant thrust — crews feel increasing g late in a burn, and engines throttle down to limit it. If the same rocket lifts vertically from Earth, net force initially 30,000 − 5000 × 9.8 = 30,000 − 49,000, negative: it cannot lift off. Thrust must exceed weight; thrust-to-weight ratio above 1 is the first gate of launch design. Momentum flux gives both numbers directly.

## Exercises

1. A rocket in space, u = 2.5 km/s, mass ratio m₀/m_f = 4.0. Find Δv.
2. What mass ratio is needed for Δv = 6.0 km/s with u = 4.0 km/s? With u = 2.0 km/s?
3. An engine expels 50 kg/s at 2800 m/s. Find thrust. What mass of rocket can it just lift off Earth (thrust = weight)?
4. A 1000 kg spacecraft at rest in space expels 100 kg of exhaust at u = 2000 m/s relative speed (treat with rocket equation). Find Δv. Compare with treating it as one lump thrown at 2000 m/s relative to final spacecraft velocity via momentum conservation.
5. Sand drops onto a belt at 20 kg/s; belt speed 3.0 m/s. Extra motor force and power? Rate of kinetic energy gain of sand? Where is the rest?
6. A water jet, 5.0 kg/s at 20 m/s, hits a stationary vane and deflects sideways, losing forward momentum. Force on vane? If the vane instead reverses the jet backward at 20 m/s, force?
7. An ion thruster: u = 30 km/s, thrust 0.10 N. Mass flow rate? Δv available from 100 kg propellant on a 1000 kg initial-mass craft?
8. A rocket must hover: mass 2000 kg, u = 3000 m/s. Required mass flow rate. How long can it hover on 600 kg of propellant, roughly, ignoring mass change during hover?

## Solutions

1. Δv = 2.5 × ln 4.0 = 2.5 × 1.386 ≈ 3.47 km/s.
2. u = 4.0: ratio = e^(1.5) ≈ 4.48. u = 2.0: ratio = e³ ≈ 20.1. Halving exhaust speed squares-ish the required ratio — engine efficiency dominates design.
3. Thrust = 50 × 2800 = 140,000 N. Just lift mass = 140,000/9.8 ≈ 14,300 kg. Practical liftoff needs thrust comfortably above weight.
4. Rocket equation: Δv = 2000 ln(1000/900) = 2000 × 0.1054 ≈ 211 m/s. Single lump: momentum 0 = 900V + 100(V − 2000), so 1000V = 200,000, V = 200 m/s. Continuous expulsion is slightly better because early exhaust is expelled from a slower rocket — the integral accounts for it.
5. F = v dm/dt = 3.0 × 20 = 60 N. Power = Fv = 180 W. Sand KE gain rate = (1/2)(20)(9) = 90 W. Other 90 W becomes heat during skidding capture.
6. Forward momentum destroyed per second: 5.0 × 20 = 100 N force on vane. Reversal: momentum change per second 5.0 × 40 = 200 N. Deflection geometry is a design lever in turbines.
7. dm/dt = F/u = 0.10/30,000 ≈ 3.3×10⁻⁶ kg/s, about 0.29 kg/day. Δv = 30 ln(1000/900) ≈ 30 × 0.1054 ≈ 3.16 km/s, delivered over months to years. High u, low thrust: the deep-space bargain.
8. Thrust needed = mg = 19,600 N. dm/dt = 19,600/3000 ≈ 6.53 kg/s. Time ≈ 600/6.53 ≈ 92 s. Hovering is expensive; rockets prefer to accelerate, not hover, which is why landing burns are timed late and short.

## Essay prompts

1. Explain why a rocket works in vacuum, addressing the "nothing to push against" objection with momentum conservation for rocket plus exhaust.
2. The rocket equation's logarithm forces staging. Explain in plain terms why carrying empty tanks is so costly and how staging helps, using mass ratios.
3. A conveyor belt motor does twice the work that appears as sand kinetic energy. Trace the missing half and connect it to perfectly inelastic collisions.

## Summary

Variable-mass systems require momentum bookkeeping including mass crossing the boundary. Rockets obey Δv = u ln(m₀/m_f) with thrust u|dm/dt|; accreting systems need force v dm/dt and dissipate half the input power in capture.

**What you can now do:** compute rocket Δv, mass ratios, thrust, and momentum-flux forces for jets and belts, and avoid the d(mv)/dt trap.

**Forward:** this closes the momentum sprint. Rotation (mech-rotation) adds angular momentum; fluid mechanics later turns momentum flux into the momentum equation for jets and turbines.
