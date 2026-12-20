# Topic 5 — Diodes Under Bias: Rectification and Light

A p–n junction in equilibrium passes no net current, but it is balanced on an exponential knife-edge. Apply a voltage that lowers the barrier — p-side positive, **forward bias** — and the fraction of majority carriers able to cross grows exponentially. Apply the opposite polarity — **reverse bias** — and the barrier rises, majority flow stops, and only a tiny minority-carrier trickle remains. The result is the **diode**: a two-terminal device that conducts readily one way and blocks the other. Rectifiers, voltage references, LEDs, photodiodes, and solar cells are all this one structure, differing in materials, geometry, and which quadrant of the current–voltage curve they exploit.

## The Shockley diode equation

Forward bias V reduces the barrier from V_{bi} to V_{bi} − V. Minority-carrier densities at the depletion edges rise by the factor exp(V/V_T): holes injected into the n-side reach p_n(0) = p_{n0} exp(V/V_T), where p_{n0} = n_i²/N_d is their equilibrium density, and similarly for electrons injected into the p-side. These injected minorities diffuse away from the junction and recombine over a diffusion length, and that diffusion sustains the current. Carrying out the calculation (Shockley, 1949) gives

$$ I = I_S [exp(V/(n V_T)) − 1] $$

where I_S is the **saturation current** and n, the ideality factor, is near 1 for ideal diffusion current and approaches 2 when recombination inside the depletion region dominates, as often happens at low currents in silicon. I_S itself is proportional to n_i² and to junction area, and inversely related to doping: schematically, I_S = eA n_i² [D_p/(L_p N_d) + D_n/(L_n N_a)]. For a small silicon diode, I_S might be 10^{-14} A; for a large power diode, far more. Because n_i² doubles roughly every 5 K, I_S is fiercely temperature-dependent — the root of diode leakage growth and thermal runaway.

The exponential is steep: at 300 K, current grows by a factor of e for every 25.85 mV, and by a decade for every 59.5 mV (with n = 1). There is no sharp threshold; the familiar "0.7 V turn-on" of a silicon diode is simply where the exponential reaches milliampere scale for typical I_S. At fixed current, forward voltage falls with temperature at roughly −2 mV/K for silicon, because I_S growth outruns the V_T increase. That predictable coefficient makes diodes useful as temperature sensors, and dangerous in parallel combinations, where the hotter diode takes more current and gets hotter.

In reverse bias, exp(V/V_T) vanishes and I ≈ −I_S: the current saturates at the rate at which minority carriers are thermally generated within a diffusion length of the junction and swept across. Real reverse leakage exceeds I_S because generation inside the depletion region adds a term growing with W, hence with reverse voltage, and surface leakage adds more. Even so, a good silicon diode leaks nanoamperes or less at room temperature while passing amperes forward — a rectification ratio of 10^{9} or more. Reverse bias ends at breakdown (Topic 4): avalanche multiplication or Zener tunnelling, exploited in reference diodes that hold a nearly constant voltage (commonly 2.4–200 V depending on type) over a wide current range. A 5.6 V Zener, near the crossover where the two mechanisms' temperature coefficients cancel, is a classic stable reference.

Real diodes have series resistance, bending the forward curve at high current, and stored minority charge that must clear before blocking resumes. This **reverse recovery** takes nanoseconds in fast diodes, microseconds in slow rectifiers. Schottky diodes — metal–semiconductor junctions, majority-carrier conduction, almost no stored charge, forward drop about 0.3–0.5 V — are preferred in switching supplies despite higher leakage and lower breakdown voltage.

## Diodes and light: LED, photodiode, solar cell

Run the junction as a light emitter: forward-bias a direct-gap material such as GaAs or GaN, injected electrons and holes recombine radiatively, and each recombination emits a photon of energy near E_g. Wavelength follows λ = hc/E_g, numerically λ(nm) ≈ 1240/E_g(eV). A red LED with E_g ≈ 1.9 eV emits near 653 nm; blue GaN-based devices, E_g ≈ 2.75 eV in the InGaN active region, emit near 451 nm, and white lighting combines blue emission with a phosphor, or mixes colours. LED forward voltage is roughly E_g/e plus resistive drops: about 2 V red, 3 V blue/white. Silicon, indirect-gap, emits almost no light. Modern LEDs convert well over half the electrical power to light in favourable colours.

