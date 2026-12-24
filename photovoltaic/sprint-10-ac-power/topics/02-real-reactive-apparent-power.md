# Topic 2 — Real, Reactive, and Apparent Power

When current lags or leads voltage, instantaneous power oscillates: energy flows to the load, then partly back. The average flow does work; the oscillating exchange sustains magnetic and electric fields. Power engineering names the parts: real power P in watts, reactive power Q in var, apparent power S in volt-amperes. The distinction decides cable and transformer loading, inverter ratings, and electricity bills for industrial consumers.

## Instantaneous and average power

With v = √2 V cos ωt and i = √2 I cos(ωt − φ), instantaneous power p(t) = v i has average

$$ P = V I cos φ $$

and an oscillating component at twice mains frequency with amplitude VI. Apparent power S = VI. Reactive power Q = VI sin φ, positive for inductive (lagging) loads by convention. The power triangle relates them: S² = P² + Q², power factor cos φ = P/S. Complex power S = P + jQ = V I* using phasors, the compact form for network calculations.

Physical meaning: a motor needs magnetising current to establish its field. That current component, 90° out of phase with voltage, transfers no average energy but flows in cables, heats them by I²R, and occupies transformer and inverter capacity. Capacitors supply reactive power locally with opposite sign, cancelling the exchange with the supply. Reactive power is not wasted energy; it is energy commuting, and the commute has costs.

## Ratings and loading

Equipment is rated in apparent power or current because heating follows current regardless of phase. A 10 kVA transformer delivering 10 kW at power factor 1.0 is fully loaded; at power factor 0.7 it delivers only 7 kW at full current. Inverters likewise specify kVA and maximum current, with active-power capability depending on power factor and, for grid-support operation, a capability curve trading P against Q within current limits. Cables and breakers size by current: a 5 kW load at 220 V draws 22.7 A at unity power factor, 28.4 A at 0.8, 37.9 A at 0.6. Voltage drop and losses grow with the square of those currents.

Residential consumers in Brazil are generally billed for active energy (kWh) without reactive penalties, while industrial and larger commercial consumers face power-factor requirements, commonly maintaining at least 0.92, with charges for excess reactive energy. Distributed generation rules and inverter settings interact with these requirements, since inverters can supply or absorb reactive power within capability.

## Measuring and sign conventions

Wattmeters measure average power; varmeters measure reactive; voltmeter times ammeter gives apparent. Modern meters compute all from sampled voltage and current, including harmonic effects. Sign conventions must be stated: loads consuming inductive reactive power positive, generators and capacitors supplying it; inverter displays may use generator or load convention, and confusing them reverses correction decisions. Four-quadrant operation — import/export of P combined with supply/absorb of Q — describes hybrid inverters and storage fully.

Energy quantities integrate power: active energy kWh, reactive energy kvarh. A load drawing 4 kW and 3 kvar for 10 hours consumes 40 kWh and 30 kvarh, apparent energy 50 kVAh in magnitude terms, current set by 5 kVA throughout.

Power flow direction completes the picture. In transmission networks, active power flows mainly with angle difference across reactance, reactive power with voltage magnitude difference; operators control angles with generation dispatch and voltages with reactive sources, tap changers, and shunts. Distribution feeders, with higher resistance, couple the two more strongly, as Topic 8 quantifies for export voltage rise. The P/Q distinction is thus also a control distinction: different actuators, different limits, different costs.

Compensation and markets value reactive capability increasingly as inverter-based generation replaces synchronous machines that supplied it inherently. Capability must exist at the right place and time: reactive power travels poorly, causing losses and voltage drop, so local supply matters. Planning studies check reactive margins for voltage stability, because heavily loaded networks can collapse in voltage when reactive demand outruns supply, a failure mode distinct from frequency collapse.

Measurement conventions deserve a written record in any installation: sign of Q, direction of P, CT polarity, and meter registers. Half of reactive-power disputes in commissioning are convention errors, not physics errors, and a four-quadrant diagram signed by installer and owner prevents them.

