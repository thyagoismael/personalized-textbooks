# Topic 8 — Rate Equations and Working Devices: Lasers, Amplifiers, Qubits

A laser pointer, a fibre amplifier carrying internet traffic across the Atlantic, an MRI scanner, and a superconducting qubit share one skeleton: populations, transition rates, and a drive. This topic assembles the sprint's pieces — matrix elements, golden-rule rates, Einstein coefficients, selection rules, linewidths — into **rate equations**, the population-level model engineers actually simulate. Amplitudes were the microscopic story; populations and rates are the device story.

## From amplitudes to populations

When phase coherence between levels decays quickly — through collisions, spontaneous emission, or averaging over many atoms — tracking amplitudes is wasteful. Track populations N₁, N₂ and the rates between them. For two levels with pumping, stimulated processes, and spontaneous decay:

$$ dN₂/dt = R_pump N₁ − A₂₁ N₂ − B₂₁ u (N₂ − N₁) $$

with N₁ + N₂ constant. Each term is a process from earlier topics. Steady state sets the derivative to zero. Without pumping, N₂ decays to zero. With pumping but no inversion, the system absorbs. The sign of (N₂ − N₁) decides absorption versus gain, exactly as Topic 3 required.

Rate equations discard phase. That is their strength for incoherent devices (lamps, amplifiers, solar cells) and their limit for coherent ones: Rabi flopping, Ramsey fringes, and qubit gates need amplitudes or the density matrix, which keeps populations and coherences together. Choosing the model that matches the coherence time of the device is an engineering judgement, not a matter of taste.

## Laser threshold: gain equals loss

A laser adds feedback: mirrors return light through the gain medium, and each pass amplifies by stimulated emission while losing a fraction to mirror transmission and absorption. **Threshold** is the pump level where round-trip gain equals round-trip loss. Below threshold the device is a dim fluorescence source. Above it, stimulated emission into the cavity mode grows until saturation — depletion of inversion by the laser field itself — clamps gain back to the loss level. Output power then grows linearly with pump above threshold. This clamping is why lasers are stable: any excess gain raises intensity, which saturates gain back down.

Numbers ground it. A helium-neon laser at 633 nm has small-signal gain near 0.1 percent per centimetre; with a 30 cm tube and mirrors of 99.9 percent reflectivity, round-trip gain barely exceeds loss, so HeNe tubes are long and alignment-sensitive. A semiconductor diode laser has gain near 100 per centimetre in a cavity 300 μm long; threshold currents are milliamps. Same equations, opposite corners of parameter space. Cavity mode spacing, c/(2L), decides how many longitudinal modes oscillate within the gain linewidth of Topic 7; short cavities and narrow gain give single-frequency output for communications and metrology.

## Three and four levels: why inversion is hard

A strict two-level system pumped optically cannot invert: the pump drives absorption and stimulated emission equally, saturating at N₂ = N₁. Real lasers use extra levels. In a **three-level** system (ruby), pumping lifts atoms to a band that decays quickly into a metastable upper laser level; inversion against the ground state requires pumping more than half the atoms up — expensive, hence pulsed ruby. In a **four-level** system (Nd:YAG, most diode and fibre lasers), the lower laser level sits above ground and empties quickly, so small pump power inverts against a nearly empty level. Threshold drops by orders of magnitude. Level-scheme design is applied selection-rule and lifetime engineering: metastable upper level for storage, fast-emptying lower level, strong pump absorption band.

## Amplifiers, solar cells, and detectors in rate language

An erbium-doped fibre amplifier is a four-level system pumped at 980 nm, amplifying 1550 nm signals by stimulated emission, with gain near 30 dB over tens of metres and noise set by spontaneous emission into the signal mode — the A coefficient appearing as an irreducible noise floor. A solar cell inverts the logic: sunlight pumps electrons across the band gap (golden-rule absorption into a continuum), and the device extracts them before recombination (the reverse rate) wastes them; efficiency is a race between extraction and decay rates. A photodetector's responsivity and speed trade through the same rates. One framework, three industries.

Qubits sit at the coherent edge. A superconducting qubit at 5 GHz has spontaneous-emission lifetime now exceeding 100 μs, Rabi frequencies near 10–50 MHz, so thousands of gate operations fit inside one lifetime. Gate design uses Topic 3's pulse areas; error budgets use Topic 5's rates and Topic 7's linewidths. When coherence is lost, the same device degrades gracefully into rate-equation behaviour — which is precisely the failure mode engineers measure as T₁ (population decay) and T₂ (coherence decay).

> **Misconception:** A laser's light is intense because atoms emit more strongly inside it. No. Each atom's A coefficient is unchanged. Intensity comes from stimulated emission copying photons into one mode, feedback recycling them, and saturation stabilizing the result.

## Small-signal gain and saturation intensity

Amplifier design uses two golden-rule-derived quantities. The **small-signal gain coefficient** g₀ is proportional to inversion density and stimulated-emission cross-section, g₀ = σ(N₂ − N₁) with degeneracies folded in. The **saturation intensity** I_sat is the intensity at which stimulated rates rival decay and gain falls to half its small-signal value: g = g₀/(1 + I/I_sat) for a homogeneously broadened line. Erbium fibre amplifiers have I_sat low enough that milliwatt signals saturate them, which is useful — saturation stabilizes output against input fluctuations. High-power industrial lasers choose media and geometries with high I_sat to extract stored energy efficiently. Together g₀ and I_sat, plus cavity loss, predict threshold, output power, and efficiency before any hardware is built; rate equations turn those predictions into time-dependent simulations of pulses and switching.

