# Topic 6 — Earthing Systems and Equipotential Bonding

Earthing (grounding) connects exposed conductive parts and, in many systems, the supply neutral to earth, so that faults produce detectable current, touch voltages stay limited, and surges have a diversion path. Equipotential bonding connects conductive parts together so that, during a fault, a person cannot touch two parts at dangerously different potentials. The two ideas are distinct and both necessary. Earthing design and verification belong to qualified professionals under NR-10 and installation standards; this topic provides the concepts and arithmetic needed to read a design critically.

## System types: TN, TT, IT

Earthing system letters describe source and exposed-part connections. In TN systems the source neutral is earthed and exposed parts connect by protective conductor to that earthed point, so earth faults are effectively short circuits cleared by overcurrent devices. In TT systems the source is earthed but exposed parts connect to a local earth electrode independent of the source earth; fault current through soil is too small for overcurrent devices, so RCDs are essential. IT systems isolate the source or earth it through high impedance, allowing first-fault operation with monitoring, used in hospitals and industry. Brazil uses TN and TT arrangements depending on utility and installation; the applicable type determines protection design, and assuming one while the other exists is a serious error.

## Earth electrode resistance

A rod electrode's resistance to remote earth depends on soil resistivity ρ_soil and geometry; for a vertical rod of length L and diameter d, R ≈ [ρ/(2πL)]·[ln(4L/d) − 1]. Soil resistivity varies enormously: tens of Ω·m in wet clay, hundreds to thousands in dry sand or rock, and seasonally with moisture. A single 2.4 m rod in 100 Ω·m soil gives roughly 40 Ω; in 1,000 Ω·m soil, roughly 400 Ω. Multiple rods in parallel, spaced at least their length apart, reduce resistance with diminishing returns; ring electrodes and foundation earthing use building geometry. Measurement uses fall-of-potential methods with test instruments by qualified persons; a clamp reading or a guess is not verification. Corrosion and mechanical damage degrade electrodes over years, so inspection access matters.

## Touch voltage and disconnection

During an earth fault, exposed parts rise in voltage until protection disconnects. Safety requires the combination of touch voltage magnitude and duration to stay within tolerable limits; standards specify maximum disconnection times by circuit type and voltage. In TT systems with electrode resistance R_A and RCD threshold I_Δn, the condition R_A × I_Δn ≤ 50 V (teaching form) ensures touch voltage at trip threshold stays bounded: with a 30 mA RCD, R_A up to about 1,667 Ω satisfies the inequality arithmetically, though practical design aims far lower for surge and reliability reasons. In TN systems, fault-loop impedance and device characteristics set disconnection time. Either way, earthing and protection are one design: an electrode without coordinated protection, or protection without an earth path, does not make an installation safe.

## Photovoltaic earthing and bonding specifics

Module frames, mounting structures, inverter chassis, and metallic cable containment are bonded to the earthing system; array DC conductors are usually floating (neither pole earthed) in modern transformerless systems, with insulation monitoring detecting first faults to earth. Functional earthing for surge protection and reference must not be confused with protective earthing, though they commonly share an electrode system with equipotential bonding. Separate unbonded earth rods for different equipment are dangerous: during lightning or faults, potential differences between rods appear across equipment and people. One integrated, bonded earthing system, with surge protective devices referenced to it by short leads, is the principle. Galvanic corrosion between dissimilar metals in soil and at clamps must be managed by material choice.

The working relations are:

$$ R_{rod} ≈ (ρ_{soil}/2πL)[ln(4L/d)-1],     R_A × I_{Δn} ≤ 50\ V\ (TT\ teaching\ condition) $$

$$ I_{fault,TT} ≈ V_{ph}/(R_A + R_B + Z_{loop}) $$

Example: TT system, phase voltage 220 V, local electrode R_A = 80 Ω, source electrode R_B = 10 Ω, other loop impedance neglected. Earth-fault current ≈ 220/90 ≈ 2.4 A — far below any overcurrent device rating, which is why the RCD, tripping at 30 mA, is the protective device that matters. The same fault in a TN system with loop impedance 0.5 Ω draws about 440 A and trips magnetically. System type changes protection physics completely.

## Quantitative checks and limits

