# Topic 3 — Distribution Voltage Levels

Electricity networks are a hierarchy of voltage levels, each step down trading voltage for current. Generation and transmission use tens to hundreds of kilovolts; distribution in Brazil commonly uses medium voltage of order 13.8 kV (other values exist regionally) and low voltage of 127/220 V single-phase or 220/380 V three-phase, depending on region and utility. A rooftop photovoltaic system connects at low voltage, behind a meter, on the secondary of a distribution transformer shared with neighbours. Knowing which level a quantity belongs to — and converting correctly between single-phase and three-phase, line and phase values — prevents most sizing errors.

## Why voltage is raised for transport

For a given power, current is inversely proportional to voltage (single-phase P = V I cos φ; three-phase P = √3 V_L I_L cos φ). Conductor loss is I²R, so raising voltage tenfold cuts current tenfold and loss a hundredfold for the same conductor, or allows far thinner conductors for the same loss. The costs of high voltage are insulation, clearance, switchgear, and safety exclusion, which is why voltage is stepped down progressively near loads. Numbers make the point: delivering 100 kW at 220 V single-phase needs about 455 A at unity power factor; at 13.8 kV three-phase it needs about 4.2 A per line. No practical low-voltage cable run carries the first figure over distance; the second is trivial for medium-voltage conductors. The hierarchy is an economic optimum between copper loss and insulation cost, repeated at each level.

## Low-voltage systems in Brazil, generically

Two low-voltage patterns are common in Brazil: 127/220 V (phase-to-neutral 127 V, phase-to-phase 220 V) and 220/380 V (phase-to-neutral 220 V, phase-to-phase 380 V), both three-phase four-wire wye systems at 60 Hz, with single-phase services taken phase-to-neutral or phase-to-phase depending on local practice. The ratio between line and phase voltage is √3 ≈ 1.732: 127 × 1.732 ≈ 220, and 220 × 1.732 ≈ 381. Appliances, inverter output rating, and protection must match the actual service; a 220 V inverter intended phase-to-neutral in a 220/380 V region is not interchangeable with a phase-to-phase connection in a 127/220 V region without checking the utility's requirements. Nominal voltage is also not actual voltage: standards define a band around nominal within which supply should normally remain, and equipment must tolerate the band edges.

## Medium voltage and the distribution transformer

Medium-voltage feeders, commonly 13.8 kV class in much of Brazil (11.9, 23.1, and 34.5 kV also occur), run along streets and supply pole or pad-mounted transformers of tens to a few hundred kVA, each serving a group of low-voltage customers. The transformer ratio, for example 13,800/220 V three-phase, is about 62.7 line-to-line. Primary fuses, surge arresters, and sometimes reclosers protect the feeder; the low-voltage network may be radial, with each customer fed from one transformer. Photovoltaic export flows backward through this transformer when local generation exceeds local load, raising low-voltage network voltage and, if large enough, medium-voltage feeder voltage. Utility connection studies therefore ask how much generation a given transformer and feeder can host, not merely whether one roof can generate.

## Per-unit thinking across levels

Per-unit (pu) quantities divide actual values by base values, usually rated voltage and rated apparent power, so that 1.0 pu voltage means nominal at any level and impedances of transformers and lines add directly. A 4 percent impedance transformer is 0.04 pu on its own base; referred to a different base it scales with the ratio of bases. Per-unit thinking prevents a common error: comparing ohms on the medium-voltage side with ohms on the low-voltage side without reflecting through the square of the turns ratio. Voltage rise, fault level, and regulation calculations in this sprint are all naturally per-unit, then converted back to volts or amperes at the level of interest. Stating the base beside every per-unit number is essential; a pu value without its base is incomplete.

The conversion relations used repeatedly are:

$$ P_{1φ} = V I cos φ,     P_{3φ} = √3\, V_L I_L cos φ = 3 V_{ph} I_{ph} cos φ,     V_L = √3\, V_{ph} \ (wye) $$

$$ I_{rated,3φ} = S/(√3 V_L),     Z_{pu} = Z_{Ω} / (V_{base}^2/S_{base}) $$

For example, a 5 kW single-phase inverter exporting at 220 V and unity power factor delivers about 22.7 A; the same 5 kW balanced across a 380 V three-phase service is about 7.6 A per line. The energy is identical; the conductor heating, voltage rise per ohm, and protection settings are not. Phase balance matters for the same reason: single-phase systems concentrated on one phase of a three-phase service create neutral current and unequal phase voltages even when total power looks modest.

