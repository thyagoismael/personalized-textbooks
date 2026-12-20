# Topic 1 — Capacitance: Charge Stored per Volt

A camera flash must dump a burst of light in about a millisecond. A battery cannot deliver that burst directly: its internal chemistry and resistance limit the current. So the camera spends seconds quietly charging a **capacitor**, then releases the stored charge through the flash tube almost at once. A defibrillator does the same job at larger scale, storing hundreds of joules and delivering them in milliseconds. A phone power supply does the opposite job, using small capacitors to absorb sudden voltage spikes and supply sudden current demands, smoothing what the load sees. In each case the device is two conductors separated by an insulator, and the useful question is: how much charge separation do I get for each volt I apply?

That ratio is the whole topic. Everything else — plate geometry, dielectrics, energy — is a way to compute or change it.

## The definition

A **capacitor** is a system of two conductors (the **plates**, even when they are not flat) separated by an insulating region, arranged so that charge +Q can be placed on one conductor and −Q on the other. The net charge of the whole device is then zero. Charging means moving electrons from one plate to the other through an external circuit; no charge crosses the gap in an ideal capacitor.

When charge Q (the magnitude on the positive plate) is separated, a potential difference V appears between the plates. Experiment and theory agree that, for a fixed geometry and fixed materials, Q is proportional to V. The constant of proportionality is the **capacitance** C:

$$ Q = C V, \qquad C = Q / V $$

The SI unit is the **farad**, symbol F: 1 F = 1 C/V. One farad is enormous for an ordinary two-plate device. Practical values run from picofarads (1 pF = 10⁻¹² F) in radio circuits, through nanofarads and microfarads (1 μF = 10⁻⁶ F) in power supplies, to millifarads in large electrolytic capacitors. **Supercapacitors**, which use nanometre-scale charge separation at porous electrodes, reach 1 F and far beyond, but at low voltage. The prefix is part of the number. Writing C = 10 when you mean 10 μF is an error of a million, and it is the most common arithmetic failure in this sprint. Convert to farads before substituting, or carry the prefix consciously through every line.

Capacitance depends on geometry and on the insulating material between the plates. It does not depend on Q or V, as long as the material behaves linearly and nothing breaks down. Double the applied voltage and you double the separated charge; the ratio stays put. That is what makes C a property of the device rather than of the moment.

> **Misconception:** "A capacitor stores charge, so a charged capacitor has net charge Q." It stores *separated* charge: +Q on one plate and −Q on the other, net zero. What is stored usefully is the separation, and with it energy (Topic 5). If you touch both terminals through a resistor, electrons flow back, the separation collapses, and the energy becomes heat or light. No electrons were created during charging and none are destroyed during discharge.

A second, quieter misconception: "bigger voltage rating means bigger capacitance." The voltage rating is a survival limit set by insulation breakdown (Topic 7). A 10 μF capacitor rated at 16 V and one rated at 400 V have the same capacitance; the second is simply built with thicker or better insulation and is physically larger. Capacitance and voltage rating are independent specifications, and a design must satisfy both.

## Capacitance of an isolated sphere

Even a single conductor has capacitance relative to infinity (or to distant ground). For an isolated conducting sphere of radius R carrying charge Q, the potential relative to infinity is V = Q/(4π ε₀ R), from the previous sprint on electric potential. Therefore

$$ C = Q/V = 4\pi \varepsilon_0 R $$

with ε₀ = 8.85 × 10⁻¹² C²/(N·m²). For R = 0.10 m, C = 4π × 8.85 × 10⁻¹² × 0.10 ≈ 1.1 × 10⁻¹¹ F = 11 pF. That is the scale of stray capacitance: any metal object of hand size sitting in a circuit contributes picofarads whether you wanted it or not, and at radio frequencies that matters.

Scale it up: Earth, radius 6.37 × 10⁶ m, treated as an isolated sphere, has C ≈ 4π ε₀ × 6.37 × 10⁶ ≈ 7.1 × 10⁻⁴ F, about 710 μF. The whole planet is less than a millifarad to infinity. This is a useful shock to intuition: farads are hard. Getting 1 F from two plates requires either huge area, tiny separation, a high-permittivity material, or the electrochemical trick of supercapacitors. Topic 2 makes that quantitative.

Note the pattern: C grows only linearly with R for a sphere, while area grows as R². Capacitance is set by the field geometry of the whole arrangement, not by surface area alone.

## Charging, and what the battery actually does

Connect an uncharged capacitor to a battery of voltage V₀ through a resistor. Initially the capacitor voltage is zero, so the full battery voltage drives current. Electrons accumulate on one plate; the capacitor voltage rises toward V₀; current falls. At the end, capacitor voltage equals battery voltage, current stops, and Q = C V₀. The resistor controls how fast this happens (the RC time constant belongs to the circuits sprint), not the final charge. An ideal capacitor in a steady DC circuit is an open circuit: after charging, no current flows. That is why capacitors block DC and pass changing signals, a fact every power supply and audio circuit exploits.

Polarity matters for some real devices. Electrolytic capacitors are built for one polarity; reverse them and the insulating oxide layer degrades, gas forms, and the part can vent or burst. Ceramic and film capacitors are non-polar. The physics in this sprint is symmetric; the engineering parts are not always.

## Sharing charge between capacitors

