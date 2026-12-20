# Topic 4 — The p–n Junction in Equilibrium

Dope adjacent regions of one crystal p-type and n-type, and something remarkable happens at the boundary with no battery attached. Electrons diffuse from n-side to p-side, holes the opposite way; each departing carrier leaves a fixed ion behind. The separated fixed charge creates a field pushing carriers back, until diffusion and drift balance, leaving a region emptied of mobile carriers — the **depletion region** — across which a permanent potential step, the **built-in potential**, is maintained. This is the p–n junction, ancestor of nearly every semiconductor device.

## Built-in potential

In equilibrium the Fermi level must be constant throughout the crystal; otherwise carriers would flow to equalize it. Far from the junction on the n-side, E_F lies near the conduction band; far on the p-side, near the valence band. For both to hold with one flat E_F, the band edges must bend across the junction by an amount eV_{bi}, where V_{bi} is the built-in potential. From the Fermi-level positions on the two sides (Topic 2),

$$ V_{bi} = V_T ln(N_a N_d/n_i²) $$

with V_T = kT/e = 25.85 mV at 300 K. For N_a = N_d = 10^{16} cm^{-3} in silicon, N_a N_d/n_i² = 10^{32}/10^{20} = 10^{12}, so V_{bi} = 25.85 mV × ln(10^{12}) = 25.85 × 27.6 ≈ 0.71 V. Heavier doping raises V_{bi} only logarithmically: N_a = N_d = 10^{18} cm^{-3} gives ln(10^{16}) = 36.8, so V_{bi} ≈ 0.95 V, approaching but never exceeding E_g/e = 1.12 V for non-degenerate doping. Lighter doping, 10^{14} cm^{-3} each side, gives V_{bi} ≈ 0.48 V. The built-in potential is thus a substantial fraction of a volt, set by doping, present with no external supply — yet it cannot drive a current through an external circuit, because contact potentials at the terminals exactly cancel it in equilibrium. It is a barrier, not a battery.

The barrier rations carrier flow: n-side electrons face a hill eV_{bi}, and only a fraction exp(−eV_{bi}/kT) ≈ 10^{-12} in the example can cross by diffusion, exactly balanced by minority electrons drifting down from the p-side. Equilibrium is dynamic cancellation. Applied voltage (Topic 5) tilts the balance, and because crossing is exponential in barrier height, small voltage changes produce enormous current changes. Rectification is implicit already.

## Depletion width and field

Within the depletion region, mobile carriers are negligible and the charge density is just the fixed ions: +eN_d on the n-side portion, −eN_a on the p-side portion. Poisson's equation, dE/dx = ρ/ε_s, with ε_s = 11.7 ε_0 ≈ 1.04 × 10^{-12} F/cm for silicon, then gives a triangular electric field, zero at the depletion edges and maximum at the junction, and a parabolic potential. Solving for an abrupt junction (doping stepping suddenly from N_a to N_d) gives the total depletion width

$$ W = √[(2ε_s/e)(1/N_a + 1/N_d) V_{bi}] $$

in equilibrium. For N_a = N_d = 10^{16} cm^{-3} and V_{bi} = 0.71 V: 2ε_s/e = 2 × 1.04 × 10^{-12}/1.602 × 10^{-19} ≈ 1.30 × 10^{7} in units of V·cm; (1/N_a + 1/N_d) = 2 × 10^{-16} cm³; product with V_{bi} gives 1.30 × 10^{7} × 2 × 10^{-16} × 0.71 ≈ 1.85 × 10^{-9} cm²; the square root is 4.3 × 10^{-5} cm, so W ≈ 0.43 μm, split equally between the sides. The peak field is E_{max} = 2V_{bi}/W ≈ 2 × 0.71/4.3 × 10^{-5} ≈ 3.3 × 10^{4} V/cm — a strong field by laboratory standards, generated spontaneously inside the crystal.

Charge neutrality of the depletion region requires N_a x_p = N_d x_n, where x_p and x_n are the depletion depths on each side: the exposed charge per unit area must balance. The depletion region therefore extends mainly into the more lightly doped side. In a one-sided junction with N_a = 10^{17} and N_d = 10^{15} cm^{-3}, V_{bi} is again about 0.71 V (the product N_a N_d is unchanged), but W ≈ 0.97 μm and about 99 percent of it lies on the n-side. One-sided junctions are the norm in practice: one side is doped heavily to make a good contact and injector, the other lightly to support voltage and set the depletion width. Under an applied reverse voltage V_R, V_{bi} in the formula is replaced by V_{bi} + V_R, so W grows as the square root of total junction voltage; under forward bias it shrinks. This voltage-dependent width has two big consequences, capacitance and breakdown, below.

