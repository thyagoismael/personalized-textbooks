# 6. Conservation of Mechanical Energy

Release a pendulum bob and it climbs to nearly its starting height on the other side, swing after swing. Drop a ball and speed appears exactly as height disappears. Something is being traded at a fixed exchange rate, with no loss in the ideal case. That something is **mechanical energy**, E = K + U, and its conservation — when only conservative forces do work — is the fastest problem-solving tool in mechanics. One equation, endpoints only, no path, no time, no vectors.

## Derivation in three lines

Topic 3: net work W_net = ΔK. Split net work into conservative and non-conservative parts: W_cons + W_noncons = ΔK. Topic 4: W_cons = −ΔU. Substitute: −ΔU + W_noncons = ΔK, so

W_noncons = ΔK + ΔU = ΔE, where E = K + U.

If no non-conservative force does work (W_noncons = 0), then ΔE = 0: mechanical energy is conserved,

K₁ + U₁ = K₂ + U₂.

That is the whole theorem. Friction, drag, and applied pushes are non-conservative; if they do work, E changes by exactly their work (Topic 7). Normal forces and other zero-work forces do not disturb conservation. Note what conservation does not require: no condition on path shape, no constant acceleration, no small angles. A frictionless slide of any shape, a pendulum of any amplitude, a planet in orbit — same equation.

## Worked example 1: slide and pendulum speeds

A child slides from rest down a frictionless slide, dropping 5 m. Set reference U = 0 at the bottom: mg(5) + 0 = 0 + (1/2)mv², so v = √(2g·5) = √98 ≈ 9.9 m/s. Mass cancels — a heavier child arrives at the same speed (in the ideal model; air drag breaks the tie slightly in reality). The slide's shape never entered. A pendulum released from rest, bob dropping 1 m to the bottom, reaches v = √(2 × 9.8 × 1) ≈ 4.43 m/s at the bottom, whatever the string length — length controls the period and the drop for a given angle, not the speed for a given drop. Check units: g·h is (m/s²)(m) = m²/s², square root gives m/s. Check limit: h → 0 gives v → 0. Good.

## Worked example 2: spring launcher

A 0.20 kg ball rests against a spring, k = 500 N/m, compressed 0.20 m, on a horizontal frictionless surface. Released, it leaves when the spring reaches equilibrium. Energy: (1/2)kx² = (1/2)mv², so v = x√(k/m) = 0.20 × √(500/0.20) = 0.20 × 50 = 10 m/s. Stored energy was 0.5 × 500 × 0.04 = 10 J; kinetic at launch 0.5 × 0.20 × 100 = 10 J. Balance exact. This is the design equation for spring launchers, pinball plungers, and toy guns: to double launch speed, quadruple stored energy — compress twice as far or use a spring four times stiffer, with force and stress consequences the energy equation does not warn you about.

## Turning points and allowed regions

Where K = 0, all energy is potential: U(x) = E. Those positions are **turning points** — the mass momentarily stops and reverses. A mass on a spring with E = 2 J and k = 100 N/m turns at (1/2)(100)x² = 2, x = ±0.20 m. Between turning points K = E − U must be nonnegative; regions where U > E are forbidden — the mass cannot be there without extra energy input. Reading motion off a U(x) graph this way (allowed where the horizontal line E lies above U) is a skill that returns in oscillations and quantum mechanics. It also gives maximum speed for free: where U is minimum, K is maximum.

Projectile motion is conservation in disguise: launched at 20 m/s at 30°, vertical component 10 m/s. At the top, vertical motion stops but horizontal continues at 17.3 m/s, so K_top is not zero. Energy: (1/2)m(20²) = (1/2)m(17.3²) + mgh gives h = (400 − 300)/(2 × 9.8) ≈ 5.1 m. Equivalently h = v_y²/(2g) = 100/19.6 ≈ 5.1 m. Energy handles the height; it cannot give the time or range — those need kinematics. Knowing which tool answers which question is half of mechanics.

> **Misconception:** "Energy conservation means speed is determined by height alone, so a ball thrown downward and a ball dropped from the same height land at the same speed." Wrong: initial kinetic energy counts. Thrown down at 10 m/s from 5 m, a ball lands with (1/2)v² = (1/2)(100) + 9.8 × 5 = 99, v ≈ 14.1 m/s, versus 9.9 m/s dropped. Conservation equates total E at two points; dropping the K₁ term because "it starts at the top" is an inventory error. List K and U at both points, every time, even when a term is zero — write the zero.

