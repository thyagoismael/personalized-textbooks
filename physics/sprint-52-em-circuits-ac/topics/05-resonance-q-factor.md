# 5. Resonance and the Q factor

Turn the tuning knob of an old AM radio. At one setting, a station is loud and clear; a small turn either way and it fades into noise. Inside, a coil and a variable capacitor form a resonant circuit, and you are sliding its resonant frequency across the band, 530 kHz to 1,700 kHz. Resonance is the condition X_L = X_C, where inductive and capacitive effects cancel and the circuit responds maximally (series) or minimally (parallel) to one frequency. The same physics, unwanted, destroys capacitor banks in factories when it lands on a harmonic of the mains. Wanted or not, you must be able to compute it.

## 5.1 Series resonance

From Topic 4, series impedance is Z = R + j(X_L - X_C). **Resonance** occurs when X_L = X_C:

$$ ω_0 L = 1/(ω_0 C) ⇒ ω_0 = 1/√(LC), , f_0 = 1/(2π√(LC)) $$

f_0 is the **resonant frequency**. At f_0: impedance is minimum and purely resistive, Z = R; current is maximum, I = V/R; current is in phase with source voltage; V_L = V_C in magnitude and opposite in phase, cancelling. Below f_0 the circuit is net capacitive (current leads); above, net inductive (current lags). Energy sloshes between magnetic field in the coil and electric field in the capacitor twice per cycle; the source only replaces resistive losses.

Worked example. L = 0.1 H, C = 10 µF. f_0 = 1/(2π√{0.1 × 10⁻⁵}) = 1/(2π × 10⁻³) ≈ 159 Hz. At resonance X_L = ω_0 L = 1000 × 0.1 = 100 Ω and X_C = 1/(1000 × 10⁻⁵) = 100 Ω. Equal, as required. Check units inside the root: H·F = (V·s/A)(A·s/V) = s², so √(LC) is in seconds and 1/√(LC) is rad/s. Correct. Limiting cases: larger L or C lowers f_0; the radio's variable capacitor changes C to move f_0, exactly as the formula says.

Radio numbers. To resonate at 1.00 MHz with L = 200 µH: C = 1/((2π × 10⁶)² × 200 × 10⁻⁶) ≈ 1.27 × 10⁻¹⁰ F = 127 pF. That is why radio tuning capacitors are tens to hundreds of picofarads — tiny plates, air dielectric. The formula predicts the hardware.

## 5.2 Q factor: sharpness and magnification

The **quality factor** Q measures how selective and how low-loss a resonant circuit is. For series RLC:

$$ Q = ω_0 L / R = X_L(at f_0)/R = 1/(ω_0 C R) $$

Q is dimensionless. Three equivalent meanings, all useful:

1. **Voltage magnification:** at resonance, V_L = V_C = Q × V_source. With Q = 50 and a 10 V source, the capacitor sees 500 V. This is the Topic 4 magnification, quantified.
2. **Bandwidth:** the **bandwidth** BW, the frequency width over which current stays above 1/√2 of maximum (the half-power points), is BW = f_0/Q, in hertz.
3. **Energy:** Q = 2π × (energy stored)/(energy lost per cycle). High Q means energy sloshes many cycles before dissipating.

Worked example. L = 0.1 H, C = 10 µF, R = 10 Ω: f_0 ≈ 159 Hz, X_L at f_0 is 100 Ω, Q = 100/10 = 10. Bandwidth = 159/10 ≈ 15.9 Hz. Drive with 22 V at resonance: I = 22/10 = 2.2 A, V_L = V_C = Q × 22 = 220 V. Check directly: V_L = I X_L = 2.2 × 100 = 220 V. Consistent. If R drops to 2 Ω, Q = 50, bandwidth shrinks to 159/50 ≈ 3.18 Hz, and magnification rises to 50. Sharper tuning and higher internal voltages are the same fact.

Typical Q values: mains-frequency power circuits, low (roughly 1–10, deliberately damped); radio LC circuits, 50–200; quartz crystals, 10⁴–10⁶, which is why crystals set clock frequencies. A wristwatch crystal at 32,768 Hz with Q near 10⁵ has bandwidth under 1 Hz. Selectivity is stability.

## 5.3 Parallel resonance and unwanted resonance

In a **parallel** RLC circuit, resonance again occurs at f_0 = 1/(2π√(LC)) (ideal), but impedance is maximum instead of minimum, and line current is minimum while large currents circulate between L and C. This is the "tank circuit" in oscillators and the reason a parallel resonant trap can block one frequency while passing others.

