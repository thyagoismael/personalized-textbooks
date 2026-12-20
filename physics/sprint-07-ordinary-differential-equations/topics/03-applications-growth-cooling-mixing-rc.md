# 3. Applications: growth, cooling, mixing, RC circuits

Four different workshops, one equation. Bacteria multiply, coffee cools, salt mixes in a tank, a capacitor charges. Each obeys, after honest modelling, a first-order ODE of the form dy/dt = (input) − (rate constant)·y, or a close relative. This topic is about the modelling step: turning words into an equation, with units, then solving and checking whether the answer describes the real thing. The solving is Topics 1–2. The judgement is new.

## 3.1 The modelling pattern

Most first-order models come from a balance: rate of change = rate in − rate out. Write it for the quantity you care about — population, temperature excess, grams of salt, charge. Then express each rate in terms of that quantity. If rate out is proportional to the quantity, you get exponential approach to a steady state. If rate in is also proportional, you get growth or decay. State assumptions out loud: well mixed, constant volume, constant surroundings, no saturation. Every assumption is a place the model can later fail, and naming it tells you where to look when data disagrees.

## 3.2 Growth with a ceiling: logistic equation

Unlimited growth dy/dt = ky fails in a finite dish. Add a carrying capacity K, the population the environment supports: dy/dt = ky(1 − y/K). When y is far below K, the bracket is near 1 and growth is exponential. As y approaches K, growth slows to zero. This is the **logistic equation**. It is separable: dy/[y(1 − y/K)] = k dt. Partial fractions (Calculus II) give ln[y/(K − y)] = kt + C, hence

y(t) = K/(1 + Ae^(−kt)), where A = (K − y₀)/y₀.

Check limits: t = 0 gives K/(1 + A) = y₀ by construction of A. As t → ∞, e^(−kt) → 0 and y → K. The curve is S-shaped, steepest at y = K/2.

Worked example. A pond supports K = 1000 fish. Stocked with y₀ = 100, k = 0.4 per year. A = 900/100 = 9. y(t) = 1000/(1 + 9e^(−0.4t)). At t = 5 years: e^(−2) ≈ 0.135, denominator 1 + 1.22 = 2.22, y ≈ 451. At t = 10: e^(−4) ≈ 0.0183, y ≈ 1000/1.165 ≈ 858. Check the early phase against pure exponential: 100e^(0.4t) at t = 5 gives 100e² ≈ 739, well above 451. The ceiling already bites at half capacity. Units: k per year, K and y in fish, exponent dimensionless. Correct.

> **Misconception:** "The logistic curve is how populations really grow." It is a two-parameter cartoon: constant K, instant response, no age structure, no predators, no seasons. It is useful because it captures saturation with minimal machinery, and dangerous if its smooth S is mistaken for a law. Fit k and K to data; do not worship them.

## 3.3 Newton's law of cooling

An object at temperature T in surroundings at T_s (constant) obeys dT/dt = −k(T − T_s), k > 0. Work with the excess u = T − T_s: du/dt = −ku, so u = u₀e^(−kt), T = T_s + (T₀ − T_s)e^(−kt). This is Topic 2 with steady state T_s. The law is an approximation, good when the temperature difference is modest and heat loss is mainly by convection with a steady airflow. Radiation loss grows as T⁴ and breaks the linear law at high temperature.

Worked example. Coffee at 90 °C in a 25 °C room, k = 0.10 per minute. T(t) = 25 + 65e^(−0.10t). After 10 min: 25 + 65e⁻¹ ≈ 25 + 23.9 = 48.9 °C. When does it reach 40 °C? 15 = 65e^(−0.1t), e^(−0.1t) = 0.231, t = −ln(0.231)/0.1 ≈ 14.6 min. Check by substitution into the ODE: dT/dt = −6.5e^(−0.1t); −k(T − 25) = −0.1(65e^(−0.1t)) = −6.5e^(−0.1t). Correct. Limit: T → 25, never below. If your formula crosses room temperature, it is wrong, not the coffee.

