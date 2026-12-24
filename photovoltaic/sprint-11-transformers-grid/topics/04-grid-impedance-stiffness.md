# Topic 4 — Grid Impedance and Stiffness

The grid is not an ideal voltage source. Behind every connection point sits an equivalent impedance — transformer impedance, feeder conductors, and the upstream network — through which any injected or drawn current produces a voltage change. A connection with low impedance is called stiff or strong: voltage barely moves when current flows. A high-impedance connection, at the end of a long rural feeder, is weak: the same photovoltaic export that is harmless in a city centre can push voltage out of band. Grid impedance is therefore the single most important local parameter for photovoltaic hosting capacity.

## The Thévenin equivalent of the grid

For voltage-change calculations the network behind the meter is represented as an ideal voltage source V_th in series with impedance Z_g = R_g + jX_g. Drawing current I drops voltage I·Z_g at the terminals; injecting current raises it. The ratio X/R characterises the network: transmission networks are strongly inductive (X/R of 5–20), while low-voltage distribution, with small conductors and a distribution transformer, often has X/R near 1 or below — resistance matters as much as reactance. That distinction decides control strategy. In inductive networks reactive power controls voltage; in resistive low-voltage networks real power itself moves voltage, so photovoltaic export at unity power factor still raises voltage through R_g, and absorbing reactive power is a weaker lever than curtailing real power.

## Short-circuit capacity as a stiffness measure

Stiffness is often quoted as short-circuit apparent power S_sc = V²/|Z_g| (single-phase form; three-phase uses line voltage consistently). A connection point with S_sc = 1 MVA at 220 V single-phase equivalent has |Z_g| = 220²/1,000,000 ≈ 0.048 Ω. Injecting 5 kW (22.7 A) through the resistive part of that impedance raises voltage by roughly I·R_g; if R_g is half of |Z_g|, about 0.55 V, or 0.25 percent. The same injection where S_sc is only 100 kVA (|Z_g| ≈ 0.48 Ω) raises voltage ten times more. The ratio S_sc to inverter rating — sometimes called short-circuit ratio — summarises strength: ratios above roughly 20 are stiff for most purposes; single digits demand careful voltage-rise study.

## Where the impedance comes from

Impedance accumulates from the source outward. The distribution transformer's %Z contributes a fixed block: a 75 kVA, 4 percent unit presents, on the low-voltage side, an impedance whose magnitude is 0.04 × V²/S. Low-voltage conductors add resistance proportional to length and inversely to cross-section: copper resistivity is about 0.0175 Ω·mm²/m at 20 °C, so a 50 m run of 16 mm² conductor has resistance near 0.055 Ω per conductor, and the loop (out and return) about 0.11 Ω single-phase. Service cables, joints, and the customer's own installation add more. Each element can be estimated, and the sum checked against measurement: a known load step and the resulting voltage step give |Z_g| directly, a technique used in connection assessments. Temperature raises conductor resistance about 0.4 percent per kelvin for copper and aluminium alike.

## Weak grids and inverter behaviour

Grid-following inverters synchronise to the grid voltage with a phase-locked loop and inject current. On a weak grid, the injected current moves the very voltage being tracked, which can cause control interaction, especially with many inverters on one feeder. Voltage rise, flicker from passing clouds, and harmonic voltage distortion (harmonic current times impedance at harmonic frequency) all scale with Z_g. None of this makes weak-grid photovoltaics impossible; it makes siting, conductor size, export limiting, and inverter volt-var/volt-watt settings part of the design rather than afterthoughts. It also explains utility practice: connection approval considers the feeder, not only the individual roof, because impedance is shared.

The core relations are:

$$ ΔV ≈ I(R_gcos φ + X_gsin φ) \ (magnitude, small angles),     S_{sc} = V^2/|Z_g|,     R = ρL/A $$

For export, the sign of ΔV reverses: injection raises terminal voltage. With real power P injected at unity power factor, ΔV/V ≈ P·R_g/V² in single-phase terms, or equivalently the percentage rise is roughly (P/S_sc) × (R_g/|Z_g|) × 100 percent. This compact form is worth memorising: voltage rise is set by injected power relative to short-circuit capacity, weighted by how resistive the grid is. Doubling export doubles rise; halving impedance halves it; there is no threshold or nonlinearity until inverter controls or protection intervene.

## Quantitative checks and limits

It is worth separating three kinds of statement that are easily confused around grid impedance seen at the connection point. A definition is exact and cannot be violated, such as energy being the time integral of power. A model is approximate and carries conditions, such as a resistance treated as constant while temperature changes. A rating is a manufacturer's promise under stated test conditions, such as a current carried at a stated ambient temperature in a stated installation method. Most disputes in practical engineering come from using one kind as if it were another: treating a rating as a law of physics, or a model as a guarantee. Keeping the categories apart, and writing the test conditions beside any rating used, is a large part of professional competence in this field.

