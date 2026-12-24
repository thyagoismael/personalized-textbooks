# Topic 2 — Cable Sizing II: Voltage Drop

Voltage drop is the second sizing criterion, and for photovoltaic systems it cuts both ways: drop on DC array cables wastes generated energy as heat, while drop on AC export cables appears as voltage rise at the inverter. Limits are typically expressed as a percentage of nominal voltage — of order 1–2 percent per photovoltaic cable section in good practice, within overall installation limits set by standards. Because drop scales with length and current and inversely with cross-section, long low-voltage runs are disproportionately expensive in copper or in lost energy; raising system voltage is often the cheaper cure.

## Drop formulas, DC and AC

For a DC or single-phase AC resistive circuit, loop resistance is R_loop = 2ρL/A for one-way length L, and drop is ΔV = I·R_loop (for AC, include reactance and power factor: ΔV ≈ I(R cos φ + X sin φ) per conductor pair as applicable). For balanced three-phase, line-voltage drop is ΔV_L ≈ √3·I·(R cos φ + X sin φ) with R, X per conductor for the run length. Percentage drop divides by nominal voltage. Energy loss is separate but related: P_loss = I²R_loop, and its annual cost depends on current duration curve, not only peak current. A cable meeting a percentage-drop limit at peak current automatically bounds peak loss fraction, since loss fraction equals drop fraction for resistive circuits at the same current.

## Why low voltage hurts

Percentage drop for given power, length, and conductor scales as 1/V²: current falls as 1/V and the percentage base rises as V. Doubling array string voltage quarters percentage drop for the same cable, or allows a quarter of the copper for the same drop. This is a primary reason photovoltaic strings run at hundreds of volts DC and why battery systems at 12 V are confined to small powers and short runs: a 1 kW load at 12 V draws about 83 A, dropping volts in metres of cable, while at 48 V it draws about 21 A. The same law governs inverter AC connection: three-phase export at 380 V drops roughly a third the percentage of single-phase at 220 V for equal conductor size, as computed in the previous sprint.

## Choosing the limit economically

A drop limit is an economic choice disguised as a rule. Larger cable costs more copper and labour once; losses cost energy every sunny hour for decades. The optimum balances marginal cable cost against present value of marginal loss reduction, and depends on energy value, utilisation, and discount rate. Rules of thumb — about 1 percent for array DC runs, 1–2 percent for AC connection — approximate that optimum for typical values. Where energy is valuable (off-grid, battery round-trip already lossy) tighter limits pay; where runs are short, ampacity or mechanical minimum size governs anyway. Stating the chosen limit and the annual loss estimate beside it turns a rule into a decision that can be revisited when prices change.

## Measurement and verification

Voltage drop can be verified under load by measuring voltage at both ends simultaneously, or inferred from loop resistance measurement with the circuit de-energised by qualified persons using appropriate instruments. Discrepancy between calculated and measured drop locates problems: loose or corroded terminations add localised resistance that both drops voltage and heats — a fire risk concentrated at a point, unlike distributed cable loss. Thermal imaging under load finds such hotspots without contact. For photovoltaic strings, comparing string currents and voltages at the combiner reveals high-resistance connections as underperforming strings. Calculation, measurement, and inspection are complementary; none alone is sufficient.

The working relations are:

$$ ΔV_{DC/1φ} = 2ρLI/A,     ΔV_{3φ,line} ≈ √3\,I(Rcos φ + Xsin φ),     P_{loss} = I^2 R_{loop} $$

with ρ in Ω·mm²/m, L one-way in metres, A in mm². Copper ρ ≈ 0.0175 at 20 °C, about 0.021 hot. Example scale: 30 m one-way, 6 mm², 12 A DC: R_loop = 2 × 0.021 × 30/6 = 0.21 Ω; ΔV = 2.5 V. On a 400 V string that is 0.63 percent and 30 W peak loss; on a 48 V battery circuit the same drop is 5.3 percent — the same cable, a different system verdict, purely through voltage level.

## Quantitative checks and limits

Quantitative work on voltage drop along a cable run should always carry its assumptions in the open. The calculation above assumes hot conductor resistivity and stated power factor. Relaxing that assumption does not make the calculation useless; it tells the reader which correction to add next and roughly how large it is. A second check is dimensional: every term added together must share units, and every percentage must name its base, because 5 percent of rated power, of nominal voltage, and of annual energy are three different quantities. A third check is the energy or charge balance over a stated interval: power multiplied by time is energy, current multiplied by time is charge, and neither can appear from nowhere. When those three checks — assumptions, dimensions, balance — are written beside the headline number, another engineer can reproduce, challenge, or update the result without guessing what was meant.

