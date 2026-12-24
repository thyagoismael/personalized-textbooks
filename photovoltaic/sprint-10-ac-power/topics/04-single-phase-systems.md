# Topic 4 — Single-Phase Systems: 127 V and 220 V

Single-phase supply serves homes and small loads with one alternating voltage, or two phases of a split system. Brazilian practice includes 127 V phase-to-neutral with 220 V phase-to-phase in many regions, and 220 V phase-to-neutral with 380 V phase-to-phase in others, at 60 Hz. The numbers are not arbitrary: they come from three-phase geometry, and understanding them prevents equipment damage and explains conductor sizing, voltage drop, and inverter selection.

## Where 127/220 and 220/380 come from

Distribution transformers commonly deliver three phases in wye (star) connection with a neutral. Phase-to-neutral voltage V_{ph} and phase-to-phase (line) voltage V_L obey V_L = √3 V_{ph}. If V_{ph} = 127 V, V_L = 220 V. If V_{ph} = 220 V, V_L = 381 V, nominally 380 V. A house may receive one phase plus neutral (127 V or 220 V loads), two phases plus neutral (both voltages available), or three phases plus neutral for larger loads. Appliances are built for one voltage; connecting a 127 V appliance to 220 V destroys it, and a 220 V appliance on 127 V underperforms or stalls motors. Voltage verification before connection is elementary safety and equipment protection.

Frequency is 60 Hz throughout Brazil. Equipment designed for 50 Hz may run hot or fast on 60 Hz and vice versa; inverter output frequency must match local supply for grid connection and load compatibility.

## Current, voltage drop, and conductor sizing

Single-phase power P = V I cos φ. At 127 V, a 2 kW resistive load draws 15.7 A; at 220 V, 9.1 A. Lower voltage means higher current, thicker conductors, and larger voltage drop for the same power and distance. Voltage drop in a single-phase circuit includes both conductors: ΔV = 2 I L r, where L is one-way length and r resistance per metre. Example: 20 m run, conductor resistance 7.4 mΩ/m (about 2.5 mm² copper), current 16 A: loop resistance = 2 × 20 × 0.0074 ≈ 0.30 Ω, drop ≈ 4.7 V, which is 3.7 percent of 127 V but 2.1 percent of 220 V. Design limits commonly keep total drop within a few percent; motor starting current multiplies drop momentarily and can stall starting or dim lights.

Copper resistance rises with temperature; conductor ampacity depends on insulation, installation method, grouping, and ambient temperature, governed by installation standards and qualified design. This course teaches the arithmetic, not installation practice: fixed wiring belongs with qualified professionals under NR-10 and applicable Brazilian standards.

## Neutral, earthing, and protection concepts

The neutral conductor carries return current in single-phase circuits and unbalanced current in multi-phase systems; it sits near earth potential but is a current-carrying conductor, never to be treated as harmless. Protective earth is a separate safety conductor bonding exposed metalwork, providing fault-current paths that operate protective devices. Residual-current devices compare outgoing and return current, tripping on leakage through a person or fault. Breakers protect conductors against overload and short circuit; their ratings coordinate with conductor ampacity and fault levels. Inverter-fed circuits need protection review because inverter fault current is limited electronically, unlike grid fault current of kiloamperes: breakers may not trip magnetically on inverter supply, and protection design must account for source characteristics.

## Single-phase inverters and loads

Residential inverters are commonly single-phase up to about 10 kW, connecting to one phase, with export limits and phase-imbalance rules set by utilities for larger systems. Backup outputs supply selected single-phase loads. Motor loads on single-phase supply use starting capacitors and draw high starting current; inverter surge rating and voltage stiffness decide starting success. Balanced use of two phases in a house — distributing loads so neutral current and voltage imbalance stay small — is panel design work for qualified electricians.

Voltage quality at the outlet reflects the whole chain: transformer tap, feeder loading, service cable, and internal wiring drops add. Motors starting, welders, and large resistive loads modulate voltage for neighbours on shared feeders, producing flicker that standards limit. Distributed generation export raises voltage at light load, the opposite excursion, and both bounds must hold across daily cycles. Measurement over a week, not a spot reading, characterises supply quality for complaints or design.

