# Topic 7 — RC Charging and Discharging

Press a camera flash button and a small lamp glows while the flash charges, then the flash fires in a burst far brighter than the battery could sustain directly. A capacitor is being filled slowly through a resistor, then emptied quickly. The same pair, resistor and capacitor, sets timing in oscillators, smooths power supplies, debounces switches, and decides how fast a signal edge rises in digital electronics. This topic derives the exponential behaviour once, carefully, because you will meet the same mathematics in radioactive decay, cooling, and first-order systems everywhere in engineering.

## Capacitor, briefly

A **capacitor** is two conductors separated by an insulator. It stores charge +Q on one plate and −Q on the other, with voltage V between plates proportional to Q:

$$ Q = CV $$

**Capacitance** C is in farads (F), 1 F = 1 C/V. One farad is huge; practical values run from picofarads (10⁻¹² F) in radio circuits to microfarads (10⁻⁶ F) and millifarads in power supplies, with supercapacitors reaching thousands of farads at low voltage. Stored energy is:

$$ U = (1/2)CV^2 = Q^2/(2C) $$

Current into a capacitor is the rate of change of its charge: I = dQ/dt = C dV/dt, for fixed C. That one relation drives everything below. A capacitor resists changes in its voltage: to change V instantly would need infinite current. In DC steady state, dV/dt = 0, so a capacitor acts as an open circuit. It blocks steady DC and passes changes. Remember both halves of that sentence.

## Charging through a resistor

Connect source ε, resistor R, and initially uncharged capacitor C in series, close the switch at t = 0. Loop rule at any instant, with Q the charge on the positive plate and I = dQ/dt:

$$ \varepsilon - IR - Q/C = 0, \qquad R\,dQ/dt + Q/C = \varepsilon $$

This is a first-order linear differential equation, the kind from the ODE sprint. Its solution with Q(0) = 0 is:

$$ Q(t) = C\varepsilon(1 - e^{-t/RC}), \qquad V_C(t) = \varepsilon(1 - e^{-t/RC}), \qquad I(t) = (\varepsilon/R)e^{-t/RC} $$

The product τ = RC is the **time constant**, in seconds: Ω × F = (V/A)(C/V) = C/A = s. Units close. At t = τ, the capacitor reaches 1 − e⁻¹ ≈ 63% of final voltage, and current falls to e⁻¹ ≈ 37% of its initial value. At t = 3τ, about 95%. At 5τ, about 99.3%, treated as fully charged for most practical purposes. Initially the uncharged capacitor acts like a short circuit, V_C = 0, so I(0) = ε/R, set entirely by the resistor. Finally it acts open, I → 0, V_C → ε. The exponential interpolates between those two resistive extremes. Limiting cases check the formula at both ends, as they should.

**Worked example 1 — a one-second timer.** R = 10 kΩ, C = 100 µF, ε = 5.0 V. τ = 10,000 × 100 × 10⁻⁶ = 1.0 s. Final charge Q_max = Cε = 100 × 10⁻⁶ × 5.0 = 500 µC. Initial current I₀ = 5.0/10,000 = 0.50 mA. At t = 1.0 s: V_C = 5.0 × 0.632 = 3.16 V, I = 0.50 × 0.368 = 0.184 mA. Check loop: IR = 0.184 × 10⁻³ × 10,000 = 1.84 V; 1.84 + 3.16 = 5.00 V. Correct. Stored energy at full charge: (1/2)CV² = 0.5 × 100 × 10⁻⁶ × 25 = 1.25 mJ. Energy supplied by source: εQ_max = 5.0 × 500 × 10⁻⁶ = 2.50 mJ. Exactly half the supplied energy is stored; the other half became heat in the resistor, regardless of R. Smaller R charges faster with larger current; the energy split is unchanged. That is a real result, not an approximation, for charging from a fixed-voltage source through any resistor.

## Discharging

Charge the capacitor to V₀, disconnect the source, connect it across R. Now the loop rule gives R dQ/dt + Q/C = 0, with solution:

$$ Q(t) = Q_0 e^{-t/RC}, \qquad V_C(t) = V_0 e^{-t/RC}, \qquad I(t) = (V_0/R)e^{-t/RC} $$

with current direction opposite to charging. Same τ. Voltage falls to 37% in one time constant, to half in τ ln 2 ≈ 0.693τ, the half-life. All stored energy ends as heat in R: integrating I²R over all time gives (1/2)CV₀², as conservation demands. A charged capacitor across a small resistance discharges violently: a 10,000 µF capacitor at 50 V stores (1/2)(0.010)(2500) = 12.5 J, enough for a loud spark, melted screwdriver tip, and a burn. Discharge power-supply capacitors through a resistor, never a dead short, and verify with a meter. Topic 8 returns to this.

> **Misconception:** "A capacitor charges up and then current keeps flowing through it steadily, like a battery." No. In DC steady state a capacitor is an open circuit; current stops. What flowed was charge onto one plate and off the other, never through the insulator. A battery maintains current indefinitely (until chemistry runs out); a capacitor stores a fixed charge Q = CV and is done.

## Reading the exponential like an engineer

