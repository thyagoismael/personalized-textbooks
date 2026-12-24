# Topic 1 — Transformer Operation and Turns Ratio

A transformer transfers alternating-current power between two circuits without a conductive connection between them. It does not create energy, it does not work on steady direct current, and it does not change frequency. What it changes is the trade-off between voltage and current: step the voltage up and the current for the same power falls in proportion, which is why electricity is transmitted at high voltage and used at low voltage. A rooftop photovoltaic inverter normally connects through the utility's distribution transformer in reverse, exporting power from the low-voltage side toward the medium-voltage network, so the same device must be understood in both directions.

## Magnetic coupling and Faraday's law

Two windings share a ferromagnetic core. Alternating current in the primary winding produces alternating magnetic flux in the core, and that changing flux induces an electromotive force in every turn it links, primary and secondary alike. Faraday's law gives the induced voltage per turn as the rate of change of flux. For sinusoidal flux of peak value Φ_max at frequency f, the rms voltage induced in a winding of N turns is proportional to f, N, and Φ_max. Because both windings link essentially the same flux, the voltage per turn is the same for both, and the ratio of terminal voltages (at no load) equals the ratio of turns. The core material matters because it guides flux with low reluctance: relative permeability of electrical steel is thousands, so a modest magnetising current sustains the flux. The price is that the core saturates; beyond a flux density of roughly 1.5–2.0 T in silicon steel, permeability collapses, magnetising current spikes, and waveform distortion and heating follow.

## Turns ratio, current ratio, impedance reflection

With turns ratio a = N_1/N_2, ideal voltages obey V_1/V_2 = a and ideal currents obey I_1/I_2 = 1/a, so that V_1 I_1 = V_2 I_2: apparent power is conserved by the ideal device. A load impedance Z_2 on the secondary appears at the primary as a²Z_2. This reflection rule explains much practical behaviour: a short circuit on the low-voltage side is a heavy but finite load on the medium-voltage side, limited by winding impedance, and a small resistance in a low-voltage circuit can dominate losses. Ratings are given in volt-amperes (VA) or kilovolt-amperes (kVA), not watts, because heating depends on current and core loss depends on voltage, neither of which cares about load power factor. A 75 kVA distribution transformer supplying a load at power factor 0.8 delivers at most 60 kW of real power at rated current.

## Magnetising current and the no-load condition

Even with the secondary open, a transformer draws current: the magnetising component that sustains core flux, plus a smaller in-phase component supplying core loss. Typical no-load current is of order 0.5–2 percent of rated current for distribution units, and no-load (iron) loss is present whenever the unit is energised, day and night, whether or not any load or photovoltaic generation is connected. This constancy matters for energy accounting: a transformer with 200 W of iron loss consumes about 1.75 MWh per year simply by being connected (0.2 kW × 8760 h). Under load, the primary current is the phasor sum of the magnetising current and the reflected load current; the load component is what balances secondary ampere-turns, keeping core flux nearly constant from no load to full load. That near-constancy of flux is why core loss is nearly load-independent while copper loss grows with current squared.

## Why direct current fails, and inrush

Steady direct current produces steady flux, hence no induced secondary voltage, and the primary becomes merely its winding resistance across the supply: current is limited only by that small resistance, with rapid heating. Switch-on is the opposite transient. Depending on the point on the voltage wave and any residual flux, core flux can demand roughly twice its normal peak in the first half-cycle, driving the core into saturation and drawing inrush current of perhaps 5–15 times rated current for a few cycles, decaying over tens to hundreds of milliseconds. Protection must ride through inrush yet still clear faults, which is one reason fuse and breaker selection for transformers is a specialist task. Photovoltaic inverters, being current-limited electronic sources, behave very differently from transformers under fault and energisation conditions, a contrast that returns in the fault-level topic.

The governing relations, for the ideal transformer and its sinusoidal core, are:

$$ V_1/V_2 = N_1/N_2 = a,     I_1/I_2 = 1/a,     Z_1 = a^2 Z_2 $$

$$ E_{rms} = 4.44\, f\, N\, Φ_{max} = 4.44\, f\, N\, B_{max}\, A_{core} $$

The factor 4.44 is 2π/√2. It ties design together: at 60 Hz, doubling frequency would halve the core area or turns needed for the same voltage and flux density, which is why aircraft and some power-electronic transformers run at hundreds of hertz to kilohertz and are far smaller per kilovolt-ampere. Conversely, a transformer designed for 60 Hz operated at lower voltage-frequency ratio is safe from saturation but under-used, while raising V/f above design drives flux density up proportionally toward saturation. Voltage and frequency must therefore be considered together, never voltage alone.

## Quantitative checks and limits

