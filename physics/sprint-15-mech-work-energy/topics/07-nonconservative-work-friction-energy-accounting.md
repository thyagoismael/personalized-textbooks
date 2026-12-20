# 7. Non-Conservative Work, Friction, and Energy Accounting

Real slides are slower than Topic 6 promised, real pendulums die down, and a crate pushed across the floor stops when you stop pushing. Mechanical energy leaks. This topic is the accounting system for the leak: non-conservative work changes mechanical energy by exactly its amount, and the "lost" energy reappears as thermal energy — heat — in the surfaces. Nothing vanishes; it changes form and usefulness. Learning to keep these books cleanly, with an explicit system boundary, is the difference between energy methods that work and slogans.

## The general equation

From Topic 6's derivation, with no assumption:

W_noncons = ΔE = (K₂ + U₂) − (K₁ + U₁).

W_noncons is the total work of all non-conservative forces: kinetic friction, air drag, applied pushes and pulls, motor forces, braking forces. Sign discipline: friction and drag do negative work and drain E; an applied push along the motion does positive work and feeds E. This one equation contains Topic 3 (set U constant) and Topic 6 (set W_noncons = 0) as special cases. In practice: inventory K and U at start and finish, inventory non-conservative works in between, solve for the unknown.

Kinetic friction magnitude is f = μ_k N, direction opposing sliding, so over sliding distance d (relative slip at the surface) its work is W_friction = −μ_k N d. On a flat floor N = mg; on an incline N = mg cos θ. The energy μ_k N d becomes thermal energy shared between the two surfaces — temperature rises, sometimes enough to matter: brake discs glow, drill bits burn, a dragged crate warms its bottom face. The mechanical books show a loss; the total-energy books, including thermal, balance. That is the actual conservation law. Mechanical energy is a sub-account.

## Worked example 1: slide with friction

A 2 kg block slides from rest down an incline of height 3 m and length 6 m (sin θ = 0.5, θ = 30°), μ_k = 0.20. Normal force N = mg cos 30° = 19.6 × 0.866 ≈ 17.0 N. Friction f = 0.20 × 17.0 ≈ 3.4 N, work W_f = −3.4 × 6 ≈ −20.4 J. Energy: E₁ = mgh = 58.8 J, E₂ = (1/2)mv². Equation: −20.4 = (1/2)(2)v² − 58.8, so v² = 38.4, v ≈ 6.2 m/s. Frictionless it would be 7.67 m/s (Topic 6). About 35% of the initial potential became heat. Check plausibility: friction work versus gravity work, 20.4 versus 58.8 J — substantial but not dominant, matching μ_k = 0.2 on a 30° slope. If μ_k were tan 30° ≈ 0.58, friction would cancel gravity's component and the block would not accelerate at all; energy language: W_f would exactly consume mgh over the slide.

## Worked example 2: pushing at constant speed

Push a crate 5 m at constant speed against 60 N friction, applying 60 N horizontally. ΔK = 0, ΔU = 0, so ΔE = 0. Non-conservative works: yours +300 J, friction's −300 J, sum zero. Consistent — and instructive: your 300 J did not vanish or "go into the crate"; it passed through the crate's motion into thermal energy at the floor contact. Constant-speed pushing is a machine for converting your metabolic energy into floor heat, at 100% conversion. The same analysis explains a car cruising at constant speed: engine work continuously replaces what drag and rolling resistance drain, which is why cruising burns fuel despite ΔK = 0.

## System boundary: the decision that prevents double counting

Energy accounting requires choosing a system. If the system is block-plus-Earth-plus-spring, gravity and spring forces are internal, represented by U, and only external non-conservative work changes E. If the system is the block alone, there is no U (Topic 4: potential belongs to the configuration), and gravity's work appears in W_net = ΔK instead. Both give the same physics; mixing them — counting both mgh change and gravity's work — double-counts and is the classic error. Rule: each conservative force is counted exactly once, either as ΔU inside the system or as work from outside, never both. State your system in one sentence before writing equations. Applied forces from you, motors, and brakes are external in almost every useful choice.

Air drag deserves a note: drag force grows with speed (roughly v² at everyday speeds), so its work depends on the whole speed history, not just endpoints or distance. Energy methods still hold — W_drag = ΔE — but W_drag usually must be measured or modelled numerically rather than computed from a clean formula. When a problem says "neglect air resistance," it is buying you W_drag = 0; when it gives an average drag force, multiply by distance and move on.

