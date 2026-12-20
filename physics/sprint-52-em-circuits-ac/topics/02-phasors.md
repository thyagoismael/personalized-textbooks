# 2. Phasors: turning sine waves into arrows

Two voltages in series: one peaks at 30 V, the other peaks at 40 V, but they peak a quarter-cycle apart. What is the peak of the sum? Not 70 V. Not 50 V by luck — exactly 50 V, by geometry. Adding sine waves with different timing by hand is miserable. Phasors turn each sine wave into a rotating arrow, and addition becomes arrow addition. This is the bookkeeping tool that makes all of AC circuit analysis tractable. Without it, Topic 4 is calculus; with it, Topic 4 is a right triangle.

If complex numbers are familiar, this topic is mostly translation. If not, the arrow picture alone carries you through this sprint.

## 2.1 Phase: timing expressed as an angle

Two sine waves of the same frequency can differ by a time shift. **Phase difference** expresses that shift as an angle: one full period T corresponds to 360° (or 2π radians). A shift of T/4 is 90°. At 60 Hz, T = 16.7 ms, so 90° is 4.17 ms and 30° is 1.39 ms. Small times, large consequences.

We write a voltage as v(t) = V_p sin(ω t + φ). The angle φ is the **phase**. If φ > 0, the wave is shifted earlier in time: it peaks sooner. We say it **leads** a reference wave with φ = 0. If φ < 0, it **lags**. "Current lags voltage by 90°" means current peaks a quarter period after voltage. That single sentence describes an ideal inductor (Topic 3).

Only phase differences matter. Choosing a reference (usually the source voltage or the series current) and measuring all other phases against it is standard practice, not a physical claim about absolute time.

## 2.2 The phasor

A **phasor** is an arrow (a vector in a plane) representing a sine wave of known frequency. Its length is the amplitude — in this sprint, usually the RMS value, because power calculations use RMS. Its angle is the phase. Imagine the arrow rotating counterclockwise at angular speed ω; its vertical projection traces the sine wave. For calculation we freeze all arrows at one instant, because they all rotate together and their relative angles never change. That freezing is the whole trick.

Phasors add like vectors: place them tip to tail, or add horizontal and vertical components separately. The sum phasor represents the sum sine wave. This works because sine waves of the same frequency add to a sine wave of that frequency. Different frequencies cannot be combined into one phasor; that case needs Fourier methods from an earlier node.

Worked example. v_1 has RMS 30 V at phase 0°. v_2 has RMS 40 V at phase 90°. Components: v_1 = (30, 0), v_2 = (0, 40). Sum = (30, 40). Magnitude = √(30² + 40²) = 50 V RMS. Angle = arctan(40/30) ≈ 53.1°. So the series total is 50 V RMS leading the reference by 53.1°. Check limiting cases: if both were at 0°, sum would be 70 V; if opposed at 180°, 10 V. 50 V sits between, as it must. Check units: volts add to volts componentwise. The naive answer 70 V overstates the true voltage by 40%. In a real circuit that error means wrong current, wrong power, wrong component ratings.

## 2.3 Complex numbers: phasors with algebra

A phasor with components (a, b) is written as a **complex number** a + jb, where j is the imaginary unit, j² = -1. Engineers use j because i already means current. The **real part** a is the horizontal component; the **imaginary part** b is the vertical component. "Imaginary" is a historical misnomer; b is as measurable as a — it is the component 90° out of phase.

Two forms matter. **Rectangular form** a + jb is best for addition and subtraction. **Polar form** M ∠ θ (magnitude M, angle θ) is best for multiplication and division: magnitudes multiply, angles add. Conversion: M = √(a²+b²), θ = arctan(b/a) (mind the quadrant), a = Mcos θ, b = Msin θ.

Worked example. A phasor 10 ∠ 30° V: a = 10cos 30° ≈ 8.66 V, b = 10sin 30° = 5.00 V, so 8.66 + j5.00 V. Reverse: 30 + j40 has magnitude 50 and angle 53.1°, as above. Multiplying by j rotates a phasor by +90° without changing length: j × (30 + j40) = j30 + j² 40 = -40 + j30, magnitude still 50, angle now 143.1°. This is why j appears in impedance: inductors and capacitors shift phase by exactly 90°.

Division in polar form: (100 ∠ 53.1°)/(50 ∠ 53.1°) = 2 ∠ 0°. Angles subtract. Ohm's law for AC, V = IZ, is exactly this: divide voltage phasor by impedance (a complex number, Topic 4) to get current magnitude and phase in one step.

