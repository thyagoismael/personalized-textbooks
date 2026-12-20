# 8. Inductance, Inductors, and RL Transients

Switch off a circuit containing a coil and you may see a spark at the switch, far more violent than the supply voltage suggests. The coil resists change in its own current: its flux linkage depends on its current, so changing current induces EMF opposing the change. **Inductance** quantifies this electrical inertia. It is the magnetic analogue of mass, and with resistance it sets time constants governing motors, relays, power supplies, and every switching transient that destroys unprotected electronics.

## 8.1 Self-inductance defined

A coil carrying current I creates flux Φ through each of its N turns. Flux linkage NΦ is proportional to I (in linear materials, no saturation):

$$ NΦ = L I $$

**Inductance** L, unit henry: 1 H = 1 Wb/A = 1 V·s/A. Faraday: EMF across inductor

$$ ε = −L dI/dt $$

Sign: EMF opposes change in current. Voltage drop in direction of current, passive sign convention: V = L dI/dt. An inductor resists changes in current, not current itself: steady DC sees only winding resistance. Compare capacitor: resists changes in voltage, Q = CV, I = C dV/dt. The duality is exact and worth memorising.

Long solenoid: B = μ₀nI inside (n turns per metre), flux per turn BA, N = n×length, so

$$ L = μ₀ n² A × length = μ₀ N² A / length $$

Inductance grows as N²: doubling turns quadruples L, because each turn both creates flux and links it. Iron core multiplies L by relative permeability μ_r (hundreds to thousands) until saturation. Mutual inductance M between two coils, flux in one per current in other, underlies transformers (topic 7): ε₂ = −M dI₁/dt.

**Worked check.** Solenoid N = 1000, length 0.20 m, A = 2.0 × 10⁻⁴ m², air core. L = 4π × 10⁻⁷ × 10⁶ × 2.0 × 10⁻⁴/0.20 = 1.26 × 10⁻³ H = 1.26 mH. With iron μ_r = 500: L ≈ 0.63 H, until saturation. Typical values: air coils microhenries to millihenries; iron-core chokes henries.

## 8.2 Energy stored in inductor

Power delivered to inductor: P = V I = L I dI/dt. Integrate current 0 to I:

$$ U = (1/2) L I² $$

stored in magnetic field, energy density u = B²/(2μ₀) in air (compare electric ε₀E²/2). This energy returns when current falls; it is not dissipated. A 0.50 H inductor at 2.0 A stores 1.0 J — enough for a nasty spark, a relay contact weld, or, harnessed, the ignition spark in a petrol engine, where interrupting primary current collapses flux and induces tens of kilovolts in secondary. Flyback diodes across relay coils give this energy a safe circulating path; omitting one kills transistor drivers. Practical rule: never open-circuit an energised inductor without a planned path for its current.

Voltage spike estimate: ε = L ΔI/Δt. Interrupt 1.0 A in 1.0 H in 1.0 ms: ε = 1000 V. In 10 μs: 100 kV, limited in practice by arcing and stray capacitance. Speed of interruption, not supply voltage, sets spike size — Faraday again, dΦ/dt.

## 8.3 RL circuit: current growth

Battery ε₀, resistor R, inductor L in series, switch closed at t = 0, I(0) = 0. Kirchhoff: ε₀ = IR + L dI/dt. Solution:

$$ I(t) = (ε₀/R)(1 − e^(−t/τ)),   τ = L/R $$

Time constant τ: current reaches 63% of final ε₀/R in one τ, 95% in 3τ, 99.3% in 5τ. Initially inductor acts open (current cannot jump; all voltage across L). Finally acts short (steady, all voltage across R). Energy audit at completion: battery supplied ε₀ × charge passed; half of (ε₀/R)²L... precisely, stored (1/2)L I_final², and equal amount dissipated in R during growth if starting from zero — a known result, check by integrating I²R.

## 8.4 RL decay

Remove battery, let inductor discharge through R (switch to short through resistor): L dI/dt + IR = 0,

$$ I(t) = I₀ e^(−t/τ),   τ = L/R $$

Stored energy (1/2)L I₀² dissipates in R. Small R gives long decay and low voltage; large R gives fast decay and high voltage spike V = I₀R initially. Design trade-off in every relay driver and snubber.

**Worked check.** L = 0.50 H, R = 10 Ω, ε₀ = 12 V. τ = 0.050 s. Final current 1.2 A. At t = τ: I = 1.2 × 0.632 = 0.76 A. Stored energy final: 0.5 × 0.50 × 1.44 = 0.36 J. If switched to discharge through 10 Ω, initial voltage across R = 12 V, decaying with same τ. If instead forced to stop in 1.0 ms by opening switch, spike order L ΔI/Δt = 0.50 × 1.2/0.001 = 600 V.

> **Misconception:** "Inductors block AC and pass DC, capacitors do the opposite, end of story." Half-truth. Inductor opposition to AC is reactance X_L = ωL (later sprint), growing with frequency, zero for steady DC. But transients are the point here: an inductor's defining behaviour is opposing current *change*, storing energy in field, and returning it. A DC circuit with switching is full of inductance effects.