Three habits. First, estimate τ before anything else; it sets the timescale of the whole problem. Second, think in multiples of τ: 63%, 86% (2τ), 95% (3τ), 99% (5τ) for charging. Third, check initial and final states as pure resistor problems: capacitor as short (if uncharged) or open (if settled), or as a fixed voltage source equal to its present V_C at any instant. That last view solves switching problems: capacitor voltage cannot jump, so V_C just after a switch moves equals V_C just before; currents can jump.

Real capacitors leak: a large resistance in parallel with the ideal C slowly self-discharges them, and electrolytics have polarity, equivalent series resistance, and voltage ratings that punish abuse. A reversed electrolytic can vent or burst. The ideal model is the starting point; the datasheet is the contract.

## Calculation exercises

1. R = 2.0 kΩ, C = 50 µF. Find τ. How long to reach about 95% of final voltage when charging?
2. A 12 V source charges C = 200 µF through R = 1.0 kΩ, starting uncharged. Find τ, initial current, final charge, and V_C at t = τ.
3. A capacitor C = 10 µF charged to 20 V discharges through R = 5.0 kΩ. Find τ, initial discharge current, V_C after 0.10 s, and total energy dissipated in R.
4. Charging: how many time constants to reach 99% of ε? Use −ln(0.01). If τ = 0.20 s, what time is that?
5. A timing circuit needs τ = 2.0 s with C = 470 µF. What R is required? What initial current flows from a 9.0 V source?
6. A capacitor stores 0.80 J at 40 V. Find C and Q. If it discharges through 100 Ω, find τ and initial current.
7. R = 100 Ω, C = 1000 µF, ε = 10 V charging from zero. Find I at t = 0, t = τ, and t = 3τ. Find energy stored at full charge and energy dissipated in R during charging.
8. A charged capacitor, V₀ = 15 V, C = 100 µF, is connected across R = 3.0 kΩ. Find the time for V_C to fall to 5.0 V. (Solve 5 = 15e^(−t/τ).)

## Essay prompts

1. Explain to a shopkeeper why a camera flash needs charging time and why the flash can be brighter than the battery alone could ever make it. Where does the extra brightness come from, energetically?
2. Half the energy is lost charging a capacitor from a fixed voltage through a resistor, whatever R is. Is that a law of nature or a property of this charging method? How could you charge more efficiently, in principle?
3. A capacitor blocks steady DC but passes changes. Use I = C dV/dt to explain both halves, then explain why a series capacitor in an audio line blocks DC offset but passes music, and what it does to very low frequencies.

## Solutions

1. τ = 2000 × 50 × 10⁻⁶ = 0.10 s. 95% at about 3τ = 0.30 s.
2. τ = 1000 × 200 × 10⁻⁶ = 0.20 s. I₀ = 12/1000 = 12 mA. Q_max = 200 × 10⁻⁶ × 12 = 2.4 mC. V_C(τ) = 12 × 0.632 ≈ 7.6 V.
3. τ = 5000 × 10 × 10⁻⁶ = 0.050 s. I₀ = 20/5000 = 4.0 mA. At t = 0.10 s = 2τ: V_C = 20e⁻² = 20 × 0.135 = 2.7 V. Energy: (1/2)CV₀² = 0.5 × 10 × 10⁻⁶ × 400 = 2.0 mJ, all dissipated in R.
4. 1 − e^(−t/τ) = 0.99 gives e^(−t/τ) = 0.01, t/τ = ln 100 = 4.61. Time = 4.61 × 0.20 ≈ 0.92 s.
5. R = τ/C = 2.0/(470 × 10⁻⁶) ≈ 4255 Ω, about 4.3 kΩ. I₀ = 9.0/4255 ≈ 2.1 mA.
6. C = 2U/V² = 1.6/1600 = 0.0010 F = 1000 µF. Q = CV = 0.040 C. τ = RC = 100 × 0.001 = 0.10 s. I₀ = 40/100 = 0.40 A.
7. τ = 100 × 1000 × 10⁻⁶ = 0.10 s. I₀ = 10/100 = 0.10 A. I(τ) = 0.10 × 0.368 = 36.8 mA. I(3τ) = 0.10 × 0.0498 ≈ 5.0 mA. Stored: (1/2)(0.001)(100) = 0.050 J. Dissipated in R during charging: also 0.050 J; source supplied 0.10 J.
8. τ = 3000 × 100 × 10⁻⁶ = 0.30 s. 5/15 = e^(−t/τ), so t = τ ln 3 = 0.30 × 1.099 ≈ 0.33 s.

## Summary

A capacitor obeys Q = CV, stores (1/2)CV², and takes current I = C dV/dt; in DC steady state it is an open circuit. Charging through R gives V_C = ε(1 − e^(−t/RC)) and discharging gives V_C = V₀e^(−t/RC), with time constant τ = RC setting the scale: 63% in one τ, about 95% in 3τ, half-life 0.693τ. Half the source energy is lost as heat in resistive charging. You can now design and analyse RC timing, predict currents at any time, and handle stored-energy hazards quantitatively. Forward: Topic 8 measures these circuits without disturbing them, and wires houses without killing anyone (node em-circuits-dc).