Run it backwards as a light detector: photons with energy above E_g absorbed near the junction create pairs that the depletion field separates, producing photocurrent proportional to light intensity. A **photodiode** in reverse bias is fast and linear; its responsivity is R = ηeλ/(hc), or R(A/W) ≈ η λ(μm)/1.24, where η is quantum efficiency. At λ = 0.85 μm with η = 0.8, R ≈ 0.55 A/W. Silicon photodiodes cover roughly 400–1100 nm (cut off by E_g = 1.12 eV at 1107 nm); longer wavelengths need germanium or InGaAs.

A **solar cell** is a large-area photodiode operated in the power-generating quadrant: photocurrent I_L flows against the forward diode current, giving I = I_S[exp(V/V_T) − 1] − I_L. Open-circuit voltage, where I = 0, is V_{oc} = V_T ln(I_L/I_S + 1). With I_L = 40 mA/cm² and I_S = 10^{-12} A/cm², V_{oc} = 25.85 mV × ln(4 × 10^{10}) ≈ 0.63 V, typical of silicon cells; the best silicon cells reach about 0.74 V, and the single-junction efficiency limit for a 1.12 eV gap is around 33 percent (the Shockley–Queisser limit), with production cells above 24 percent and laboratory silicon cells near 27 percent. Multi-junction cells stacking several gaps exceed 45 percent under concentrated sunlight by wasting less photon energy as heat.

> **Misconception:** A diode is a one-way valve with a fixed 0.7 V drop, and below 0.7 V nothing happens. The current–voltage relation is a smooth exponential through the origin: at 0.5 V a typical silicon diode already passes microamps, at 0.6 V tens of times more, and the "drop" at any current depends on I_S, area, and temperature. Circuits designed around a fixed 0.7 V fail when current or temperature changes. Equally wrong is that reverse current is exactly zero until breakdown: leakage is small but real, doubles every roughly 8–10 K, and at high temperature or in germanium and Schottky devices it dominates design.

## Worked examples

**Example 1 — Forward current and steepness.** A diode has I_S = 10^{-14} A, n = 1, at 300 K. At V = 0.60 V, I = 10^{-14} exp(0.60/0.02585) = 10^{-14} × exp(23.2) ≈ 10^{-14} × 1.2 × 10^{10} = 1.2 × 10^{-4} A. At V = 0.70 V, exp(27.1) ≈ 5.8 × 10^{11}, so I ≈ 5.8 mA. One hundred millivolts multiplied current by about 48. Conversely, forcing 1 A through this diode ideally needs V = V_T ln(10^{14}) ≈ 0.83 V, before series resistance adds its share.

**Example 2 — LED series resistor.** A red LED, forward voltage 2.0 V at the desired 10 mA, runs from a 5 V supply. The resistor must drop 3.0 V at 10 mA: R = 3.0/0.010 = 300 Ω. Resistor dissipation is I²R = (0.01)² × 300 = 30 mW; LED dissipation is 20 mW, part light, part heat. If the supply rises to 5.5 V, current becomes (5.5 − 2.0)/300 ≈ 11.7 mA — the resistor, not the LED's exponential, sets the operating point, which is why current limiting is mandatory. Connecting the LED directly across 5 V would demand an astronomical current from the exponential and destroy it.

**Example 3 — Solar cell operating point.** A cell has I_L = 3.0 A, I_S = 10^{-10} A, at 300 K. V_{oc} = 0.02585 × ln(3 × 10^{10}) ≈ 0.02585 × 24.1 ≈ 0.62 V. Short-circuit current is essentially I_L = 3.0 A. Maximum power occurs near V ≈ 0.52 V where diode current is still small: I ≈ 3.0 − 10^{-10} exp(0.52/0.02585) = 3.0 − 10^{-10} × 5.0 × 10^{8} ≈ 2.95 A, giving P ≈ 1.53 W. The ratio P_{max}/(V_{oc} I_{sc}) = 1.53/(0.62 × 3.0) ≈ 0.82 is the fill factor, a standard quality measure; series resistance and recombination erode it.

