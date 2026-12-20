# 7. Drag and Terminal Velocity (Introduction)

Drop a stone and a feather together: the stone crashes down, the feather drifts. In a vacuum tube they fall side by side. The difference is air resistance, **drag**: a force from a fluid (air, water, oil) opposing motion through it. Unlike kinetic friction, which is roughly constant, drag grows with speed — slowly at first, then fast. That growth creates one of the most useful ideas in applied mechanics: a falling object does not accelerate forever. It reaches a **terminal velocity** where drag balances weight, net force vanishes, and it falls at constant speed.

## Two drag models

At low speeds, for small objects in viscous fluid, drag is proportional to speed (**linear drag**):

D = b v

where b is a constant depending on size, shape, and fluid viscosity, with units kg/s. This governs dust settling, oil droplets, microscopic organisms, and parachute descent is *not* in this regime — it is in the next one.

At the speeds of falling people, vehicles, and projectiles in air, drag is proportional to speed squared (**quadratic drag**):

D = (1/2) C ρ A v²

Here ρ (rho) is fluid density (air about 1.2 kg/m³ at sea level), A is cross-sectional area facing the flow, and C is the **drag coefficient**, a dimensionless number set by shape: about 0.47 for a sphere, near 1 for a flat plate facing the flow, 0.2–0.3 for a streamlined car, lower still for a teardrop. The combination (1/2) C ρ A is often written as a single constant, say k, so D = k v², with k in kg/m.

Which model applies depends on size, speed, and viscosity, summarized by the Reynolds number in fluid mechanics. For this sprint: use the model the problem gives you, and remember that quadratic drag punishes speed severely — double the speed, four times the drag, and (since power is force times speed) eight times the power to overcome it. That cube law is why highway fuel consumption climbs so fast and why streamlining pays.

> **Misconception:** "Heavier objects fall faster because gravity pulls them harder." Gravity does pull harder on a heavier object, in exact proportion to mass, which is why in vacuum all objects accelerate at g regardless of mass. In air, what matters is the ratio of weight to drag area. A skydiver and a parachutist have the same weight; the parachute's huge area makes drag balance weight at a few metres per second instead of about 55 m/s. A lead ball and a wooden ball of the same size fall nearly together because both have weight large compared with drag at ordinary speeds; a feather's weight is tiny compared with its drag. It is weight per area, not weight alone, that sets falling speed in air.

## Terminal velocity

A falling object starts with v = 0, drag = 0, acceleration = g. As speed grows, drag grows, net force mg − D shrinks, acceleration shrinks. Terminal velocity v_t is reached when D = mg and acceleration becomes zero. It is approached gradually, never quite reached in the mathematics, and for practical purposes reached when acceleration is negligible.

Linear drag: b v_t = mg, so v_t = mg/b.
Quadratic drag: (1/2) C ρ A v_t² = mg, so v_t = √(2mg/(C ρ A)).

Read the quadratic formula as an engineer: v_t grows only as the square root of mass, and falls as the square root of area. To halve landing speed under a parachute, you need four times the area. To double a falling object's terminal speed, quadruple its weight per area — which is why a skydiver who tucks into a head-down dive (small A, small C) can exceed 80 m/s, while spread-eagle is about 55 m/s.

## Worked example 1: skydiver and parachute

An 80 kg skydiver falls spread-eagle with effective C A ≈ 0.40 m² in air ρ = 1.2 kg/m³. Find v_t. Then the parachute opens with C A ≈ 25 m²; find the new v_t.

Weight = 784 N. Spread-eagle: v_t = √(2 × 784/(1.2 × 0.40)) = √(1568/0.48) = √3267 ≈ 57 m/s, about 205 km/h. Under canopy: v_t = √(1568/(1.2 × 25)) = √(1568/30) = √52 ≈ 7.2 m/s, about 26 km/h downward — a hard but survivable landing, comparable to jumping from about 2.6 m. Check the ratio: area up by a factor of about 62, speed down by √62 ≈ 7.9; 57/7.9 ≈ 7.2, consistent. Real canopies are sized to bring descent to roughly 5–7 m/s, and the formula shows the area that requires.

## Worked example 2: acceleration during the fall

The same skydiver, spread-eagle, is falling at 30 m/s, about half of terminal velocity. Find drag and acceleration at that moment.

With quadratic drag, D scales as v². At v_t, D = mg. At v = v_t/2, D = mg/4 = 196 N. Net force = 784 − 196 = 588 N down; a = 588/80 ≈ 7.4 m/s², still three quarters of g. At v = 0.9 v_t, D = 0.81 mg and a = 0.19g ≈ 1.9 m/s². The approach to terminal velocity is fast at first, then slow: most of the speed arrives quickly, the last few percent take a long time. Check limits: v = 0 gives a = g; v = v_t gives a = 0. Both correct.

## Worked example 3: cyclist power against drag

A cyclist at 10 m/s (36 km/h) has C A ≈ 0.30 m². Find drag force and the power needed just to overcome drag. Repeat at 5 m/s.

k = (1/2) ρ C A = 0.5 × 1.2 × 0.30 = 0.18 kg/m. At 10 m/s: D = 0.18 × 100 = 18 N. Power P = D v = 180 W — already near what a fit amateur sustains. At 5 m/s: D = 0.18 × 25 = 4.5 N, P = 22 W. Halving speed cuts drag power by a factor of eight. Check: 180/8 = 22.5, matches. This is why drafting behind another rider, which cuts effective drag, matters so much, and why speed records are set with extreme streamlining rather than merely stronger legs.

## Linear drag and the time scale