## 8.5 Inductors in series and parallel

Series (no mutual coupling): L_total = L₁ + L₂, like resistors. Parallel: 1/L_total = 1/L₁ + 1/L₂. Opposite of capacitors. With mutual coupling, sign depends on winding sense; transformer is the extreme coupled case. Real inductors have winding resistance, core loss, saturation current rating, and self-capacitance limiting high-frequency use. Datasheet limits are physics, not bureaucracy: exceed saturation current and L collapses, current spikes, protection trips or parts fail.

## Exercises

### Calculation

1. Solenoid N = 500, length 0.10 m, A = 1.0 × 10⁻⁴ m², air core. L? With μ_r = 200 core?
2. Inductor L = 2.0 H, current rising at 3.0 A/s. EMF magnitude? If current is 4.0 A, stored energy?
3. RL growth: ε₀ = 24 V, R = 8.0 Ω, L = 0.40 H. τ, final current, current at t = 0.050 s, voltage across L at t = 0 and at final steady state?
4. RL decay: I₀ = 2.0 A, L = 0.30 H, R = 6.0 Ω. τ, current at t = τ and 3τ, initial resistor voltage, total heat?
5. Interrupt 0.50 A in L = 0.20 H in 20 μs. Spike EMF estimate? Stored energy? Where does it go if arc forms?
6. Two inductors 0.10 H and 0.30 H: series total, parallel total (uncoupled).
7. Energy density in B = 1.0 T air gap: u = B²/(2μ₀). Volume 1.0 litre (10⁻³ m³) stores how much? Compare capacitor energy density at E = 3 × 10⁶ V/m (air breakdown): ε₀E²/2.
8. Relay coil L = 0.80 H, R_coil = 40 Ω, supply 12 V. Steady current, stored energy, τ for decay through coil resistance alone, initial voltage if flyback diode clamps to about 0.7 V beyond supply (qualitative: diode path current initial value?).

### Solutions

1. L = μ₀N²A/length = 4π × 10⁻⁷ × 250000 × 1.0 × 10⁻⁴/0.10 = 3.14 × 10⁻⁴ H = 0.314 mH. With core: × 200 = 62.8 mH.
2. |ε| = L dI/dt = 6.0 V. U = 0.5 × 2.0 × 16 = 16 J.
3. τ = 0.40/8.0 = 0.050 s. Final I = 3.0 A. At t = τ: 3.0 × 0.632 = 1.90 A. V_L at t = 0: full 24 V (I = 0, no resistor drop). Final: 0 V.
4. τ = 0.30/6.0 = 0.050 s. I(τ) = 2.0/e = 0.736 A. I(3τ) = 2.0 e⁻³ = 0.0996 A. Initial V_R = 12 V. Heat = stored = 0.5 × 0.30 × 4.0 = 0.60 J.
5. ε = LΔI/Δt = 0.20 × 0.50/(2.0 × 10⁻⁵) = 5000 V. U = 0.5 × 0.20 × 0.25 = 0.025 J, dissipated in arc heat, light, contact erosion.
6. Series: 0.40 H. Parallel: (0.10 × 0.30)/(0.40) = 0.075 H.
7. u_B = 1/(2 × 4π × 10⁻⁷) = 3.98 × 10⁵ J/m³. In 10⁻³ m³: 398 J. Electric: 0.5 × 8.85 × 10⁻¹² × 9 × 10¹² = 39.8 J/m³. Magnetic storage density in air at 1 T is about 10⁴ times electric at breakdown — why pulsed magnets store serious energy and demand respect.
8. Steady I = 12/40 = 0.30 A. U = 0.5 × 0.80 × 0.090 = 0.036 J. τ = L/R = 0.020 s through coil resistance. Diode initially carries full 0.30 A, decaying; clamp keeps transistor voltage near supply + 0.7 V instead of hundreds of volts.

### Essay prompts

1. Inductance is electrical inertia. Develop the analogy with mass: force/voltage, velocity/current, kinetic/stored energy, friction/resistance. Where does the analogy fail?
2. Explain ignition-coil spark and relay flyback diode as the same physics with opposite intent. Why does interrupting current produce high voltage but interrupting voltage (capacitor) produce high current?
3. A designer wants faster relay release and adds a resistor in series with flyback diode. Analyse trade-off: decay time, peak voltage, energy destination. Give numbers for exercise 8 with added 40 Ω.

## Summary

NΦ = LI, ε = −L dI/dt, U = (1/2)LI², u = B²/(2μ₀). Solenoid L = μ₀N²A/length. RL growth and decay are exponentials with τ = L/R; inductor current cannot jump. Interrupting inductor current makes voltage spikes ∝ rate; provide a path.

**What you can now do:** compute L, stored energy, spikes, RL transients and time constants, and design basic flyback protection reasoning.

**Forward:** em-maxwell-equations unifies induction with displacement current; AC circuits add reactance X_L = ωL and resonance.