## 2.4 What phasors cannot do

Phasors assume steady state: the circuit has been running long enough that transients died out, and every voltage and current is a sine at the source frequency. Switch-on surges, faults, and distorted waveforms are outside the model. Nonlinear loads (rectifiers, many LED drivers) draw non-sine current; phasor analysis then describes only the fundamental component. Knowing a tool's boundary is part of using it.

Also, phasor magnitudes must be consistent: all peak or all RMS. Mixing them introduces √2 errors that survive casual checking because the angles still look right. This sprint uses RMS phasors unless stated.

> **Misconception:** "Voltages in series add up: 30 V plus 40 V is 70 V, so a meter across both must read 70 V." Only if they are in phase. A meter reads RMS magnitude of the sum wave. At 90° phase difference it reads 50 V. Kirchhoff's voltage law still holds at every instant for instantaneous values, and holds for phasors as vectors — it does not hold for magnitudes. Most "impossible" AC meter readings are this misconception.

## Summary

Phase is time shift measured as angle; 90° at 60 Hz is 4.17 ms. A phasor is a frozen rotating arrow: length = RMS magnitude, angle = phase. Phasors add as vectors or complex numbers; rectangular form for addition, polar for multiplication and division. Magnitudes alone do not add unless in phase.

**What you can now do:** add two same-frequency sine waves via components; convert between rectangular and polar form; state lead/lag correctly; predict a series voltmeter reading that is less than the sum of individual readings, and explain why.

**Used later in:** Topics 3–7 of this sprint; three-phase power, motor analysis, and control systems (transfer functions are phasor algebra in disguise).

## Calculation exercises

1. At 60 Hz, what time shift corresponds to 90°? To 30°? To 180°?
2. Add phasors 10 ∠ 0° V and 10 ∠ 90° V. Give magnitude and angle.
3. Convert 10 ∠ 30° to rectangular form. Convert 30 + j40 to polar form.
4. A phasor is 5 ∠ -53.1° A. Find its rectangular components. Does it lead or lag the reference?
5. Add (6 + j8) V and (6 - j8) V. What is the phase of the result, and what cancelled?
6. Compute (100 ∠ 53.1°)/(50 ∠ 53.1°) and (100 ∠ 0°)/(50 ∠ 53.1°).
7. Two series voltages: 60 V RMS at 0° and 80 V RMS at 90°. Find total RMS voltage and phase. Compare with the naive sum.
8. Multiply (30 + j40) by j. Give rectangular and polar forms, and state the rotation.

## Solutions

1. T = 16.7 ms. 90° is T/4 ≈ **4.17 ms**. 30° is T/12 ≈ **1.39 ms**. 180° is T/2 ≈ **8.33 ms**.
2. Components (10,0) + (0,10) = (10,10). Magnitude √(200) ≈ **14.1 V**, angle **45°**. Not 20 V: the peaks do not coincide.
3. 10cos 30° ≈ 8.66, 10sin 30° = 5.00: **8.66 + j5.00**. 30+j40: magnitude √(900+1600) = **50**, angle arctan(40/30) ≈ **53.1°**, so **50 ∠ 53.1°**.
4. 5cos(-53.1°) ≈ **3.00 A**, 5sin(-53.1°) ≈ **−4.00 A**, so 3 - j4 A. Negative phase: it **lags** the reference.
5. Sum = **12 + j0 V**, magnitude 12 V at **0°**. The imaginary (90°) components cancelled exactly. This is resonance in miniature (Topic 5).
6. First: magnitudes divide, angles subtract: **2 ∠ 0°**. Second: **2 ∠ -53.1°**. Same magnitude, different phase — division by a reactive impedance shifts current phase.
7. Magnitude √(60²+80²) = **100 V**, angle arctan(80/60) ≈ **53.1°**. Naive sum 140 V overstates by 40%.
8. j(30+j40) = -40 + j30. Magnitude √(1600+900) = 50, angle 180° - 36.9° = **143.1°**. Multiplication by j rotated the phasor **+90°** (53.1° → 143.1°) with unchanged length.

## Essay prompts

1. A student measures 30 V across a resistor and 40 V across an inductor in series, then measures 50 V across both and concludes a meter is broken. Explain, with the arrow picture in words, why all three meters can be correct.
2. Why can phasors of different frequencies not be added into a single phasor? What would the sum wave actually look like over time?
3. Explain lead and lag to a shopkeeper using two people pushing a swing, or another concrete analogy. Where does your analogy break?