The **depletion approximation** — abrupt edges, no mobile charge inside — is an idealization; real densities fall off over a Debye length L_D = √(ε_s V_T/(eN)), about 0.04 μm at N = 10^{16} cm^{-3}. For most estimates it is excellent.

## Junction capacitance and breakdown

A depletion region is a layer of insulating, charge-free material between two conducting neutral regions: a capacitor. Its capacitance per unit area is that of a parallel-plate capacitor of spacing W,

$$ C/A = ε_s/W $$

For W = 0.43 μm, C/A = 1.04 × 10^{-12}/4.3 × 10^{-5} ≈ 2.4 × 10^{-8} F/cm², or 0.24 fF/μm². Because W depends on voltage, so does C: reverse bias widens W and lowers capacitance. This **varactor** effect is exploited deliberately in voltage-tuned oscillators and phase shifters, where a reverse-biased diode serves as an electronically adjustable capacitor. In switching circuits the same capacitance is a parasitic that must be charged and discharged, costing time and energy; small junction area and light doping (wide W) reduce it.

Raise the reverse voltage enough and the peak field becomes so large that carriers crossing the depletion region gain enough energy between collisions to create new electron–hole pairs by impact ionization. Each new carrier can ionize further: an avalanche. Current then grows explosively at the **breakdown voltage**, which for silicon ranges from a few volts (heavy doping, narrow W, high field at low voltage) to over a thousand volts (light doping, wide W). A useful estimate: breakdown occurs when E_{max} reaches roughly 3 × 10^{5} V/cm in silicon. With N_d = 10^{15} cm^{-3} on the light side, W at breakdown is about ε_s E_{max}/(eN_d) ≈ (1.04 × 10^{-12})(3 × 10^{5})/[(1.602 × 10^{-19})(10^{15})] ≈ 1.9 × 10^{-3} cm = 19 μm, and the corresponding voltage is roughly E_{max}W/2 ≈ 290 V. Devices are designed so breakdown occurs uniformly in the bulk, not at edges where field crowding causes destructive failure. With current limited, avalanche and the Zener effect (tunnelling across a narrow depletion region, dominant below about 5 V) power voltage-reference diodes.

> **Misconception:** The depletion region is empty of everything, and the built-in potential is a voltage you could measure with a voltmeter across an unbiased diode. The region is depleted of mobile carriers but full of fixed ionized dopants — that fixed charge is what supports the field. And a voltmeter reads zero: metal–semiconductor contact potentials at the two terminals sum with V_{bi} to zero around the loop, as thermodynamics requires; otherwise a junction at uniform temperature would be a perpetual-motion source. V_{bi} is an internal electrostatic step, revealed by capacitance measurements and by how current responds to applied bias, not a terminal voltage.

## Worked examples

**Example 1 — Built-in potential versus doping.** Silicon junction, N_a = 10^{17} cm^{-3}, N_d = 10^{16} cm^{-3}. Then N_a N_d/n_i² = 10^{33}/10^{20} = 10^{13}, ln = 29.9, V_{bi} = 25.85 mV × 29.9 ≈ 0.77 V. Doubling both dopings adds V_T ln 4 ≈ 36 mV. The logarithm is unforgiving: large doping changes buy small voltage changes, which is why silicon junction voltages cluster in the 0.6–0.9 V range.

**Example 2 — Depletion width under reverse bias.** The symmetric 10^{16} cm^{-3} junction above has W = 0.43 μm at zero bias. Apply 10 V reverse: total junction voltage 10.71 V, so W scales by √(10.71/0.71) = √15.1 ≈ 3.9, giving W ≈ 1.67 μm. Capacitance per area falls by the same factor, from 0.24 to about 0.062 fF/μm². A varactor designer uses exactly this roughly 4:1 capacitance swing; a circuit designer sees a parasitic that is worst at low bias.

**Example 3 — One-sided junction field.** N_a = 10^{19} cm^{-3}, N_d = 10^{14} cm^{-3}. V_{bi} = V_T ln(10^{33}/10^{20}) ≈ 0.77 V. W ≈ √[(2ε_s/e)(1/N_d)V_{bi}] = √[1.30 × 10^{7} × 10^{-14} × 0.77] = √(1.0 × 10^{-7}) ≈ 3.2 × 10^{-4} cm = 3.2 μm, essentially all on the n-side. Peak field E_{max} ≈ 2V_{bi}/W ≈ 4.8 × 10^{3} V/cm, far below breakdown; this junction could support hundreds of volts in reverse before avalanching, which is why power diodes use thick, lightly doped drift regions.