Quantitative work on earth electrode resistance and bonding impedance should always carry its assumptions in the open. The calculation above assumes soil resistivity and electrode geometry as stated. Relaxing that assumption does not make the calculation useless; it tells the reader which correction to add next and roughly how large it is. A second check is dimensional: every term added together must share units, and every percentage must name its base, because 5 percent of rated power, of nominal voltage, and of annual energy are three different quantities. A third check is the energy or charge balance over a stated interval: power multiplied by time is energy, current multiplied by time is charge, and neither can appear from nowhere. When those three checks — assumptions, dimensions, balance — are written beside the headline number, another engineer can reproduce, challenge, or update the result without guessing what was meant.

The numbers in this topic are teaching values, chosen to be representative rather than to describe a specific product. Real equipment spreads around them: manufacturing tolerance, temperature, ageing, and installation conditions each move earth electrode resistance and bonding impedance by a few percent, and sometimes by much more. Design therefore uses margins, but margins should be placed deliberately — on the quantity that actually fails, in the direction that actually hurts — rather than stacked blindly at every step, which produces systems that are expensive and still fragile in the unexamined direction. A margin stated as a number, with the failure it protects against named, can be reviewed; a margin hidden inside a rounded input cannot. That distinction, between explicit and accidental conservatism, recurs throughout photovoltaic design.

> **Misconception:** Driving a rod into soil makes an installation earthed and safe. Safety comes from the coordinated system: electrode resistance, bonding continuity, protection type and threshold, disconnection time, and verification measurement. An unmeasured rod of unknown resistance, unbonded to other metalwork, can create hazards it was meant to remove.

## Worked examples

**Example 1 — Rod resistance estimate.** Soil resistivity 150 Ω·m, rod L = 2.4 m, d = 0.016 m. R ≈ [150/(2π × 2.4)] × [ln(4 × 2.4/0.016) − 1] = 9.9 × [ln(600) − 1] ≈ 54 Ω. In soil ten times more resistive, expect roughly ten times the resistance from the same rod.

**Example 2 — TT fault current.** 220 V phase, R_A = 50 Ω, R_B = 5 Ω: I_f ≈ 220/55 = 4.0 A. A 32 A breaker does not trip; a 30 mA RCD trips rapidly. Touch voltage before trip is bounded by design condition R_A × I_Δn = 50 × 0.03 = 1.5 V at threshold current.

**Example 3 — Parallel rods.** One rod measures 60 Ω. Adding a second identical rod spaced well apart ideally halves resistance to 30 Ω; mutual coupling makes about 36–39 Ω realistic. Four rods might reach roughly 20 Ω, not 15 Ω. Diminishing returns are geometric, and spacing is part of the design.

## Exercises

1. Estimate rod resistance for ρ_soil = 300 Ω·m, L = 3.0 m, d = 0.02 m using the given formula.
2. TT system: R_A = 120 Ω, RCD 30 mA. Check R_A × I_Δn against 50 V.
3. TT fault: 127 V phase, R_A = 40 Ω, R_B = 8 Ω. Find fault current and state which device protects.
4. TN fault loop impedance 0.35 Ω at 220 V. Find fault current and contrast with the TT case.
5. Why must separate earth rods for inverter, structure, and SPD be bonded together? Answer in two sentences.
6. Soil resistivity doubles in dry season. What happens to electrode resistance and to TT fault current, approximately?

## Solutions

1. R ≈ [300/(2π × 3.0)] × [ln(4 × 3.0/0.02) − 1] = 15.9 × [ln(600) − 1] ≈ 86 Ω.
2. R_A × I_Δn = 120 × 0.03 = 3.6 V, below 50 V; condition satisfied on these numbers.
3. I_f ≈ 127/(40 + 8) ≈ 2.6 A. Overcurrent devices will not clear this; the RCD provides earth-fault protection.
4. I_f ≈ 220/0.35 ≈ 629 A, enough for magnetic tripping of typical breakers. TN faults behave as short circuits; TT faults rely on RCD sensitivity.
5. During faults or lightning, unbonded electrodes rise to different potentials, and the difference appears across equipment insulation and anyone touching both systems. Bonding forces equipotentiality so fault energy diverts through designed paths.
6. Electrode resistance roughly doubles; TT fault current roughly halves (if electrode dominates loop). RCD protection remains effective because its threshold is milliamperes, but touch-voltage and surge performance degrade; design should use worst-season resistivity.

## Essay prompts

1. Compare TN, TT, and IT earthing systems: fault-current magnitude, protective device relied upon, and where each is used. Include numbers.
2. Explain equipotential bonding versus earthing, photovoltaic frame bonding, floating DC arrays with insulation monitoring, and why separate unbonded rods are dangerous.
