# 1. Damping Forces and the Equation of Motion

Push a workshop door fitted with a hydraulic closer and let go. It does not slam, and it does not swing back and forth. It returns once, slowly, and stops. Push a swing and let go: it oscillates, but each arc is smaller than the last, and after a minute it hangs still. Simple harmonic motion, the previous sprint, described neither case honestly, because it assumed no energy ever leaves. Real oscillators lose energy to friction, air, oil, and internal flexing. This sprint adds that loss, and then adds a periodic push. Those two additions — damping and driving — explain shock absorbers, radio tuning, bridges that must not shake, and why a washing machine walks across the floor at one particular spin speed.

## What damping is

**Damping** is any force that opposes motion and removes mechanical energy, converting it mostly to heat. Three forms cover most practical cases.

**Viscous damping** is proportional to velocity and opposite to it:

$$F_d = -b v$$

Here v = dx/dt is velocity, x is displacement from equilibrium, and **b**, the **damping coefficient**, has units N·s/m (equivalently kg/s). Oil dashpots, shock absorbers, air resistance at low speed, and eddy-current brakes are approximately viscous. This is the form this sprint solves exactly, because it keeps the equation linear.

**Dry (Coulomb) friction** has roughly constant magnitude, μ_k N, and only its direction flips with velocity: F_d = −μ_k N sign(v). A block sliding on a bench behaves this way. Amplitude then falls by a fixed amount each cycle, not by a fixed fraction, and motion can stop dead with the spring still stretched, stuck inside a dead zone where spring force cannot beat static friction.

**Quadratic drag** is F_d = −c v|v|, important for fast motion through air or water: a swinging pendulum bob at high speed, a falling tool, a vehicle. Amplitude decays like 1/t rather than exponentially.

Real systems mix all three, plus **structural damping**: internal friction inside flexing material, roughly proportional to displacement amplitude per cycle. The engineering habit is to fit whichever model matches measured decay, and the viscous model is the default first attempt because its mathematics is clean and often close enough.

## The equation of motion

Take a mass m on a spring of stiffness k, with viscous damping b, and an external force F(t). Newton's second law, sum of forces = m a, gives

$$m x'' + b x' + k x = F(t)$$

where primes mean derivatives with respect to time: x' = v, x'' = a. Read it as a budget: inertia term, damping term, spring term, balanced against whatever you apply. With no applied force, F(t) = 0, this is the **free damped oscillator**. Divide by m to get the standard form used all sprint:

$$x'' + 2γ x' + ω₀² x = F(t)/m$$

Two parameters now run everything. **ω₀ = √(k/m)** is the **natural angular frequency**: the frequency the undamped system would have, in rad/s. **γ = b/(2m)** is the **damping rate**, in 1/s; the factor 2 is a convention chosen so later formulas stay simple. A third, dimensionless, parameter compares them: the **damping ratio**

$$ζ = γ/ω₀ = b/(2√(k m))$$

ζ (zeta) says how strong damping is relative to the boundary between oscillating and not oscillating. That boundary is **critical damping**, b_c = 2√(k m) = 2mω₀, where ζ = 1. Below it (ζ < 1) the system oscillates while decaying; above it (ζ > 1) it creeps back without oscillating. Topics 2 and 3 solve those cases. Note what ζ buys you: a pure number, comparable across systems. A car suspension at ζ ≈ 0.3 and a door closer at ζ ≈ 1.2 are immediately understood, whatever their masses.

## Solving by trial exponential

From the ODE sprint: for a linear equation with constant coefficients, try x = e^(r t). Substituting into the free equation gives the **characteristic equation**

$$r² + 2γ r + ω₀² = 0, \qquad r = -γ ± √(γ² - ω₀²)$$

Everything follows from the sign inside the square root. If γ < ω₀ the root is imaginary and you get oscillation inside a decaying exponential envelope. If γ > ω₀ both roots are real and negative: pure decay, no oscillation. If γ = ω₀ the roots coincide. The negative real part, −γ, is the decay rate in every case; damping never makes a passive system grow, because b > 0 removes energy. (If a calculation gives growth, you have a sign error or an active system with a power source, such as a badly tuned feedback controller.)

## Worked example 1: the recurring system

All sprint we reuse one bench system: m = 0.50 kg, k = 200 N/m, b = 0.40 N·s/m.

ω₀ = √(200/0.50) = √400 = 20 rad/s, so f₀ = ω₀/(2π) ≈ 3.18 Hz and period T₀ ≈ 0.314 s.

γ = 0.40/(2 × 0.50) = 0.40 s⁻¹. ζ = 0.40/20 = 0.020. Critical damping would need b_c = 2√(200 × 0.50) = 20 N·s/m, fifty times larger. This is a lightly damped oscillator: it will ring for many cycles.

Force check: stretch it x = 0.050 m; spring force = k x = 10 N. Move it at v = 0.30 m/s; damping force = b v = 0.12 N. Damping is a small correction per instant, but it acts every instant, always against motion, so over seconds it drains the energy. That contrast — small force, decisive long-term effect — is the whole character of light damping.

## Worked example 2: one corner of a car

A car corner carries about m = 320 kg on a spring k = 20,000 N/m. Then ω₀ = √(20,000/320) = √62.5 ≈ 7.9 rad/s, f₀ ≈ 1.26 Hz — the familiar slow bounce of a car body, near 1 Hz by design, because human comfort prefers it. Critical damping b_c = 2√(20,000 × 320) ≈ 5060 N·s/m. A typical shock absorber gives b ≈ 2500 N·s/m, so ζ ≈ 0.49. Deliberately underdamped: enough control to stop wallowing after a bump, not so much that every stone in the road is transmitted rigidly to the body. If the damper leaks its oil, b falls toward a few hundred, ζ toward 0.05, and the car bounces many times after each bump — the classic worn-shock test of pushing a corner down and counting bounces.