Earthing systems vary — TN, TT, IT arrangements in international terminology — with different fault-loop impedances and protective-device requirements. Brazilian installations follow applicable standards for earthing and equipotential bonding; inverter earthing and neutral switching in backup systems must preserve fault protection in both grid and island modes, a design detail that separates safe hybrid installations from improvised ones. Awareness of the concepts helps owners ask qualified professionals the right questions.

Load diversity means coincident demand is less than sum of nameplates; service sizing uses demand factors from standards and measured profiles. Oversized services cost more and raise fault levels; undersized services trip and drop voltage. The arithmetic in this topic, combined with demand data, is the quantitative core of that judgement.

Plug and socket standards, conductor colour codes, and breaker curves are regional conventions that qualified electricians apply; owners should not improvise adapters defeating earthing or polarity. The physics in this topic explains why those conventions exist, which is the level of understanding needed to recognise unsafe improvisation and commission proper work.

> **Misconception:** 127 V and 220 V are interchangeable nominal labels, and neutral is a safe spare earth. They differ by √3 from three-phase geometry, equipment is voltage-specific, current and voltage drop scale inversely with voltage, and neutral carries load current. Confusing neutral with protective earth defeats safety functions.

## Worked examples

**Example 1 — Load currents.** Shower heater 5.5 kW resistive: at 220 V, I = 25 A; at 127 V, I ≈ 43.3 A. Conductor and breaker sizes differ drastically, which is why high-power resistive loads use 220 V where available.

**Example 2 — Voltage drop.** Circuit length 30 m one-way, conductor 4 mm² copper, r ≈ 4.6 mΩ/m, load 20 A at 220 V. Loop resistance = 2 × 30 × 0.0046 = 0.276 Ω. Drop = 5.5 V (2.5 percent). Loss in cable = I²R = 400 × 0.276 ≈ 110 W heating the run.

**Example 3 — Motor starting dip.** Motor running 8 A, starting 48 A, supply loop impedance 0.35 Ω. Starting voltage dip ≈ 48 × 0.35 ≈ 16.8 V on 220 V, about 7.6 percent, dimming lights and reducing starting torque, which scales roughly with voltage squared: torque factor ≈ (0.924)² ≈ 0.85.

## Exercises

1. Verify 127 × √3 and 220 × √3. A region supplies 220/380 V; what phase-to-neutral voltage do single-phase loads use?
2. Load 3.6 kW resistive at 127 V and 220 V: find currents. Breaker sizes must exceed these by what principle?
3. Run 25 m one-way, r = 7.4 mΩ/m, current 12 A, supply 127 V. Find loop resistance, drop, percentage, cable loss.
4. Cable loss budget: load 4 kW at 220 V, loop resistance 0.5 Ω. Find current, drop, loss, delivered voltage percentage.
5. Motor starting current 60 A, loop impedance 0.25 Ω, supply 220 V. Dip in volts and percent; approximate torque factor.
6. Inverter fault current limited to 2 times rated 25 A; breaker magnetic trip at 10 times its 25 A rating. Explain protection concern and one remedy concept.

## Solutions

1. 127√3 ≈ 220 V; 220√3 ≈ 381 V. Single-phase loads use 220 V phase-to-neutral in 220/380 regions.
2. At 127 V: 28.3 A. At 220 V: 16.4 A. Breaker rating must protect conductor ampacity while carrying load current with margin per standards; conductor size follows current and drop.
3. Loop R = 2 × 25 × 0.0074 = 0.37 Ω. Drop = 4.44 V, about 3.5 percent of 127 V. Loss = 144 × 0.37 ≈ 53 W.
4. I = 18.2 A. Drop = 9.1 V (4.1 percent). Loss = 18.2² × 0.5 ≈ 165 W. Delivered voltage about 211 V before load regulation effects.
5. Dip = 15 V, 6.8 percent. Torque factor ≈ (1 − 0.068)² ≈ 0.87.
6. Inverter supplies at most about 50 A fault current; breaker magnetic trip needs about 250 A, so instantaneous tripping may not occur. Remedies include electronic protection in inverter, residual-current devices, fuses or breakers selected for inverter source characteristics, designed by qualified professionals.

## Essay prompts

1. Explain the origin of 127/220 V and 220/380 V systems, current and voltage-drop scaling, and equipment voltage specificity. Include conductor-loss arithmetic.
2. Neutral, protective earth, residual-current devices, breakers, and inverter fault-current limits: analyse protection concepts for single-phase installations at awareness level.