## When conservation fails — and what replaces it

Real pendulums decay, real slides have friction. E is then not constant, but the generalised statement W_noncons = ΔE still holds and quantifies the loss (Topic 7). Conservation of mechanical energy is the special case, not a law of nature by itself; the deeper law is conservation of total energy including thermal, which Topic 7 sets up. Using K₁ + U₁ = K₂ + U₂ in a situation with significant friction is not a small error — it is applying a theorem outside its conditions. Check the conditions before the equation: which forces do work, and are all of them conservative?

## Conservation as a design constraint

Designers use E = constant as a budget that cannot be overdrawn. A pendulum clock's bob, a playground swing, a hydroelectric turbine's water (height traded for shaft work), a satellite trading speed for altitude — each is sized by equating K + U at two states. The method's power is that intermediate details, however complicated, cannot change the endpoint balance if non-conservative work is truly negligible; its danger is assuming that negligibility without checking. A useful discipline is to compute the ideal answer first, then estimate the non-conservative correction (Topic 7) and compare: if friction work is 2% of mgh, conservation is a fine approximation; if 40%, it is a fantasy. Real engineering lives between the ideal equation and the correction term, and stating both numbers is more honest than either alone. The same budget logic, with thermal and chemical terms added, governs engines and power plants: energy in equals energy out plus change stored, always, and any proposal violating the budget is wrong regardless of mechanism.

## Exercises

1. A mass falls 1.25 m from rest, no drag. Speed at the bottom?
2. A ball thrown straight up at 14 m/s. Maximum height (ignore drag)?
3. Pendulum length 2 m released from rest at 60° from vertical. Drop height of bob, and speed at bottom?
4. Spring launcher: m = 0.5 kg, k = 200 N/m, compression 0.30 m, horizontal, frictionless. Launch speed?
5. A 2 kg mass at height 3 m moves at 4 m/s. Total E (U = 0 at ground), and speed at ground if it falls freely?
6. Projectile launched at 20 m/s, 30° above horizontal. Maximum height by energy.
7. Mass m = 1 kg on spring k = 100 N/m, amplitude 0.20 m, horizontal. Total E and maximum speed.
8. A frictionless track starts at height 5 m (rest). Speed at a point 2 m high?

## Solutions

1. v = √(2gh) = √(2 × 9.8 × 1.25) = √24.5 ≈ 4.95 m/s.
2. h = v²/(2g) = 196/19.6 = 10 m.
3. Drop = L(1 − cos 60°) = 2 × 0.5 = 1 m. v = √(2 × 9.8 × 1) ≈ 4.43 m/s.
4. (1/2)kx² = 0.5 × 200 × 0.09 = 9 J = (1/2)(0.5)v², v² = 36, v = 6 m/s.
5. E = mgh + (1/2)mv² = 58.8 + 16 = 74.8 J. At ground, (1/2)(2)v² = 74.8, v = √74.8 ≈ 8.65 m/s.
6. Vertical component 10 m/s; h = 10²/(2 × 9.8) ≈ 5.1 m. (Horizontal kinetic energy remains at the top.)
7. E = (1/2)kA² = 0.5 × 100 × 0.04 = 2 J. At equilibrium all kinetic: (1/2)(1)v² = 2, v_max = 2 m/s.
8. Drop of 3 m: v = √(2 × 9.8 × 3) = √58.8 ≈ 7.67 m/s.

## Essay prompts

1. Explain why mass cancels in slide and pendulum speeds, and name two real effects that break the cancellation. Which direction does each push the result for a heavier child?
2. A roller-coaster designer uses energy conservation to guarantee the car reaches the second hill. What must she add to the ideal calculation to make the guarantee real, and how would she estimate it?
3. Conservation of mechanical energy cannot give times. Explain why, structurally — what information did the derivation throw away — and give a question about a pendulum that needs that information.

## Summary

Mechanical energy E = K + U changes only by non-conservative work: W_noncons = ΔE. When that work is zero, K₁ + U₁ = K₂ + U₂ between any two points, regardless of path. Turning points satisfy U = E; maximum speed occurs at minimum U.

What you can now do: find speeds from heights and spring compressions, heights from speeds, turning points and amplitudes, and state the conditions under which conservation applies.

Forward link: Topic 7 handles the general case with friction and applied work; oscillations (later node) reuse turning points and E = (1/2)kA².