> **Misconception:** "Friction destroys energy, so energy conservation is only approximate." Friction destroys mechanical energy, converting it to thermal energy of the surfaces and surroundings. Total energy, all forms counted, is conserved exactly in every test ever performed. The practical sting is different: thermal energy spread through a floor at near-ambient temperature cannot be gathered back into motion without a heat engine and a temperature difference. Energy is conserved; usefulness (low entropy) is not. That asymmetry, formalised in thermodynamics, is why perpetual-motion machines fail even though energy is never lost.

## Rolling resistance and other quiet drains

Sliding friction is not the only drain. Rolling resistance — tyre and road deforming as they roll — acts like a small friction force, typically 0.5–1.5% of vehicle weight on asphalt, and over long distances its work dominates fuel use at moderate speeds. Bearings, belts, and gear teeth each take their percentage. Aerodynamic drag takes over at highway speed. A complete vehicle energy audit lists all of them, exactly as Topic 7's inventory demands, and the list explains why no single fix makes a car efficient: each drain must be attacked separately, and reducing one exposes the next. The same audit applies to a workshop: motor losses, belt slip, bearing friction, and the useful work at the tool. Measuring input electrical energy and useful output over a shift, and assigning the difference to named drains, is energy accounting as a management tool. The equation W_noncons = ΔE, applied patiently with honest inventories, scales from a sliding block to a factory.

## Exercises

1. A 5 kg crate slides 10 m on a flat floor, μ_k = 0.30. Friction force and its work?
2. A block starts with K = 200 J on a flat floor; friction does −50 J of work before it is measured again (no other work). Final K?
3. A 2 kg mass falls 4 m and lands at 6 m/s (drag present). W_noncons during the fall?
4. You push with 100 N over 5 m; friction is 60 N; floor flat. ΔK? (Start from rest; final speed if m = 10 kg?)
5. A 10 kg block slides from rest down an incline, height 2 m, length 5 m, μ_k = 0.10. Speed at bottom. (sin θ = 0.4, cos θ ≈ 0.917.)
6. A 1200 kg car brakes from 15 m/s to rest. Thermal energy generated in brakes/tyres/road, neglecting drag during braking?
7. A hoist does 300 J of work lifting a load; ΔU = +200 J, ΔK = 0. Energy lost to friction in the mechanism?
8. A projectile starts with K = 1000 J; average drag force 30 N over a 20 m flight; it lands at the launch height. Final K?

## Solutions

1. N = mg = 49 N, f = 0.30 × 49 = 14.7 N, W_f = −14.7 × 10 = −147 J.
2. ΔE = ΔK = −50 J, so K₂ = 150 J.
3. E₁ = mgh = 78.4 J (U = 0 at ground, K₁ = 0). E₂ = (1/2)(2)(36) = 36 J. W_noncons = 36 − 78.4 = −42.4 J, done by drag.
4. W_noncons = (100 − 60) × 5 = 200 J = ΔK. With m = 10 kg from rest, (1/2)(10)v² = 200, v² = 40, v ≈ 6.32 m/s.
5. N = mg cos θ = 98 × 0.917 ≈ 89.9 N; f ≈ 9.0 N; W_f ≈ −45 J. E₁ = mgh = 196 J; K₂ = 196 − 45 = 151 J; v = √(2 × 151/10) = √30.2 ≈ 5.5 m/s. (Frictionless: 6.26 m/s.)
6. ΔK = −0.5 × 1200 × 225 = −135,000 J, so 135 kJ becomes thermal energy. That is why brakes fade on long descents: they must shed this heat continuously.
7. W_hoist + W_friction = ΔE = 200 J, so W_friction = 200 − 300 = −100 J. One third of input became heat in the mechanism.
8. W_drag = −30 × 20 = −600 J; ΔU = 0 (same height), so K₂ = 1000 − 600 = 400 J.

## Essay prompts

1. Explain where the energy goes when a crate is pushed at constant speed, in terms a shopkeeper would accept, and why the floor does not feel noticeably hotter after one push. Estimate the temperature rise if 300 J heated 1 kg of wood (specific heat roughly 1700 J/(kg·K)).
2. State a system boundary for analysing a falling ball with drag, two different ways, and show where gravity appears in each. What error results from mixing them?
3. "Energy is conserved but usefulness is not." Explain using friction, and connect it to why a machine cannot run forever on its own waste heat.

## Summary

Non-conservative work changes mechanical energy exactly: W_noncons = Δ(K + U). Kinetic friction contributes −μ_k N d, converted to thermal energy; applied forces contribute their work with sign. Choose a system, count each conservative force once (as ΔU or as work), and inventory everything.

What you can now do: solve slides, falls, pushes, and braking with friction or drag, quantify heat generated, and keep system boundaries consistent.

Forward link: Topic 8 divides work by time to get power; thermodynamics (later node) formalises the thermal side of this accounting.