## Exercises

1. Compute V_{bi} for a silicon junction with N_a = N_d = 10^{15} cm^{-3}, and with N_a = N_d = 10^{17} cm^{-3}, at 300 K.
2. For N_a = 10^{16}, N_d = 10^{15} cm^{-3}, find W at zero bias and the depths x_p and x_n on each side. (First find V_{bi}.)
3. A junction has W = 0.20 μm at zero bias. Estimate its capacitance for area 100 μm². What happens to the capacitance under 5 V reverse bias if V_{bi} = 0.8 V?
4. Estimate the Debye length in silicon doped at 10^{15} cm^{-3} and at 10^{17} cm^{-3}. Compare with typical depletion widths and comment on the depletion approximation.
5. A one-sided junction with light-side doping 10^{16} cm^{-3} breaks down when E_{max} ≈ 3 × 10^{5} V/cm. Estimate W and the breakdown voltage, neglecting V_{bi}.
6. Germanium has n_i = 2.4 × 10^{13} cm^{-3}. Compute V_{bi} for N_a = N_d = 10^{16} cm^{-3} and compare with silicon. What does this imply for germanium diode forward voltage and leakage?

### Solutions

1. For 10^{15}: ratio 10^{30}/10^{20} = 10^{10}, ln = 23.0, V_{bi} ≈ 0.60 V. For 10^{17}: ratio 10^{14}, ln = 32.2, V_{bi} ≈ 0.83 V. A hundredfold doping increase on both sides raised V_{bi} by only 0.24 V.
2. V_{bi} = V_T ln(10^{31}/10^{20}) = 25.85 mV × ln(10^{11}) ≈ 25.85 × 25.3 ≈ 0.65 V. W = √[1.30 × 10^{7} × (10^{-16} + 10^{-15}) × 0.65] = √[1.30 × 10^{7} × 1.1 × 10^{-15} × 0.65] = √(9.3 × 10^{-9}) ≈ 9.6 × 10^{-5} cm = 0.96 μm. Charge balance: x_n/x_p = N_a/N_d = 10, so x_n ≈ 0.87 μm and x_p ≈ 0.087 μm. Depletion lives mainly in the light side.
3. C/A = ε_s/W = 1.04 × 10^{-12}/2.0 × 10^{-5} = 5.2 × 10^{-8} F/cm². Area 100 μm² = 10^{-6} cm², so C ≈ 5.2 × 10^{-14} F = 52 fF. Under reverse bias W grows by √[(0.8 + 5)/0.8] = √7.25 ≈ 2.7, so C falls to about 19 fF.
4. L_D = √(ε_s V_T/(eN)). At N = 10^{15}: numerator ε_s V_T = 1.04 × 10^{-12} × 0.02585 ≈ 2.7 × 10^{-14}; divide by eN = 1.6 × 10^{-4}: 1.7 × 10^{-10} cm²; square root ≈ 1.3 × 10^{-5} cm = 0.13 μm. At 10^{17} cm^{-3}, L_D is ten times smaller, 0.013 μm. Depletion widths are typically several times L_D, so edges are reasonably sharp but not mathematical steps, especially for light doping.
5. W = ε_s E_{max}/(eN) = (1.04 × 10^{-12})(3 × 10^{5})/[(1.602 × 10^{-19})(10^{16})] ≈ 1.95 × 10^{-4} cm ≈ 1.9 μm. Voltage ≈ E_{max}W/2 ≈ (3 × 10^{5})(1.95 × 10^{-4})/2 ≈ 29 V. This matches the familiar scale: silicon junctions doped near 10^{16} cm^{-3} break down at a few tens of volts.
6. Ratio = 10^{32}/(2.4 × 10^{13})² = 10^{32}/5.76 × 10^{26} ≈ 1.7 × 10^{5}; ln ≈ 12.1; V_{bi} ≈ 0.31 V, versus 0.71 V for silicon at the same doping. Germanium diodes turn on near 0.2–0.3 V and leak far more, because the barrier is lower and n_i is over a thousand times larger. Lower forward drop is occasionally useful; the leakage and temperature sensitivity are why silicon displaced germanium.

## Essay prompts

1. The built-in potential is real, substantial, and yet cannot power anything. Explain the equilibrium junction from Fermi-level alignment and drift–diffusion balance, and resolve the apparent paradox with contact potentials and thermodynamics.
2. Depletion width is a design variable linking capacitance, breakdown voltage, and speed. Discuss how doping choice trades these against each other in a varactor, a power rectifier, and a high-speed switching diode.