The same equation, run backwards, estimates time of death or when a part left a furnace: measure T now, know T_s and k, solve for t. Sensitivity warning: near T_s the exponential is flat, so small temperature errors give large time errors. The mathematics tells you where the method is trustworthy.

## 3.4 Mixing tanks

A tank of volume V litres, well mixed. Liquid flows in at rate r L/min with concentration c_in g/L, and out at the same rate r, so V stays constant. Let y(t) be grams of salt in the tank. Concentration in the tank is y/V, so salt leaves at r(y/V) g/min. Balance:

dy/dt = r·c_in − (r/V)y.

Linear, Topic 2. Steady state y = V·c_in (tank concentration equals inflow), time constant τ = V/r, the time to pump one tank volume through.

Worked example. V = 100 L, r = 5 L/min, c_in = 2 g/L, initially pure water, y(0) = 0. dy/dt = 10 − 0.05y. Steady state 200 g, τ = 20 min. y(t) = 200(1 − e^(−t/20)). After 20 min: 200(1 − e⁻¹) ≈ 126 g, concentration 1.26 g/L. After 60 min (3τ): 200(1 − e⁻³) ≈ 190 g. Check units: r·c_in = 5 × 2 = 10 g/min in; (r/V)y has units (1/min)(g) = g/min out. Check the ODE: dy/dt = 200(1/20)e^(−t/20) = 10e^(−t/20); 10 − 0.05y = 10 − 10(1 − e^(−t/20)) = 10e^(−t/20). Correct.

If inflow and outflow rates differ, V changes with time and the equation gains a variable coefficient. Still linear, still solvable by integrating factor, but the steady-state shortcut dies. Recognise which case you have before reaching for formulas.

## 3.5 RC circuits

A resistor R and capacitor C in series with a battery of voltage V₀. Let Q(t) be charge on the capacitor. Capacitor voltage is Q/C, resistor voltage is IR, and current I = dQ/dt. Kirchhoff's voltage law: R dQ/dt + Q/C = V₀. Divide by R: dQ/dt + Q/(RC) = V₀/R. Linear, steady state Q = CV₀, time constant τ = RC. Starting uncharged:

Q(t) = CV₀(1 − e^(−t/RC)), current I(t) = (V₀/R)e^(−t/RC).

Worked example. R = 10 kΩ = 10,000 Ω, C = 100 μF = 100 × 10⁻⁶ F. τ = RC = 10,000 × 10⁻⁴ = 1.0 s. Units: Ω·F = (V/A)(C/V) = C/A = seconds. Correct, and worth checking every time; τ in seconds is the whole design. With V₀ = 5 V: final charge CV₀ = 500 μC, initial current 5/10,000 = 0.5 mA, decaying with τ = 1 s. After 5 s the capacitor is at 99.3% of 5 V. A timing circuit, a camera flash, a smoothing filter: all this equation with different numbers. Discharge is the same with V₀ = 0: Q = Q₀e^(−t/RC).

> **Misconception:** "The capacitor charges linearly, then stops." It charges fastest at first, when the voltage across the resistor is largest, and slows as it fills — the same exponential approach as cooling and mixing. Any device whose rate is proportional to the remaining gap behaves this way. Learn the shape once, recognise it everywhere.

## Exercises

1. Population obeys dy/dt = 0.03y per year, y(0) = 5000. Find y after 20 years and the doubling time.
2. Logistic: K = 500, y₀ = 50, k = 0.5 per month. Write y(t) and find y after 4 months.
3. An object at 200 °C cools in 20 °C air, k = 0.05 per minute. Find T after 20 min and the time to reach 60 °C.
4. A metal part leaves a furnace; 10 min later it is 150 °C in 25 °C air, and k = 0.08 per minute. Estimate its furnace-exit temperature.
5. Mixing: V = 200 L, r = 10 L/min, c_in = 3 g/L, y(0) = 100 g. Find y(t), steady state, and y after 20 min.
6. Mixing with clean inflow: V = 50 L, r = 5 L/min, c_in = 0, y(0) = 400 g. How long until only 40 g remain?
7. RC: R = 2 kΩ, C = 470 μF, V₀ = 9 V, initially uncharged. Find τ, final charge, initial current, and capacitor voltage after one τ.
8. A drug decays with half-life 6 hours. A dose gives concentration 80 mg/L. Find concentration after 18 hours, and the time constant.