Unwanted resonance is an industrial failure mode. Power-factor correction capacitors (Topic 6) plus the inductance of the supply transformer form a parallel resonant circuit. If f_0 lands near a harmonic produced by drives or rectifiers (5th harmonic of 60 Hz is 300 Hz, 7th is 420 Hz), harmonic currents amplify, capacitors overheat, fuses blow, and voltage distorts. The fix is detuning: add a reactor in series with the capacitor bank to move f_0 below the lowest significant harmonic. You cannot diagnose this without the f_0 formula; with it, it is arithmetic.

Also note the mains-frequency design point from Topic 4: L = 0.1 H resonates at 60 Hz with C ≈ 70.4 µF, X_L ≈ 37.7 Ω. With R = 5 Ω, Q ≈ 7.54. A 220 V source at resonance drives I = 44 A and V_C = 7.54 × 220 ≈ 1,660 V. Numbers like these are why resonant test sets and induction heaters are engineered, not improvised.

> **Misconception:** "At resonance the inductor and capacitor do nothing, since their reactances cancel." They cancel only as seen by the source. Internally, large voltages (series) or currents (parallel) circulate, and components must be rated for them. Cancellation at the terminals is not absence inside the box. The energy stored is real and can be lethal on discharge.

## Summary

Resonance: X_L = X_C, f_0 = 1/(2π√(LC)). Series: minimum impedance R, maximum in-phase current, V_L = V_C = QV. Q = ω_0 L/R sets magnification and bandwidth BW = f_0/Q. Parallel resonance gives maximum impedance. Unwanted resonance with harmonics is a real industrial hazard.

**What you can now do:** compute f_0 from L and C and invert it to find a needed C or L; compute Q, bandwidth, and resonant voltage magnification; explain radio tuning and capacitor-bank harmonic failures with the same formula.

**Used later in:** Topic 7 (filters and selectivity), oscillators, induction heating, wireless power, and power-quality analysis.

## Calculation exercises

1. Find f_0 for L = 0.1 H, C = 10 µF. Find X_L at f_0.
2. What capacitance resonates with L = 200 µH at 1.00 MHz? Give picofarads.
3. Series circuit: L = 0.1 H, C = 10 µF, R = 10 Ω. Find Q and bandwidth.
4. Same circuit, R = 2 Ω, source 10 V at resonance. Find Q, I, V_L, V_C, bandwidth.
5. What capacitance resonates with L = 0.1 H at 60 Hz? With R = 5 Ω, find Q.
6. A resonant circuit has f_0 = 100 kHz and bandwidth 5 kHz. Find Q. If f_0 stays and Q doubles, what is the new bandwidth?
7. Series resonance: source 22 V, R = 10 Ω, Q = 10. Find I and V_C. Verify V_C a second way if X_C = 100 Ω at f_0.
8. A capacitor bank and supply inductance resonate at 300 Hz. Which harmonic of 60 Hz is that, and why is it dangerous? What design change moves the resonance safely?

## Solutions

1. f_0 = 1/(2π√{0.1 × 10⁻⁵}) ≈ **159 Hz**. ω_0 = 1000 rad/s, X_L = 1000 × 0.1 = **100 Ω**.
2. C = 1/((2π × 10⁶)² × 200 × 10⁻⁶) ≈ **127 pF**. Radio-scale capacitance, as expected.
3. Q = X_L/R = 100/10 = **10**. BW = f_0/Q = 159/10 ≈ **15.9 Hz**.
4. Q = 100/2 = **50**. I = 10/2 = **5.0 A**. V_L = V_C = QV = **500 V**. Check: I X_L = 5 × 100 = 500 V. BW = 159/50 ≈ **3.18 Hz**.
5. C = 1/((377)² × 0.1) ≈ **70.4 µF**. X_L = 37.7 Ω, Q = 37.7/5 ≈ **7.54**.
6. Q = f_0/BW = 100/5 = **20**. Doubled Q = 40, BW = 100/40 = **2.5 kHz**. Sharper selection, narrower passband.
7. I = 22/10 = **2.2 A**. V_C = QV = 10 × 22 = **220 V**. Second way: V_C = I X_C = 2.2 × 100 = 220 V. Agrees.
8. 300/60 = **5th harmonic**. Drives and rectifiers inject 5th-harmonic current; parallel resonance amplifies it, overheating capacitors and distorting voltage. Add a series detuning reactor to move f_0 below 300 Hz (typically tuned near 180–210 Hz), away from the harmonic.

## Essay prompts

1. Explain radio tuning to a shopkeeper: what physically changes when the knob turns, and why does one station get loud while neighbors stay quiet? Use Q in words.
2. At series resonance the source sees only R, yet the capacitor voltage can be 50 times the source voltage. Where does the energy for that voltage come from, cycle by cycle? Why does this not violate conservation of energy?
3. A factory installs power-factor correction capacitors and fuses start blowing on the capacitor bank, though fundamental current is within rating. Construct an explanation using resonance and harmonics, and state what you would measure to confirm it.