A useful habit with grid impedance seen at the connection point is to test the limiting cases before trusting a detailed model. When grid impedance seen at the connection point tends toward zero, the result should approach an ideal voltage source with no voltage change; when it becomes large, voltage rise and control interaction should dominate. If a spreadsheet or datasheet calculation violates either limit, the error is in the model, the units, or the sign convention, not in the physics. Sensitivity matters just as much: a 10 percent change in the dominant input usually moves the answer by about 10 percent when the relation is linear, by about 21 percent when it is quadratic (1.1 squared is 1.21), and by only about 5 percent when a square root is involved. Naming which case applies prevents both false precision and false alarm. Finally, compare the result with a familiar scale: a service impedance of a few tenths of an ohm. An answer that is orders of magnitude away from that scale deserves a unit audit — watts against kilowatts, amperes against milliamperes, metres against millimetres — before it deserves a design change.

> **Misconception:** The grid holds voltage constant, so export cannot affect neighbours. The grid holds voltage approximately constant only where impedance is low. On a long feeder, one system's export raises voltage for every customer sharing that impedance, which is why connection limits exist even when a single roof and inverter are perfectly compliant.

## Worked examples

**Example 1 — Impedance from short-circuit capacity.** At a 220 V connection, S_sc = 250 kVA. Then |Z_g| = 220²/250,000 ≈ 0.194 Ω. If X/R = 1, then R_g = |Z_g|/√2 ≈ 0.137 Ω. Exporting 5 kW at unity power factor (22.7 A) raises voltage by about 22.7 × 0.137 ≈ 3.1 V, roughly 1.4 percent. Noticeable, not catastrophic; doubling export or halving S_sc would double it.

**Example 2 — Conductor contribution.** A single-phase service run is 40 m each way in 10 mm² copper (ρ ≈ 0.0175 Ω·mm²/m). Loop resistance R = 2 × 0.0175 × 40/10 = 0.140 Ω. At 30 A load current the drop is 4.2 V (about 1.9 percent of 220 V), and conductor loss is I²R = 126 W. The same run in 25 mm² would have R ≈ 0.056 Ω and drop about 1.7 V. Cable size is voltage-quality equipment, not only ampacity equipment.

**Example 3 — Transformer contribution.** A 45 kVA single-phase-equivalent transformer at 220 V with %Z = 3.5 percent presents |Z| = 0.035 × 220²/45,000 ≈ 0.0376 Ω referred to low voltage. Its short-circuit capacity contribution alone is 45/0.035 ≈ 1286 kVA. Feeder and service impedance in series reduce the S_sc actually seen at a house below this figure.

## Exercises

1. A 220 V connection has |Z_g| = 0.30 Ω with X/R = 0.5. Find R_g and X_g, and S_sc.
2. Export of 8 kW at 220 V unity power factor flows through R_g = 0.20 Ω. Find voltage rise in volts and percent.
3. A copper conductor run is 60 m one-way, 16 mm². Find loop resistance single-phase and voltage drop at 25 A.
4. S_sc at a connection is 120 kVA; an inverter exports 6 kW with R_g/|Z_g| = 0.8. Estimate percentage voltage rise using ΔV/V ≈ (P/S_sc)(R_g/|Z_g|).
5. How does voltage rise change if export doubles and, separately, if conductor cross-section doubles (resistance halves)? State factors.
6. A load step of 2,000 W resistive at 220 V causes terminal voltage to fall 3.0 V. Estimate R_g.

## Solutions

1. |Z| = √(R² + X²), X = 0.5R, so R = 0.30/√1.25 ≈ 0.268 Ω, X ≈ 0.134 Ω. S_sc = 220²/0.30 ≈ 161 kVA.
2. Current = 8000/220 ≈ 36.4 A. Rise = 36.4 × 0.20 ≈ 7.3 V, about 3.3 percent.
3. R_loop = 2 × 0.0175 × 60/16 ≈ 0.131 Ω. Drop at 25 A ≈ 3.3 V.
4. ΔV/V ≈ (6/120) × 0.8 = 0.040, about 4.0 percent.
5. Doubling export doubles rise (factor 2). Doubling cross-section halves resistance and therefore halves the resistive rise (factor 0.5), other impedance unchanged.
6. Current step ≈ 2000/220 ≈ 9.1 A. R_g ≈ 3.0/9.1 ≈ 0.33 Ω.

## Essay prompts

1. Define grid stiffness through the Thévenin equivalent and short-circuit capacity. Explain why low-voltage networks are relatively resistive and what that implies for photovoltaic voltage rise and inverter control.
2. Two identical 5 kW systems, one in a dense urban network and one at the end of a long rural feeder, have different connection outcomes. Explain quantitatively where the impedance comes from and what mitigations exist.
