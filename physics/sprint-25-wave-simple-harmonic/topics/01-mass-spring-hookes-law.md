# 1. Mass-Spring System and Hooke's Law

Hang a mass from a spring in a workshop — a luggage scale, a valve spring on a bench, the suspension spring of a motorcycle. Pull it down a little and let go. It does not return and stop. It overshoots, comes back, overshoots the other way, and repeats with a steady rhythm. That rhythm, and why it is so regular, is the subject of this sprint. Simple harmonic motion (SHM) is the motion of anything pulled back toward equilibrium by a force proportional to how far it is displaced. Springs, pendulums, vibrating strings, electrical circuits, atoms in a solid, and the suspension of a truck all reduce, for small displacements, to the same equation. Learn it once, properly, and you own a large fraction of physics and mechanical engineering.

Start concrete. A spring hangs from a fixed support. Its lower end, unloaded, sits at some position. Attach a mass m. The spring stretches until the upward pull of the spring balances the weight mg. That stretched position is the **equilibrium position**: the place where net force is zero. Everything in this sprint is measured from equilibrium, not from the unstretched length. Confusing those two reference points is the most common beginner error, so fix it now.

## Hooke's law: force proportional to stretch

**Hooke's law** states that, for small enough deformation, the force exerted by a spring is proportional to its displacement from its natural (unstretched) length and directed opposite to that displacement:

$$ F_spring = -k x $$

Here x is displacement from the natural length, measured positive in the direction of stretch, and **k** is the **spring constant** (also called stiffness), in newtons per metre (N/m). The minus sign is the physics: stretch the spring (+x) and it pulls back (−F); compress it (−x) and it pushes out (+F). A force that always points back toward equilibrium and grows linearly with displacement is called a **restoring force**. Linear means double the displacement, double the force. That linearity is what makes the motion exactly sinusoidal later.

k is a property of the particular spring: its material, wire thickness, coil diameter, number of active coils. A stiff truck suspension spring might have k ≈ 30,000 N/m; a soft pen spring, k ≈ 50 N/m; an atomic bond, effectively k ≈ 10 to 100 N/m at the scale of single atoms, which is why solids vibrate at terahertz frequencies. You measure k directly: hang a known weight, measure the extra stretch, divide. k = ΔF/Δx. No theory needed, just a ruler and known masses. That is how a mechanic checks whether a valve spring is still in specification: compress it a measured amount on a spring tester, read the force, compare with the manual.

Hooke's law is an approximation with a domain. Stretch a spring too far and it yields: coils deform permanently, the force-displacement curve bends, and eventually it breaks. Compress it until coils touch (coil bind) and stiffness jumps. Real springs also have mass, internal friction, and hysteresis. Within the **elastic limit**, though, linearity is excellent, often to better than one percent. Knowing the domain matters: Hooke's law is not a law of nature like Newton's second law; it is a material model, valid where the material behaves linearly. Topic 8 shows why almost any smooth system behaves this way for small displacements, which is why the model is so powerful despite being approximate.

## Equilibrium with gravity: gravity shifts, does not change, the oscillation

Put the mass on a horizontal frictionless surface attached to a spring fixed to a wall. Equilibrium is at the natural length, x = 0. Now hang the same system vertically. Let y be displacement downward from the natural-length position. Forces downward: weight +mg, spring force −ky. Equilibrium y₀ satisfies mg − k y₀ = 0, so:

$$ y_0 = mg/k $$

Now displace the mass a further distance x from equilibrium, so y = y₀ + x. Net force downward: mg − k(y₀ + x) = mg − mg − kx = −kx. Gravity cancels exactly. The equation of motion about equilibrium is identical to the horizontal case. Gravity only moves where the oscillation happens; it does not change its frequency, period, or shape. This is a general and useful result: a constant force shifts equilibrium but does not affect small-oscillation dynamics around it. The same trick appears in Topic 8 for arbitrary potentials.

Check the numbers. m = 0.50 kg, k = 200 N/m. Static stretch y₀ = 0.50 × 9.81 / 200 ≈ 0.0245 m, about 2.5 cm. Reasonable for a stiff laboratory spring. If k were 20 N/m, y₀ ≈ 24.5 cm: a soft spring sags a lot. A car corner carrying 400 kg on a spring of k = 25,000 N/m sags y₀ = 400 × 9.81 / 25,000 ≈ 0.157 m. Real cars sag roughly that much from full droop to ride height. Order of magnitude correct.

## Springs in combination

Springs combine like resistors, but swapped. In **parallel** (side by side, sharing the load, same displacement), forces add: k_parallel = k₁ + k₂. Two springs of 100 N/m in parallel act as 200 N/m. In **series** (end to end, same force through both, displacements add), compliances add: 1/k_series = 1/k₁ + 1/k₂. Two 100 N/m springs in series act as 50 N/m — softer, because there is more spring to stretch. Cutting a spring in half doubles its k: half the coils, each coil still stretches the same under the same force, so total stretch halves. Mechanics use this, sometimes unwisely, when cutting suspension springs to lower a car: shorter and stiffer, with less travel before coil bind.

## Worked example: measuring k and predicting stretch

A spring stretches 3.0 cm when a 2.0 kg mass is hung from it, starting unloaded. Find k, then the stretch under 5.0 kg.

