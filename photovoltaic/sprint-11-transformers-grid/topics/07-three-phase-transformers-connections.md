# Topic 7 — Three-Phase Transformers and Connections

Distribution transformers are usually three-phase units, or banks of single-phase units, with winding connections described by letters: D for delta, Y for wye (star), with a subscript n when the neutral is brought out. A common distribution arrangement is Dyn11: delta medium-voltage winding, wye low-voltage winding with neutral, and a 30-degree phase displacement between sides. Connection choice determines neutral availability, earth-fault behaviour, harmonic paths, and how unbalanced single-phase loads and photovoltaic systems affect phase voltages.

## Delta and wye basics

In wye, three windings meet at a neutral point; line voltage is √3 times phase voltage, and line current equals phase current. In delta, windings form a closed triangle; line voltage equals phase (winding) voltage, and line current is √3 times winding current. For the same line voltage and power, delta windings carry less current but see full line voltage; wye windings see reduced voltage but carry line current. The low-voltage side of a distribution transformer is wye so that a neutral exists for 127 V or 220 V phase-to-neutral services and for earthing reference. The medium-voltage delta provides a path for triplen harmonic currents to circulate inside the delta rather than distort line voltages, and blocks zero-sequence current transfer between sides, which shapes earth-fault protection on both networks.

## Phase displacement and parallel operation

The clock number in Dyn11 states phase displacement in units of 30 degrees: 11 means the low-voltage phasor sits at 11 o'clock relative to medium-voltage at 12, a 30-degree shift. Displacement matters when paralleling transformers or interconnecting networks: units with different vector groups cannot be paralleled directly, because their secondary voltages differ in phase and would drive large circulating currents even at no load. It also matters for protection relays comparing currents across a transformer, which must compensate the shift. For a single rooftop system the displacement is invisible — the inverter synchronises to local voltage — but it is part of reading a transformer nameplate correctly, alongside rating, voltages, %Z, losses, and cooling class.

## Unbalance, neutral current, and zero sequence

Single-phase loads and single-phase photovoltaic systems load phases unequally. The unbalanced component returns through the neutral conductor and, in a Dyn transformer, is balanced by circulating current in the delta. Neutral current can approach or exceed phase current when loads are heavily single-phase or rich in triplen harmonics, which add in the neutral rather than cancelling. Voltage unbalance at customer terminals follows from unbalanced current through feeder impedance: the heavily loaded (or heavily exporting) phase moves most. Standards limit voltage unbalance because motors overheat and electronics misbehave under it. Practical mitigation is mundane and effective: distribute single-phase services and photovoltaic systems across phases, size the neutral adequately, and measure per-phase quantities rather than only totals.

## Nameplate reading as a skill

A distribution transformer nameplate states rated apparent power, voltage ratio, vector group, percentage impedance, no-load and load losses, frequency, cooling (for example ONAN: oil natural, air natural), temperature rise, and insulation level. Each entry answers a design question met in this sprint: ratio for voltage conversion, %Z for regulation and fault level, losses for efficiency and heating, vector group for neutral and paralleling, cooling for overload capability. Oil-filled units add fire and environmental considerations; dry-type units avoid oil at higher cost and different loss profile. Reading the plate before calculating — and refusing to calculate from assumed values when the plate exists — is a professional habit that prevents a class of confident errors.

The connection relations are:

$$ Wye: V_L = √3 V_{ph}, I_L = I_{ph};     Delta: V_L = V_{ph}, I_L = √3 I_{ph};     S = √3 V_L I_L \ either way $$

Neutral current is the phasor sum of phase currents. Balanced three-phase currents sum to zero; a single-phase load of 30 A on one phase alone returns 30 A in the neutral. Three equal single-phase nonlinear loads can produce neutral current larger than each phase current because third-harmonic components are in phase in all three phases and add arithmetically: 10 A of third harmonic per phase gives 30 A of neutral third-harmonic current. Neutral sizing that assumes cancellation fails exactly where modern electronic loads dominate.

## Quantitative checks and limits