Charge conservation plus a common final voltage solves a classic problem. Charge a capacitor C₁ to V₁, disconnect it, then connect it across an uncharged capacitor C₂. Charge redistributes until both share one voltage V. Total charge on the connected positive plates is conserved: C₁V₁ = (C₁ + C₂)V, so V = C₁V₁/(C₁ + C₂). The final stored energy is less than the initial; the difference becomes heat (and a spark, and electromagnetic radiation) in the connecting wires, however small their resistance. This is not a paradox; it is Topic 5's energy bookkeeping with a loss channel. It is also why connecting a charged capacitor bank to a discharged one without a pre-charge resistor can weld contacts.

## Worked checks

**Check 1 — flash capacitor.** A flash unit uses C = 100 μF charged to 300 V. Separated charge: Q = CV = 100 × 10⁻⁶ × 300 = 3.0 × 10⁻² C = 30 mC. Units: F × V = (C/V) × V = C, correct. In electrons, N = Q/e = 0.030/(1.602 × 10⁻¹⁹) ≈ 1.9 × 10¹⁷ electrons moved from one plate to the other. Large count, modest charge: the usual electrostatic situation.

**Check 2 — what voltage?** A 4.7 μF capacitor carries Q = 56 μC on its positive plate. V = Q/C = 56 × 10⁻⁶/(4.7 × 10⁻⁶) ≈ 12 V. The prefixes cancel because both numerator and denominator carry 10⁻⁶; noticing that is faster and safer than converting both. Limiting check: if Q were 4.7 μC, V would be exactly 1 V, by the definition of the farad scaled down.

**Check 3 — sharing.** C₁ = 10 pF charged to 100 V holds Q = 1.0 nC. Connected to uncharged C₂ = 30 pF, common voltage V = 1.0 × 10⁻⁹/(40 × 10⁻¹²) = 25 V. Final charges: 0.25 nC and 0.75 nC, sum 1.0 nC. Conservation holds; voltage fell because the same charge now spreads over more capacitance.

## Calculation exercises

1. A capacitor of 10 μF is charged to 12 V. Find Q, and the number of electrons transferred between plates.
2. A capacitor holds 45 μC at 9.0 V. Find C in μF and in farads.
3. An isolated sphere of radius 5.0 cm: find C. What charge does it hold at 1000 V relative to infinity?
4. Estimate the capacitance to infinity of a metal ball of radius 1.0 m. Compare with a 1 F supercapacitor: by what factor do they differ?
5. A supercapacitor of 1.0 F is charged to 2.7 V. Find Q and the electron count. Why is the voltage so low compared with a flash capacitor?
6. A 2.2 mF capacitor is charged to 25 V, then the voltage is doubled by a stronger supply. State C, Q, and the ratio of final to initial Q at each step.
7. C₁ = 6.0 μF charged to 20 V is disconnected and connected across uncharged C₂ = 4.0 μF. Find the common voltage and each final charge.
8. You need to separate Q = 1.0 mC with at most 50 V available. What minimum capacitance is required? Express it in μF.

## Essay prompts

1. Explain to a shopkeeper why a capacitor can deliver a flash burst that a battery cannot, without claiming it creates energy or charge. Where did the burst energy come from, and over what time was it collected?
2. "Capacitance is how much charge a capacitor can hold." Attack this sentence: what is missing, and what wrong prediction does it make when the same capacitor is used at two voltages?
3. Earth is only about 710 μF to infinity, yet a component the size of a coin can be 1 F. What must be different about its internal geometry? Answer qualitatively; Topic 2 will make it quantitative.

## Solutions

1. Q = 10 × 10⁻⁶ × 12 = 1.2 × 10⁻⁴ C = 120 μC. N = 1.2 × 10⁻⁴/1.602 × 10⁻¹⁹ ≈ 7.5 × 10¹⁴ electrons.
2. C = 45 × 10⁻⁶/9.0 = 5.0 × 10⁻⁶ F = 5.0 μF.
3. C = 4π ε₀ × 0.050 ≈ 5.6 × 10⁻¹² F = 5.6 pF. Q = CV = 5.6 × 10⁻¹² × 1000 = 5.6 nC.
4. C = 4π ε₀ × 1.0 ≈ 1.1 × 10⁻¹⁰ F = 110 pF. Ratio 1/(1.1 × 10⁻¹⁰) ≈ 9 × 10⁹: the supercapacitor is about ten billion times larger, from internal area and nanometre separation, not outer size.
5. Q = 1.0 × 2.7 = 2.7 C. N ≈ 1.7 × 10¹⁹ electrons. Voltage is limited by electrochemical breakdown of its electrolyte, a few volts; its huge C compensates in Q = CV.
6. C stays 2.2 mF. At 25 V, Q = 55 mC. At 50 V, Q = 110 mC, exactly double. Capacitance is a property of the device, not of the charging state.
7. Initial Q = 6.0 × 10⁻⁶ × 20 = 120 μC. Common V = 120 μC/(10 μF) = 12 V. Final charges: 72 μC on C₁, 48 μC on C₂. Sum 120 μC, conserved.
8. C = Q/V = 1.0 × 10⁻³/50 = 2.0 × 10⁻⁵ F = 20 μF minimum.

## Summary

Capacitance is separated charge per volt, C = Q/V, measured in farads, with practical values from picofarads to farads only in supercapacitors. It depends on geometry and materials, not on Q or V. A charged capacitor has net charge zero; charging moves electrons between plates. An isolated sphere has C = 4π ε₀ R, which sets the picofarad scale of stray capacitance. You can now compute Q, V, or C from the other two, convert prefixes without losing factors of a million, and solve charge-sharing by conservation plus common voltage. Forward: Topic 2 derives C for parallel plates, the geometry inside almost every real capacitor, and shows why area and separation dominate design.