## Check yourself

Write the two-level rate equation and identify each term. Why can optical pumping not invert a two-level system? What sets laser threshold, and what clamps gain above it? When do rate equations fail and amplitudes become necessary?

## Worked examples

**Example 1 — Steady state without inversion.** Pump rate R = 1.0×10⁶ /s upward, A = 1.0×10⁷ /s downward, no field. Steady state: R N₁ = A N₂, so N₂/N₁ = 0.10. With N₁ + N₂ = N, N₂ ≈ 0.091N. Weak pumping, small excited fraction.

**Example 2 — Threshold gain.** Cavity length L = 0.30 m, mirror reflectivities R₁ = 1.00, R₂ = 0.99, internal loss negligible. Threshold gain coefficient g_th = (1/(2L)) ln(1/(R₁R₂)) = (1/0.60) × ln(1/0.99) ≈ 0.0168 /m, about 0.017 percent per centimetre. Small gains suffice with good mirrors — if the medium can provide them.

**Example 3 — Mode spacing.** L = 0.30 m gives mode spacing c/(2L) = 5.0×10⁸ Hz = 500 MHz. A gain linewidth of 1.5 GHz supports about three longitudinal modes. Shorten L to 0.10 m and spacing becomes 1.5 GHz: single-mode operation within the same gain profile.

## Calculation exercises

1. R_pump = 5.0×10⁶ /s, A = 1.0×10⁷ /s, no stimulated term. Steady-state N₂/N₁ and N₂/N?
2. A four-level laser's lower level empties in 10 ns; upper level lifetime 200 μs. Why does this ratio favour low threshold?
3. Cavity L = 1.0 m, R₁R₂ = 0.98. Threshold gain coefficient per metre and per centimetre?
4. Mode spacing for L = 300 μm semiconductor cavity (use c in vacuum for estimate; note refractive index would reduce it).
5. Gain linewidth 10 GHz, cavity L = 0.15 m. Roughly how many modes oscillate?
6. A qubit: T₁ = 100 μs, gate time 20 ns. How many gates per lifetime? What error scale does T₁ alone suggest per gate?
7. An amplifier gives 30 dB gain. Output power for 1.0 μW input? Express also as a factor.
8. Solar cell: extraction rate 1.0×10⁹ /s, recombination rate 1.0×10⁷ /s. Fraction of carriers extracted?

## Essay prompts

1. Why do four-level lasers have far lower thresholds than three-level lasers? Answer in populations and rates.
2. Rate equations versus amplitudes: when is each the right model? Use a lamp, a laser amplifier, and a qubit gate as cases.
3. Trace one quantity — the A coefficient — through laser threshold, amplifier noise, and qubit T₁. What does its constancy teach about device design?

## Solutions

1. N₂/N₁ = 0.50; N₂/N = 0.33.
2. Lower level stays nearly empty while upper level stores population, so tiny pumping creates inversion.
3. g_th = (1/2.0) ln(1/0.98) ≈ 0.0101 /m ≈ 1.0×10⁻⁴ /cm.
4. c/(2L) = 3.0×10⁸/(6.0×10⁻⁴) = 5.0×10¹¹ Hz = 500 GHz. Wide spacing, often single mode.
5. Spacing c/(2L) = 1.0 GHz; about 10 modes.
6. 100 μs/20 ns = 5000 gates. Decay error per gate of order 20 ns/100 μs = 2×10⁻⁴.
7. 30 dB is a factor 1000; output 1.0 mW.
8. Fraction = 10⁹/(10⁹ + 10⁷) ≈ 0.99. Extraction wins the race.

Essay guidance: (1) Four-level lower state is empty, so inversion needs little pumping; three-level must pump past half the ground-state population. (2) Rates when coherence decays fast; amplitudes or density matrix when phase matters. (3) A is fixed by atom and mode density; design works around it with inversion, cavities, and materials.

## Numbers to remember

HeNe gain: about 0.1 percent per centimetre, threshold barely reached in a long tube. Diode laser gain: near 100 per centimetre, threshold at milliamps. Fibre amplifier gain: about 30 dB, noise figure near 3–5 dB. Silicon solar cells: past 26 percent efficiency against a 33 percent single-junction detailed-balance limit. Qubit T₁: past 100 μs against 20 ns gates, thousands of operations per lifetime. These anchors let you place an unfamiliar device on the map and ask the right next question about its rates.

## Summary

Rate equations turn microscopic transition physics into device models. Populations, pumping, spontaneous and stimulated rates decide absorption versus gain. Laser threshold balances gain against cavity loss; saturation clamps it. Three- and four-level schemes make inversion practical, and the same rates govern amplifiers, solar cells, detectors, and qubit error budgets.

**What you can now do:** model a laser or amplifier at population level, estimate threshold and mode structure, and choose between rate and amplitude descriptions. That completes the sprint's arc from one amplitude integral to working devices. The evaluation now tests the whole chain.