The numbers in this topic are teaching values, chosen to be representative rather than to describe a specific product. Real equipment spreads around them: manufacturing tolerance, temperature, ageing, and installation conditions each move winding connection and neutral behaviour by a few percent, and sometimes by much more. Design therefore uses margins, but margins should be placed deliberately — on the quantity that actually fails, in the direction that actually hurts — rather than stacked blindly at every step, which produces systems that are expensive and still fragile in the unexamined direction. A margin stated as a number, with the failure it protects against named, can be reviewed; a margin hidden inside a rounded input cannot. That distinction, between explicit and accidental conservatism, recurs throughout photovoltaic design.

It is worth separating three kinds of statement that are easily confused around winding connection and neutral behaviour. A definition is exact and cannot be violated, such as energy being the time integral of power. A model is approximate and carries conditions, such as a resistance treated as constant while temperature changes. A rating is a manufacturer's promise under stated test conditions, such as a current carried at a stated ambient temperature in a stated installation method. Most disputes in practical engineering come from using one kind as if it were another: treating a rating as a law of physics, or a model as a guarantee. Keeping the categories apart, and writing the test conditions beside any rating used, is a large part of professional competence in this field.

> **Misconception:** The neutral carries no current in a three-phase system, so it can be thin or omitted. That holds only for perfectly balanced linear loads. Real streets have single-phase services, single-phase inverters, and harmonic-rich loads; neutral current is real, heats conductors, and its interruption can cause damaging overvoltages on lightly loaded phases.

## Worked examples

**Example 1 — Winding currents.** A 150 kVA transformer, 13,800/380 V. Low-voltage line current at rating: 150,000/(√3 × 380) ≈ 228 A, which in wye is also winding current, at phase voltage 219 V. Medium-voltage line current: 150,000/(√3 × 13,800) ≈ 6.28 A; in delta, winding current is 3.62 A at full 13,800 V across each winding. Connection trades voltage against current inside the tank.

**Example 2 — Neutral current from unbalance.** Phase currents (fundamental, resistive loads) are 40 A, 25 A, and 10 A at 120-degree spacing. The neutral phasor sum magnitude is √(40² + 25² + 10² − 40×25 − 25×10 − 10×40) using the 120-degree cross terms: sum of squares 2325, cross terms 1650, difference 675, so neutral current ≈ 26.0 A. Even moderate unbalance loads the neutral substantially.

**Example 3 — Triplen neutral addition.** Each phase carries 20 A fundamental balanced (neutral fundamental zero) plus 8 A third harmonic. Third harmonics add: neutral third-harmonic current = 3 × 8 = 24 A, exceeding a third of phase current despite perfect fundamental balance. This is why neutral conductors in buildings with many electronic loads are not reduced in size.

## Exercises

1. A 75 kVA, 380 V wye secondary: find rated line current and phase voltage.
2. A delta winding sees 13,800 V and carries 2.0 A per winding. Find line current and total apparent power.
3. Single-phase loads draw 30 A on phase A only, resistive. Find neutral current. Then loads of 30 A on each phase balanced: find neutral fundamental current.
4. Each phase has 6 A of third-harmonic current, balanced fundamentals. Find neutral third-harmonic current.
5. A transformer nameplate reads Dyn11, %Z = 4.5. State what D, y, n, and 11 mean, in one line each.
6. Two transformers of vector groups Dyn11 and Yyn0 are proposed in parallel. State the problem in principle.

## Solutions

1. I_L = 75,000/(√3 × 380) ≈ 114 A. V_ph = 380/√3 ≈ 219 V.
2. I_L = √3 × 2.0 ≈ 3.46 A. S = √3 × 13,800 × 3.46 ≈ 82.8 kVA (equivalently 3 × 13,800 × 2.0 = 82.8 kVA).
3. Neutral current 30 A in the first case (full return). Balanced case: phasor sum zero, neutral fundamental current 0 A.
4. Neutral third harmonic = 3 × 6 = 18 A.
5. D: medium-voltage winding delta. y: low-voltage winding wye. n: neutral brought out. 11: 30-degree phase displacement (clock notation).
6. Different vector groups give secondary voltages displaced in phase (30 degrees here), driving large circulating current at no load. They cannot be paralleled directly; matching vector group (and ratio, %Z) is required.

## Essay prompts

1. Explain delta/wye connection choices for distribution transformers: neutral, harmonics, zero sequence, earth faults, and nameplate reading.
2. Unbalanced single-phase load and generation on a three-phase street: quantify neutral current and voltage unbalance, and propose mitigations with their limits.