Force added: 2.0 × 9.81 = 19.6 N. k = 19.6 / 0.030 ≈ 654 N/m. Under 5.0 kg: x = mg/k = 49.1 / 654 ≈ 0.075 m = 7.5 cm. Check by ratio: 5/2 times the mass, 5/2 times 3.0 cm = 7.5 cm. Linearity makes ratios exact; if a measured system violates the ratio, it is leaving the linear domain or your zero is wrong. That ratio check is a fast workshop diagnostic.

> **Misconception:** "A stiffer spring pulls harder, so the mass must oscillate faster mainly because the force is bigger; a heavier mass also has more weight pulling it, so it should oscillate faster too." Half right, half wrong. Stiffness does raise the frequency (Topic 2: ω = √(k/m)). But weight is not what drives the oscillation — the net restoring force about equilibrium is −kx regardless of gravity, as shown above. A heavier mass has more inertia for the same spring force, so it oscillates *slower*, even though it sags more. Sag and speed go opposite ways with mass. Keep them separate.

## What the model ignores, for now

Friction and air resistance remove energy; the amplitude decays. That is damped motion, the next sprint (wave-damped-driven). The spring's own mass adds a little effective inertia — roughly one third of the spring mass added to m for a uniform spring — usually negligible. Large amplitudes break linearity. For this sprint, assume no friction, massless spring, small displacements. The ideal model first; corrections after. That order is deliberate: you cannot judge a correction until you can compute the uncorrected answer.

## Exercises

1. A spring with k = 350 N/m is stretched 4.0 cm from its natural length. What force does it exert, and in which direction relative to the stretch?
2. Hanging a 3.0 kg mass stretches a spring by 6.0 cm. Find k. How much will a 7.5 kg mass stretch it?
3. A 0.80 kg mass hangs on a spring of k = 120 N/m. Find the static stretch from natural length. If the mass is then pulled 2.0 cm below equilibrium and released, what is the net force at release?
4. Two springs, k₁ = 200 N/m and k₂ = 300 N/m, support a load in parallel. Find the equivalent k and the sag under a 10 kg mass.
5. The same two springs are placed in series. Find the equivalent k and the stretch under a force of 60 N. How much does each spring stretch?
6. A uniform spring of k = 400 N/m is cut into two equal halves. What is k of each half? If the two halves are then used in parallel, what is the equivalent k?
7. A car corner mass is 350 kg and the ride-height sag from droop is 0.14 m. Estimate k. If a stiffer spring raises k by 50%, what is the new sag?
8. Show that k has units kg/s². A spring exerts 45 N at 9.0 cm stretch; a second exerts 45 N at 3.0 cm. Which is stiffer, and by what factor?

## Solutions

1. F = kx = 350 × 0.040 = 14 N, directed opposite the stretch, pulling back toward natural length.
2. k = mg/x = 3.0 × 9.81 / 0.060 ≈ 491 N/m. Stretch under 7.5 kg: x = 7.5 × 9.81 / 491 ≈ 0.150 m = 15 cm. Ratio check: 7.5/3.0 × 6.0 = 15 cm.
3. y₀ = 0.80 × 9.81 / 120 ≈ 0.065 m = 6.5 cm. At 2.0 cm below equilibrium, net force = −kx = −120 × 0.020 = −2.4 N, i.e. 2.4 N upward. Gravity does not enter; it already cancelled.
4. k_eq = 200 + 300 = 500 N/m. Sag = mg/k_eq = 98.1 / 500 ≈ 0.196 m.
5. 1/k_eq = 1/200 + 1/300 = 5/600, so k_eq = 120 N/m. Total stretch = 60/120 = 0.50 m. Each spring carries the full 60 N: x₁ = 60/200 = 0.30 m, x₂ = 60/300 = 0.20 m. Sum 0.50 m, consistent.
6. Each half: k = 800 N/m (half the coils, half the stretch under same force). In parallel: 800 + 800 = 1600 N/m, four times the original. Cutting and paralleling stiffens fast.
7. k = mg/y₀ = 350 × 9.81 / 0.14 ≈ 24,500 N/m. With k raised 50% to about 36,800 N/m, sag = 3434 / 36,800 ≈ 0.093 m.
8. [k] = [F]/[x] = (kg·m/s²)/m = kg/s². First spring k = 45/0.090 = 500 N/m; second k = 45/0.030 = 1500 N/m, three times stiffer. Same force, less stretch, stiffer.

## Essay prompts

1. Explain to a shopkeeper, with numbers, why a heavier load on the same spring sags more but oscillates more slowly. Where does the extra weight go in the equations?
2. Hooke's law is a material model, not a law of nature. What experimental test would tell you a given spring has left its linear domain, and what would you do differently in your calculations then?
3. A mechanic cuts one coil off a car spring to lower the car. Predict, with reasoning, the effects on ride height, stiffness, and available travel. Which effect is most likely to cause a complaint, and why?

## Summary

A spring exerts F = −kx about its natural length, with k in N/m, valid within the elastic limit. Gravity shifts the equilibrium to y₀ = mg/k but cancels from the equation of motion about equilibrium, leaving net force −kx for displacement x from equilibrium. Springs add in parallel (k₁ + k₂) and combine by reciprocals in series. A restoring force proportional to displacement is the defining condition for simple harmonic motion.

What you can now do: measure or compute k, find equilibrium positions with and without gravity, combine springs, and state exactly where the linear model fails.

Forward link: Topic 2 turns F = −kx into the equation of motion m x'' = −kx and solves it; the same oscillator reappears in wave-damped-driven and throughout wave physics.