With linear drag, velocity approaches v_t exponentially with time constant τ = m/b: v(t) = v_t (1 − e^(−t/τ)) for a drop from rest. After one τ, about 63% of v_t; after 3τ, about 95%. You met exponentials in calculus; this is their first mechanical appearance. A small sphere settling in oil might have τ of a fraction of a second and effectively falls at v_t the whole way — which is how viscosity is measured by timing falling balls. Quadratic drag has a similar approach with time scale v_t/g. In both models, "terminal velocity" is a practical plateau, approached asymptotically.

## Exercises

Use g = 9.8 m/s², ρ_air = 1.2 kg/m³ where needed.

1. A raindrop of mass 3.0×10⁻⁵ kg falls at terminal velocity 9.0 m/s. What is the drag force on it? If it momentarily falls at 4.5 m/s (quadratic drag), what are drag and acceleration?
2. A 0.50 kg ball with C A = 0.010 m² falls in air. Find its terminal velocity. What mass, same size and shape, would double v_t?
3. A parachute must land a 100 kg load at no more than 6.0 m/s. Assuming C ≈ 1.4 for the canopy, find the required area A.
4. A car with C A = 0.60 m² cruises at 30 m/s (108 km/h). Find drag force and power to overcome drag. Repeat at 15 m/s and state the ratio.
5. A small sphere in oil has linear drag D = b v with b = 0.20 kg/s and mass 0.10 kg. Find v_t, the time constant τ, and its velocity after one time constant falling from rest.
6. A skydiver (v_t = 55 m/s spread-eagle) is falling at 55 m/s and opens a parachute whose new terminal velocity is 6.0 m/s. At the instant after opening (speed still 55 m/s), estimate drag as a multiple of weight, using quadratic scaling, and the resulting deceleration. Why do real parachutes open gradually?
7. Two balls have the same radius; one is lead, one is hollow plastic, ten times lighter. Compare their terminal velocities in air, and explain why they fall nearly together when dropped from a small height but not from a great height.
8. A boat moves through water with quadratic drag D = k v², k = 40 kg/m. Find drag and required power at 3.0 m/s and at 6.0 m/s. Comment on why ships are slow.

## Solutions

1. At terminal velocity D = mg = 3.0×10⁻⁵ × 9.8 ≈ 2.9×10⁻⁴ N. At half speed, quadratic drag is one quarter: D ≈ 7.4×10⁻⁵ N. Net force = mg − D = 0.75 mg, so a = 0.75g ≈ 7.4 m/s² downward.
2. v_t = √(2mg/(ρ C A)) = √(2 × 4.9/(1.2 × 0.010)) = √(9.8/0.012) = √817 ≈ 29 m/s. Doubling v_t requires four times the mass: 2.0 kg, since v_t scales as √m at fixed area.
3. From mg = (1/2) C ρ A v²: A = 2mg/(C ρ v²) = 1960/(1.4 × 1.2 × 36) = 1960/60.5 ≈ 32 m², a canopy roughly 6.4 m across if circular. Check size: plausible for a cargo parachute.
4. k = 0.5 × 1.2 × 0.60 = 0.36 kg/m. At 30 m/s: D = 0.36 × 900 = 324 N; P = 324 × 30 ≈ 9,700 W, about 13 horsepower just for air. At 15 m/s: D = 81 N; P ≈ 1,200 W. Ratios: drag down 4×, power down 8×, the cube law.
5. v_t = mg/b = 0.98/0.20 = 4.9 m/s. τ = m/b = 0.10/0.20 = 0.50 s. After one τ: v = v_t(1 − e⁻¹) ≈ 4.9 × 0.63 ≈ 3.1 m/s.
6. Drag scales as (55/6.0)² ≈ 84 times the value that balances weight at 6 m/s, i.e. D ≈ 84 mg. Net upward force ≈ 83 mg, deceleration ≈ 83g — unsurvivable and canopy-destroying. Real canopies are reefed and inflate in stages, and jumpers deploy at lower speeds with pilot chutes, precisely to spread this deceleration over time and limit peak force.
7. Same C A, mass ratio 10, so v_t ratio is √10 ≈ 3.2; the lead ball's terminal velocity is about 3.2 times the plastic ball's. From a small height, neither gets near its v_t, both accelerate at nearly g, and they land together. From a great height, the plastic ball plateaus at its low v_t while the lead ball keeps accelerating to a much higher one.
8. At 3.0 m/s: D = 40 × 9 = 360 N; P = 1,080 W. At 6.0 m/s: D = 40 × 36 = 1,440 N; P = 8,640 W, eight times the power for twice the speed. Water is about 800 times denser than air, so drag dominates ship economics; modest speed increases demand enormous power, and hull design is largely drag management.

## Essay prompts

1. Explain why a feather and a stone fall together in vacuum but not in air, using weight-per-area and terminal velocity. Then explain why a parachute works and why it must be so large to land gently.
2. Drag power scales as v³. Trace the consequences for highway speed limits, aircraft design, and cycling records. Where does the simple quadratic model break down (very low speed, near sound speed)?
3. A student says: "At terminal velocity the forces balance, so the object should stop, like a book on a table." Correct this using the first law, and explain what would happen if drag suddenly vanished at terminal velocity.

## Summary

Drag opposes motion through a fluid: D = b v at low speed, D = (1/2) C ρ A v² at ordinary speeds in air. Terminal velocity, where drag equals weight, is v_t = mg/b (linear) or √(2mg/(C ρ A)) (quadratic). Drag power scales as v³. Falling speed in air is set by weight per area, not weight alone.

**What you can now do:** compute terminal velocity and required parachute area; find drag and acceleration at fractions of v_t; estimate vehicle drag power and its speed scaling; explain feather-versus-stone correctly.

**Forward link:** Topic 8 combines all forces so far in multi-object problems. Later, ordinary differential equations solve the drag equations exactly, and mech-work-energy counts drag's energy loss.