Generator capability curves plot P against Q within armature-current, field-current, and stability limits, the synchronous-machine ancestor of inverter capability curves. Comparing the two shows what inverter-based generation must replicate electronically: reactive range, fault current, inertia-like response, each now a control function with explicit limits rather than inherent machine behaviour. System studies model those limits faithfully or overstate security.

Tariff design decides who pays for reactive commute: capacity charges, power-factor penalties, and demand billing all translate apparent-power occupation into money, aligning private correction incentives with network costs.

 The quantitative habit is identical across this sprint: state magnitude, phase, waveform, and operating condition together, because any one alone underdetermines current, heating, and equipment stress in alternating-current systems.

> **Misconception:** Reactive power is imaginary in the sense of unreal, and power factor correction creates energy savings from nothing. Reactive current is real current heating real cables and occupying real capacity; correction supplies the exchange locally, cutting supply current and losses. The load's real power is unchanged, which is exactly the point: same work, less commute.

## Worked examples

**Example 1 — Motor load.** Motor takes 7.5 kW at power factor 0.82 lagging, 380 V three-phase. Apparent power = 7.5/0.82 ≈ 9.15 kVA. Reactive = √(9.15² − 7.5²) ≈ 5.24 kvar. Line current = 9150/(√3 × 380) ≈ 13.9 A, versus 11.4 A at unity power factor.

**Example 2 — Cable loss penalty.** Single-phase load 4.6 kW at 220 V. Unity PF: I = 20.9 A. PF 0.7: I = 29.9 A. Cable loop resistance 0.4 Ω: losses 175 W versus 357 W. Correcting power factor to near unity halves cable loss for the same delivered work.

**Example 3 — Inverter capability.** Inverter rated 6 kVA, delivering 5 kW active. Maximum reactive within rating: Q = √(36 − 25) ≈ 3.32 kvar. If grid support requests 4 kvar, active power must fall to √(36 − 16) ≈ 4.47 kW, or current limit is exceeded. Capability curves formalise the trade.

## Exercises

1. Load: V = 220 V, I = 18 A, power factor 0.85 lagging. Find P, Q, S.
2. Load consumes P = 12 kW, Q = 9 kvar. Find S, power factor, and current at 380 V three-phase.
3. A 15 kVA transformer supplies load at PF 0.75. Maximum real power? What PF is needed to deliver 13.5 kW?
4. Single-phase 220 V load 3.3 kW at PF 0.6. Find current. After correction to PF 0.95, find current and percentage reduction in cable I²R loss.
5. Inverter 10 kVA delivers 8 kW. Maximum Q within rating? If Q = 8 kvar is required, maximum P?
6. Load runs 8 hours at P = 6 kW, Q = 4.5 kvar. Find kWh, kvarh, S, and PF.

## Solutions

1. S = 3960 VA. P = 3960 × 0.85 = 3366 W. Q = √(3960² − 3366²) ≈ 2086 var lagging.
2. S = 15 kVA. PF = 12/15 = 0.80. I = 15 000/(√3 × 380) ≈ 22.8 A.
3. P_max = 15 × 0.75 = 11.25 kW. For 13.5 kW, PF ≥ 13.5/15 = 0.90.
4. I at 0.6: 3300/(220 × 0.6) = 25 A. At 0.95: about 15.8 A. Loss ratio = (15.8/25)² ≈ 0.40, a 60 percent reduction.
5. Q_max = √(100 − 64) = 6 kvar. With Q = 8, P_max = √(100 − 64) = 6 kW.
6. Energy 48 kWh; reactive 36 kvarh; S = 7.5 kVA; PF = 0.80.

## Essay prompts

1. Derive P, Q, and S from instantaneous power and phase shift, explain the physical energy exchange, and show why equipment rates in kVA while work bills in kWh.
2. Reactive power is commuting energy with real costs. Analyse cable loss, transformer capacity, inverter capability curves, and industrial power-factor requirements quantitatively.