## Quantitative checks and limits

The numbers in this topic are teaching values, chosen to be representative rather than to describe a specific product. Real equipment spreads around them: manufacturing tolerance, temperature, ageing, and installation conditions each move voltage level and current for a given power by a few percent, and sometimes by much more. Design therefore uses margins, but margins should be placed deliberately — on the quantity that actually fails, in the direction that actually hurts — rather than stacked blindly at every step, which produces systems that are expensive and still fragile in the unexamined direction. A margin stated as a number, with the failure it protects against named, can be reviewed; a margin hidden inside a rounded input cannot. That distinction, between explicit and accidental conservatism, recurs throughout photovoltaic design.

> **Misconception:** 220 V is 220 V everywhere, so equipment and calculations transfer unchanged. In one region 220 V is phase-to-phase with 127 V to neutral; in another it is phase-to-neutral with 380 V phase-to-phase. Currents, neutral loading, insulation to earth, and inverter connection all differ. Always state whether a voltage is line or phase, and to what reference.

## Worked examples

**Example 1 — Current at two levels.** Deliver 60 kW at unity power factor. At 220 V single-phase, I = 60,000/220 ≈ 273 A. At 13.8 kV three-phase, I_L = 60,000/(√3 × 13,800) ≈ 2.51 A. The ratio is about 109, combining the voltage ratio and the three-phase factor. Conductor loss for equal resistance per conductor falls by roughly the square of current ratio, which is the entire economic case for medium-voltage distribution.

**Example 2 — Service current for a house.** A three-phase 220/380 V service with a 63 A main breaker can supply S = √3 × 380 × 63 ≈ 41.5 kVA. A single-phase 127 V service with the same 63 A breaker supplies only 127 × 63 ≈ 8.0 kVA. Breaker amperes alone do not state capacity; voltage and phase count complete the statement. Photovoltaic inverter rating must be compared with service capacity in kVA, not amperes alone.

**Example 3 — Per-unit impedance conversion.** A transformer is 0.04 pu impedance on its own 75 kVA base. On a 100 kVA study base at the same voltage, impedance becomes 0.04 × (100/75) ≈ 0.0533 pu. The ohmic value has not changed; the base has. Forgetting this rescaling is a standard source of fault-level errors when several transformers and feeders are combined.

## Exercises

1. Find line current for 30 kW at unity power factor on a 380 V three-phase supply, and on a 220 V single-phase supply.
2. A 127/220 V three-phase service has 40 A per phase available. Find total apparent power capacity.
3. Convert 13,800 V line-to-line to phase voltage in a wye system. Repeat for 380 V and 220 V line-to-line.
4. A 10 kW inverter exports single-phase at 127 V, unity power factor. Find current. What current if the same power is balanced three-phase at 220 V line-to-line?
5. A feeder impedance is 0.02 pu on a 500 kVA base. Express it on a 100 kVA base at the same voltage.
6. Estimate I²R loss in a conductor of 0.5 Ω carrying (a) 100 A, (b) 10 A. State the ratio and the lesson for voltage level choice.

## Solutions

1. Three-phase: 30,000/(√3 × 380) ≈ 45.6 A. Single-phase: 30,000/220 ≈ 136 A.
2. S = √3 × 220 × 40 ≈ 15.2 kVA (equivalently 3 × 127 × 40 ≈ 15.2 kVA).
3. 13,800/√3 ≈ 7967 V; 380/√3 ≈ 219 V; 220/√3 ≈ 127 V.
4. Single-phase: 10,000/127 ≈ 78.7 A. Three-phase balanced: 10,000/(√3 × 220) ≈ 26.2 A per line.
5. Z_pu scales with base power: 0.02 × (100/500) = 0.004 pu.
6. (a) 100² × 0.5 = 5000.0 W. (b) 10² × 0.5 = 50 W. Ratio 100: loss falls with current squared, so raising voltage is disproportionately effective.

## Essay prompts

1. Explain the voltage hierarchy from transmission to a house, quantitatively, including why each step-down exists and where a rooftop photovoltaic system sits in it.
2. Compare 127/220 V and 220/380 V low-voltage systems for photovoltaic connection: currents, phase balance, neutral, and equipment matching. Use a 5 kW example.