Check the static sag: weight m g = 320 × 9.81 ≈ 3140 N compresses the spring by 3140/20,000 ≈ 0.157 m. That is why ω₀ can also be written √(g/sag): √(9.81/0.157) ≈ 7.9 rad/s. Same number, two routes; sag is measurable with a ruler, which makes this a useful workshop check on any suspension or mount.

> **Misconception:** "Damping is friction, so more damping is always safer and better." Wrong. Damping removes energy, but it also transmits force: a very stiff damper couples the mass rigidly to whatever shakes it. A critically damped door is good; a critically damped car suspension would hammer the passengers and lose tyre contact on rough roads; an overdamped measuring instrument responds too slowly to read. The right ζ depends on the job: near 1 for a pointer that must settle fast without overshoot, 0.2–0.5 for vehicles, near 0 for a clock pendulum or a tuned radio circuit that must keep oscillating or select one frequency sharply.

## Gravity and equilibrium

If the spring hangs vertically, gravity shifts the equilibrium position by m g/k but does not change ω₀, γ, or ζ, provided x is measured from the new equilibrium. The constant gravity term cancels against the static spring stretch. This is why the same equations describe horizontal and vertical oscillators; only the zero of x moves. The same trick handles constant preloads in mounts and cables.

## Exercises

1. For m = 2.0 kg, k = 50 N/m, b = 1.0 N·s/m, find ω₀, f₀, γ, ζ, and b_c. Is it underdamped?
2. A 0.20 kg mass on a k = 80 N/m spring has ζ = 0.10. Find b and γ.
3. The recurring system (m = 0.50, k = 200, b = 0.40) moves at v = −0.60 m/s through x = 0.030 m. Find spring force, damping force, net force, and acceleration, with signs.
4. A door closer acts on an effective inertia modelled as m = 5.0 kg, k = 20 N/m. What b gives critical damping? What ζ results if b = 30 N·s/m?
5. A machine mount sags 25 mm under its load. Estimate f₀ of the mounted machine. (Use ω₀ = √(g/sag).)
6. Show that b has units kg/s, and that γ and ω₀ have the same units, so ζ is dimensionless.
7. A pendulum in air loses amplitude by a roughly constant fraction each swing; the same pendulum with a rubbing pivot loses a roughly constant amount each swing. Which model fits each, and what measurement distinguishes them?
8. For the car corner of Worked example 2, the damper degrades to b = 400 N·s/m. Find ζ. Qualitatively, what does the driver feel after a speed bump?

## Solutions

1. ω₀ = √(50/2) = 5.0 rad/s; f₀ ≈ 0.80 Hz. γ = 1.0/4.0 = 0.25 s⁻¹. ζ = 0.25/5.0 = 0.050. b_c = 2√(100) = 20 N·s/m. ζ < 1: underdamped, lightly.
2. ω₀ = √(80/0.20) = 20 rad/s. γ = ζ ω₀ = 2.0 s⁻¹. b = 2mγ = 2 × 0.20 × 2.0 = 0.80 N·s/m. Check: b_c = 2√(16) = 8.0, and 0.10 × 8.0 = 0.80. Consistent.
3. Spring force = −k x = −6.0 N. Damping force = −b v = −0.40 × (−0.60) = +0.24 N (opposing the negative velocity). Net = −5.76 N. a = −5.76/0.50 = −11.5 m/s². Damping is a 4% correction here.
4. b_c = 2√(20 × 5.0) = 20 N·s/m. b = 30 gives ζ = 1.5: overdamped, closes slowly without slamming or rebounding.
5. ω₀ = √(9.81/0.025) = √392 ≈ 19.8 rad/s; f₀ ≈ 3.2 Hz. Softer mounts (more sag) isolate better at high frequency but allow more travel.
6. [b] = [F]/[v] = (kg·m/s²)/(m/s) = kg/s. γ = b/(2m) gives (kg/s)/kg = 1/s. ω₀ = √(k/m): k is N/m = kg/s², divided by kg gives 1/s², square root 1/s. Ratio ζ has no units.
7. Constant fraction: viscous model, exponential decay. Constant amount: dry friction. Plot peak amplitude against cycle number: exponential curve versus straight line to zero (then sticking). The plot decides the model, not preference.
8. ζ = 400/5060 ≈ 0.079. The corner bounces many times after the bump, tyre load varies strongly, grip and comfort both suffer. This is the push-and-count test failing.

## Essay prompts

1. Explain to a shopkeeper why a shock absorber is not a spring and not a brake: what each part does with energy, and what happens when the damper's oil leaks.
2. "More damping is always safer." Attack or defend this claim using a door closer, a car suspension, and a clock pendulum. What quantity decides the right amount in each case?
3. A real oscillator's amplitude decays neither purely exponentially nor purely linearly. What would you measure, and how would you decide which model to fit for predicting when it effectively stops?

## Summary

Damping removes mechanical energy; the viscous model F_d = −b v keeps the equation linear: m x'' + b x' + k x = F(t). Standard form x'' + 2γ x' + ω₀² x = F(t)/m, with ω₀ = √(k/m), γ = b/(2m), ζ = γ/ω₀, and critical damping b_c = 2√(k m). The characteristic roots r = −γ ± √(γ² − ω₀²) sort every system into underdamped, critical, or overdamped.

What you can now do: write the equation of motion for any mass–spring–damper, compute ω₀, γ, ζ, b_c, and classify the regime before solving anything.

Forward link: Topic 2 solves the underdamped case (ζ < 1) — oscillation inside an exponential envelope — the regime of pendulums, suspensions, and most ringing structures (wave-damped-driven).