## Solutions

1. y = 5000e^(0.03t). At t = 20: 5000e^(0.6) ≈ 5000 × 1.822 = 9110. Doubling time ln 2/0.03 ≈ 23.1 years. Check: e^(0.03 × 23.1) = e^(0.693) = 2. Correct.
2. A = (500 − 50)/50 = 9. y = 500/(1 + 9e^(−0.5t)). At t = 4: e⁻² ≈ 0.135, y = 500/(1 + 1.218) ≈ 225. Below K/2 = 250, approaching the steepest point. Plausible.
3. T = 20 + 180e^(−0.05t). At t = 20: 20 + 180e⁻¹ ≈ 20 + 66.2 = 86.2 °C. Reach 60: 40 = 180e^(−0.05t), e^(−0.05t) = 0.222, t = ln(4.5)/0.05 ≈ 30.1 min.
4. T = 25 + (T₀ − 25)e^(−0.08t). At t = 10, T = 150: 125 = (T₀ − 25)e^(−0.8), e^(−0.8) ≈ 0.449, T₀ − 25 ≈ 278, T₀ ≈ 303 °C. Sensitivity: a 5 °C measurement error here moves T₀ by about 11 °C. Report the estimate with that uncertainty.
5. dy/dt = 30 − 0.05y. Steady state 600 g, τ = V/r = 20 min. y = 600 + (100 − 600)e^(−t/20) = 600 − 500e^(−t/20). At t = 20: 600 − 500e⁻¹ ≈ 600 − 184 = 416 g. Check t = 0: 100 g. Correct.
6. dy/dt = −(5/50)y = −0.1y, y = 400e^(−0.1t). Set y = 40: e^(−0.1t) = 0.1, t = ln 10/0.1 ≈ 23.0 min. That is 2.3 time constants (τ = 10 min), consistent with falling to 10%.
7. τ = RC = 2000 × 470 × 10⁻⁶ = 0.94 s. Final charge CV₀ = 470 × 10⁻⁶ × 9 = 4.23 × 10⁻³ C. Initial current 9/2000 = 4.5 mA. Voltage after τ: 9(1 − e⁻¹) ≈ 5.69 V.
8. Three half-lives in 18 h: 80/8 = 10 mg/L. τ = 6/ln 2 ≈ 8.66 h. Check: 80e^(−18/8.66) = 80e^(−2.079) = 80 × 0.125 = 10. Correct.

## Essay prompts

1. Four systems in this topic share one equation. What do they have in common physically, and where does the analogy break for each?
2. Your cooling model predicts T below room temperature at large t. List three possible causes, in order of likelihood, and how you would test each.
3. Explain to a shopkeeper why rinsing a tank with clean water never quite reaches zero contamination, and why three tank-volumes of rinse water is a practical stopping rule.

## Summary

Balance equations — rate in minus rate out — produce first-order ODEs. Logistic growth adds a carrying capacity to exponential growth. Cooling, mixing, and RC charging are the same linear equation: exponential approach to a steady state with a time constant you can compute from the hardware (1/k, V/r, RC). Assumptions named at the start mark where the model will fail.

**What you can now do:** model growth, cooling, mixing, and RC circuits from words, solve them, and check units, limits, and sensitivity.

**Used later in:** thermodynamics, circuits and filters, chemical and biological process models, and control theory (node math-ordinary-differential-equations).