## Exercises

1. A diode with I_S = 10^{-15} A, n = 1, carries 1 mA at 300 K. Find V. What V gives 10 mA? Comment on the difference.
2. At fixed current, a silicon diode's forward voltage falls about 2 mV/K. A diode measuring 0.700 V at 1 mA and 25 °C is used as a thermometer. What voltage indicates 85 °C, and what temperature does 0.650 V indicate?
3. A Zener diode holds 5.6 V while current through it varies from 1 mA to 20 mA, fed from 12 V through a resistor. Choose R so current is 10 mA at nominal load drawing 5 mA, and find resistor dissipation.
4. An LED emits at 470 nm. Find photon energy in eV and estimate minimum forward voltage. A second LED has E_g = 1.42 eV (GaAs); find its wavelength and spectral region.
5. A photodiode has responsivity 0.55 A/W at 850 nm and dark current 2 nA. Illuminated with 10 μW, find photocurrent and the ratio to dark current. What optical power gives photocurrent equal to dark current?
6. A solar cell has V_{oc} = 0.65 V and I_L = 40 mA/cm². Estimate I_S per unit area. If temperature rises and I_S increases a hundredfold at the same illumination, find the new V_{oc} (keep V_T fixed for the estimate).

### Solutions

1. V = V_T ln(I/I_S) = 0.02585 × ln(10^{12}) = 0.02585 × 27.6 ≈ 0.714 V. For 10 mA, ln(10^{13}) = 29.9, V ≈ 0.774 V. A decade of current costs only about 60 mV — the exponential's signature.
2. From 25 to 85 °C is 60 K, so voltage falls 120 mV to 0.580 V. A reading of 0.650 V is 50 mV below the 25 °C value, indicating 25 + 25 = 50 °C. Sensitivity of 2 mV/K is easily measured, which is why diode-connected transistors are standard on-chip temperature sensors.
3. Resistor drops 12 − 5.6 = 6.4 V. Total current through R is Zener current plus load: 10 + 5 = 15 mA. R = 6.4/0.015 ≈ 427 Ω (use 430 Ω standard). Dissipation = 6.4 V × 15 mA ≈ 96 mW. Check extremes: if load disconnects, Zener current becomes 15 mA, within its 20 mA limit; if load doubles to 10 mA, Zener current falls to 5 mA, still regulating.
4. E = 1240/470 ≈ 2.64 eV, so forward voltage must be at least about 2.6 V, in practice near 3 V with resistive and heterojunction drops. GaAs: λ = 1240/1.42 ≈ 873 nm, near-infrared — the classic infrared LED and early laser wavelength.
5. Photocurrent = 0.55 × 10 × 10^{-6} = 5.5 μA, which is 2750 times the 2 nA dark current. Equality when power = 2 × 10^{-9}/0.55 ≈ 3.6 nW. Below that, dark current and its noise swamp the signal unless cooling or modulation is used.
6. I_S = I_L/[exp(V_{oc}/V_T) − 1] ≈ 0.040/exp(25.1) = 0.040/(8.1 × 10^{10}) ≈ 4.9 × 10^{-13} A/cm². With I_S a hundredfold larger, V_{oc} falls by V_T ln 100 ≈ 0.119 V, to about 0.53 V. This is why solar panels lose voltage on hot days even as current rises slightly.

## Essay prompts

1. One equation, I = I_S[exp(V/V_T) − 1] − I_L, describes rectifiers, LEDs, photodiodes, and solar cells. Explain how each application uses a different regime, and what material properties (gap, direct versus indirect, I_S) decide which regime a given junction serves well.
2. The diode exponential is both a gift and a hazard: precise logarithmic behaviour for sensors and references, thermal runaway and current hogging in power circuits. Discuss both faces with quantitative examples and the design measures each demands.