A useful habit with turns ratio and core flux is to test the limiting cases before trusting a detailed model. When turns ratio and core flux tends toward zero, the result should approach no power transfer and only magnetising current; when it becomes large, saturation and winding heating should dominate. If a spreadsheet or datasheet calculation violates either limit, the error is in the model, the units, or the sign convention, not in the physics. Sensitivity matters just as much: a 10 percent change in the dominant input usually moves the answer by about 10 percent when the relation is linear, by about 21 percent when it is quadratic (1.1 squared is 1.21), and by only about 5 percent when a square root is involved. Naming which case applies prevents both false precision and false alarm. Finally, compare the result with a familiar scale: a 75 kVA pole transformer serving a street of houses. An answer that is orders of magnitude away from that scale deserves a unit audit — watts against kilowatts, amperes against milliamperes, metres against millimetres — before it deserves a design change.

> **Misconception:** A transformer steps up voltage, so it must step up power. It does not: ideal apparent power out equals apparent power in, and a real transformer delivers slightly less because of losses. Raising voltage lowers the current available at that voltage in the same ratio. A related error is that transformers work on any supply; steady DC produces no secondary voltage and can destroy the primary winding by overheating.

## Worked examples

**Example 1 — Turns and currents.** A single-phase transformer steps 13,800 V down to 220 V and supplies a 10 kVA load. The turns ratio is a = 13,800/220 ≈ 62.7. Secondary current at full 10 kVA is 10,000/220 ≈ 45.5 A. Primary load current is 10,000/13,800 ≈ 0.72 A, smaller by the same ratio 62.7 (check: 45.5/0.72 ≈ 62.7). The medium-voltage conductors can therefore be far thinner for the same power, though insulation and clearance requirements grow.

**Example 2 — Reflected impedance.** A 220 V load draws 2,200 W resistively, so its resistance is V²/P = 220²/2200 = 22 Ω. Referred through a 13,800/220 transformer (a ≈ 62.7), it appears on the primary as a²R ≈ 0.09 MΩ. Primary current is then 13,800 V divided by that resistance, about 159 mA, matching P/V = 2200/13,800 ≈ 159 mA. The two routes agree, as they must.

**Example 3 — Flux density check.** A 60 Hz winding of 200 turns on a core of cross-section 20 cm² (0.0020 m²) is rated 220 V. From E = 4.44 f N B A, B = 220/(4.44 × 60 × 200 × 0.0020) ≈ 2.06 T, a plausible design value below saturation. Raising the applied voltage 20 percent at the same frequency would demand about 2.48 T, into the saturation knee, with sharply rising magnetising current.

## Exercises

1. A transformer steps 7,620 V to 127 V. Find the turns ratio and the primary current when the secondary supplies 5.0 kVA.
2. A 220/12 V bench transformer (low voltage secondary) supplies a 24 W resistive load at 12 V. Find secondary and primary currents, neglecting losses.
3. A winding of 500 turns at 60 Hz links a core of area 15 cm² with B_max = 1.2 T. Find the induced rms voltage.
4. A load of 10 Ω on the secondary of a transformer with a = 20 is reflected to the primary. Find the reflected resistance and the primary current at 4,400 V primary voltage.
5. A transformer has iron loss 150 W and is energised continuously. Find the annual energy consumed by iron loss alone, in kWh.
6. A 50 kVA transformer supplies a load at power factor 0.85. Find the maximum real power at rated apparent power, and the current at 380 V three-phase (use S = √3 V_L I_L).

## Solutions

1. a = 7620/127 = 60. Primary current = 5000/7620 ≈ 0.66 A. (Secondary current is 5000/127 ≈ 39.4 A, sixty times larger.)
2. Secondary current = 24/12 = 2.0 A. Primary current ≈ 24/220 ≈ 109 mA, neglecting magnetising current and losses.
3. E = 4.44 × 60 × 500 × 1.2 × 0.0015 ≈ 240 V.
4. Reflected resistance = a² × 10 = 4000 Ω. Primary current = 4400/4000 = 1.10 A. Check by power: secondary voltage 220 V across 10 Ω dissipates 4840.0 W; primary 4400 × 1.1 = 4840 W.
5. 0.150 kW × 8760 h = 1314 kWh per year.
6. P_max = 50 × 0.85 = 42.5 kW. Line current = 50,000/(√3 × 380) ≈ 76.0 A.

## Essay prompts

1. Explain, from Faraday's law, why transformer voltage ratio equals turns ratio, why flux stays nearly constant under load, and why steady DC and switch-on inrush are both hazardous. Include numbers for a distribution transformer.
2. Transformers are rated in kVA rather than kW. Develop the physical reasons, and discuss what this implies for a photovoltaic system exporting at unity and at non-unity power factor through a shared distribution transformer.