The numbers in this topic are teaching values, chosen to be representative rather than to describe a specific product. Real equipment spreads around them: manufacturing tolerance, temperature, ageing, and installation conditions each move voltage drop along a cable run by a few percent, and sometimes by much more. Design therefore uses margins, but margins should be placed deliberately — on the quantity that actually fails, in the direction that actually hurts — rather than stacked blindly at every step, which produces systems that are expensive and still fragile in the unexamined direction. A margin stated as a number, with the failure it protects against named, can be reviewed; a margin hidden inside a rounded input cannot. That distinction, between explicit and accidental conservatism, recurs throughout photovoltaic design.

> **Misconception:** Voltage drop is a minor efficiency detail once ampacity is satisfied. On long or low-voltage runs drop governs conductor size, inverter voltage-rise headroom, and annual yield. Ampacity protects insulation; drop protects performance and voltage compliance. Both criteria must be checked and the larger conductor chosen.

## Worked examples

**Example 1 — Array DC run.** A string operates at 380 V, 11 A, with 25 m one-way cable run in 6 mm² copper (ρ_hot 0.021). R_loop = 2 × 0.021 × 25/6 = 0.175 Ω. Drop = 11 × 0.175 ≈ 1.9 V, about 0.51 percent. Peak loss = 11² × 0.175 ≈ 21 W on string power 4180 W, the same fraction.

**Example 2 — Battery cable warning.** A 2 kW inverter draws from a 24 V battery: current about 2000/24 ≈ 83 A before efficiency. With 3 m one-way 35 mm² cables, R_loop = 2 × 0.021 × 3/35 = 0.0036 Ω; drop ≈ 0.30 V, about 1.2 percent, and loss ≈ 25 W. At 48 V, current halves, drop quarters in percentage terms. Battery voltage choice is cable engineering.

**Example 3 — AC export rise.** Inverter exports 7.6 A per phase three-phase at 380 V through 20 m of 4 mm² per phase (R = 0.021 × 20/4 = 0.105 Ω, X neglected). Line drop magnitude ≈ √3 × 7.6 × 0.105 ≈ 1.4 V, about 0.36 percent, appearing as rise at the inverter terminals during export.

## Exercises

1. DC run: 40 m one-way, 4 mm² copper (ρ_hot 0.021), current 10 A, system 360 V. Find drop, percent, and peak loss.
2. Find conductor area needed for drop at most 2.0 V with L = 30 m one-way, I = 16 A, ρ_hot = 0.021 (DC loop).
3. Single-phase AC: 220 V, 25 A, 15 m one-way, 6 mm², unity power factor, X neglected. Find drop and percent.
4. Three-phase: 380 V, 20 A per line, 25 m, 10 mm² per phase, unity power factor. Find line drop and percent.
5. A cable loss at peak current is 60 W; equivalent full-current hours are 1,400 h/year. Estimate annual loss energy and value at R$0.80/kWh.
6. Show numerically: same power and cable, percentage drop at 48 V versus 24 V (state factor and reason).

## Solutions

1. R_loop = 2 × 0.021 × 40/4 = 0.42 Ω. Drop = 10 × 0.42 = 4.2 V, 1.17 percent. Loss = 100 × 0.42 = 42 W.
2. A ≥ 2ρLI/ΔV = 2 × 0.021 × 30 × 16/2.0 = 10.1 mm², so 16 mm² standard size (10 mm² gives drop 2.0 V, too much).
3. R_loop = 2 × 0.021 × 15/6 = 0.105 Ω. Drop = 25 × 0.105 ≈ 2.6 V, about 1.2 percent.
4. R per phase = 0.021 × 25/10 = 0.0525 Ω. ΔV_L ≈ √3 × 20 × 0.0525 ≈ 1.8 V, about 0.48 percent.
5. Energy ≈ 0.060 kW × 1400 h = 84 kWh/year. Value ≈ 84 × 0.80 = R$67 per year.
6. Current halves at double voltage, so absolute drop halves; percentage base doubles, so percentage drop quarters (factor 1/4). Percentage drop scales as 1/V² for fixed power and cable.

## Essay prompts

1. Derive voltage-drop relations for DC, single-phase, and three-phase circuits and explain the 1/V² law with photovoltaic string and battery examples.
2. A drop limit is an economic decision. Develop the marginal-cost argument and state when tighter or looser than 1–2 percent is rational.
