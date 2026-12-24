# Topic 6 — Protection Coordination and Fault Currents

Protection exists to make faults boring: detect abnormal current, disconnect the smallest possible part of the system, fast enough to prevent fire and equipment damage, and never disconnect healthy parts on load current, motor starting, or a neighbour's fault. That selectivity is coordination, and it is drawn, not hoped for: time–current curves of fuses, breakers, and relays are plotted together and must not cross in the wrong order. Photovoltaic and battery inverters complicate the classical picture because they are current-limited sources. A utility transformer can deliver twenty times rated current into a short circuit; an inverter delivers perhaps 1.1 to 2 times rated current, briefly, then shuts down. Protection designed around the first behaviour can be blind in a system built on the second.

## Fault current: stiff source versus inverter

Short-circuit capacity sets fault current: I_sc ≈ S_sc/(√3 V_LL) three-phase, or V/Z_loop single-phase. A 220 V service with earth-fault loop impedance Z_s = 0.80 Ω delivers I = 220/0.80 = 275 A into a solid fault — enough to trip a 32 A breaker's magnetic element (typically 5–10 times rating for common miniature breaker curves, i.e. 160–320 A) only at the favourable end of its band. Lengthen the cable, raise Z_s to 1.5 Ω, and fault current falls to 147 A: the magnetic trip may not operate at all, leaving the thermal element to clear in seconds to minutes while fault energy accumulates. Loop impedance is therefore a measured, recorded quantity in a competent installation, not a guess.

An islanded mini-grid fed by a 10 kVA inverter rated about 26 A at 380 V three-phase might supply 40–50 A into a fault for a few cycles to a few hundred milliseconds, by design, to protect its semiconductors. A downstream 16 A breaker expecting 80–160 A for instant magnetic trip will never see it. Coordination in inverter systems therefore leans on electronic protection inside the inverter, residual-current devices, fuses chosen for low-current behaviour, and deliberate design of fault paths — or on a synchronous machine (diesel genset) present specifically to provide fault current and stiffness. Anyone who copies utility protection settings into an inverter island has made a category error with a time delay.

## Time–current curves and selectivity

Every protective device has a time–current characteristic: at 1.45 times rating a miniature breaker must trip within an hour (thermal region); at high multiples it trips in milliseconds (magnetic region). Selectivity between an upstream and downstream device requires the downstream curve to lie below the upstream curve at every current both might see, with margin for tolerances. A common rule of thumb for fuses of the same family is a rating ratio of at least 1.6:1 between successive levels for full selectivity; breaker manufacturers publish selectivity tables because electronic trips can be shaped — short-time delays upstream, instantaneous downstream — to widen the selective region.

Energy let-through matters as much as time. Cable damage under fault follows an adiabatic criterion: the conductor cross-section S must satisfy S ≥ I√t/k, where k ≈ 115 for copper with PVC insulation (higher for XLPE, about 143). A 5000 A fault cleared in 0.10 s demands S ≥ 5000 × √0.10/115 ≈ 13.7 mm² merely to survive thermally. The same fault cleared in 0.02 s by a current-limiting fuse needs only about 6.2 mm². Speed is copper. Conversely, a 1000 A fault lingering 0.2 s needs S ≥ 1000 × √0.2/115 ≈ 3.9 mm², so a 2.5 mm² cable on a slow device is unprotected even though its load rating looks fine.

## Residual current, earthing, and touch voltage

Overcurrent devices protect cables; residual-current devices (RCDs, called DR in Brazil) protect people, tripping on imbalance between outgoing and returning current — current leaking through a person or faulty insulation to earth. A 30 mA RCD is the standard personnel-protection threshold; it must trip within a few hundred milliseconds at rated residual current and faster at multiples. Earthing ties exposed metalwork to a reference so faults draw enough current to operate protection and touch voltages stay bounded: with earth electrode resistance R_A and residual current I_Δn, the product R_A × I_Δn is conventionally kept at or below 50 V (25 V in some wet-location rules). For a 30 mA device that permits R_A up to about 1660 Ω in arithmetic, which shows why RCDs rescue installations where a low-resistance earth is impractical — and why overcurrent-only protection in such installations is not personnel protection at all.

PV arrays add DC-side specifics: strings are current-limited by irradiance, so a shorted string may draw little more than its operating current and no fuse will notice; reverse current from parallel strings into a faulted string is the case string fuses exist for, sized around 1.25 × I_sc of the module and below its maximum series-fuse rating. Arc faults — a loose connector arcing at several hundred volts DC, sustaining itself because DC has no zero crossing — motivate arc-fault detection in some codes and, everywhere, correct torque, matched connectors, and inspection. DC arcs are a fire mechanism, not a theoretical one.

## Anti-islanding and reconnection

A grid-connected inverter must stop energising a disconnected section of utility network: line workers assume it is dead, and an uncontrolled island drifts in voltage and frequency, damaging loads. Anti-islanding protection detects loss of grid (voltage/frequency windows, rate of change of frequency, impedance or active perturbation methods) and disconnects within a specified time, commonly up to 2 s. Reconnection waits for stable grid conditions, often minutes, with ramped power return so thousands of inverters do not step onto a recovering feeder simultaneously. In an intentional mini-grid the same functions are reconfigured, not deleted: the island is deliberate, formed by designated units, and the boundary switch and its interlocking become the safety-critical devices. The distinction between an island you designed and an island you failed to notice is the entire subject.

> **Misconception:** A bigger breaker is safer because it trips less. Protection that does not operate is not protection: an oversized device lets cables overheat at currents it considers normal, and in inverter-fed systems an oversized magnetic trip may never operate at all. Safety lives in the match between fault current available, device curve, and cable withstand — all three numbers, checked together.

## Worked examples

**Example 1 — Loop impedance and trip.** A 220 V circuit has Z_s = 1.10 Ω. Fault current = 220/1.10 = 200 A. A 20 A breaker with magnetic band 5–10× (100–200 A) is at the very edge: instant trip is not guaranteed. Options: reduce Z_s (shorter or thicker cable), choose a breaker curve with lower magnetic band, or add residual-current protection for earth faults. The calculation, not preference, decides.

**Example 2 — Cable withstand.** A fault of 3000 A is cleared in 0.05 s. Required copper PVC section: S ≥ 3000 × √0.05/115 ≈ 5.8 mm², so 6 mm² is the minimum by this criterion. If clearing slows to 0.2 s, S ≥ 3000 × √0.2/115 ≈ 11.7 mm². Protection speed and cable size trade directly.

**Example 3 — String fuse.** Modules have I_sc = 13.9 A and maximum series fuse 25 A. Three strings in parallel: a faulted string can receive reverse current from the other two, up to about 2 × 13.9 = 27.8 A, exceeding the 25 A module limit, so string fuses are required. A fuse near 1.25 × 13.9 ≈ 17.4 A — choose 20 A, below the 25 A maximum — protects the faulted string while ignoring normal operation. With only two strings, reverse current is at most 13.9 A and fuses are commonly omitted.

## Exercises

1. A 220 V circuit has earth-fault loop impedance 0.55 Ω. Find fault current. Will a 32 A breaker with magnetic band 5–10× trip instantly with certainty?
2. A cable must survive a 4000 A fault cleared in 0.08 s (k = 115). Find minimum cross-section. Repeat for clearing in 0.02 s.
3. An island inverter rated 30 A supplies at most 1.5× rated current into a fault. A downstream breaker is 16 A with magnetic band 5–10×. Show the coordination problem numerically and propose two remedies.
4. An RCD is rated 30 mA. Using the 50 V criterion, find the maximum earth electrode resistance. Repeat for a 300 mA device used for fire protection.
5. Modules have I_sc = 11.0 A, maximum series fuse 20 A. Four strings are paralleled. Find worst reverse current into a faulted string and choose a string fuse rating, justifying both bounds.
6. Two fuses in series are rated 63 A upstream and 40 A downstream. Check the 1.6:1 selectivity rule of thumb. A fault of 800 A occurs downstream; using typical behaviour (downstream clears in 0.02 s, upstream would need 0.15 s at this current), state whether selectivity holds and what energy the upstream device lets through before the downstream clears — or state what additional data a real check needs.

## Solutions

1. I = 220/0.55 = 400 A. Magnetic band is 160–320 A; 400 A exceeds the top of the band, so instant trip is assured for a solid fault at that loop impedance.
2. S ≥ 4000 × √0.08/115 ≈ 4000 × 0.283/115 ≈ 9.8 mm², so 10 mm² minimum. At 0.02 s: S ≥ 4000 × 0.141/115 ≈ 4.9 mm², so 6 mm² suffices. Four times faster clearing halves the copper.
3. Available fault current = 1.5 × 30 = 45 A. The breaker's magnetic band is 80–160 A, never reached; only its thermal element acts, in seconds or longer, if the inverter sustains current that long — it usually will not. Remedies include relying on the inverter's electronic protection plus RCDs, choosing low-magnetic-trip or electronic-trip devices coordinated with the inverter curve, fuses selected for the available current, or keeping a synchronous genset online for fault level.
4. R_A ≤ 50/0.030 ≈ 1660 Ω. For 300 mA: R_A ≤ 50/0.300 ≈ 167 Ω.
5. Reverse current up to 3 × 11.0 = 33 A, above the 20 A module limit, so fuses are mandatory. Fuse must exceed normal string current with margin (about 1.25 × 11.0 ≈ 13.8 A) and not exceed 20 A: choose 15 A or 16 A.
6. Ratio 63/40 = 1.575, marginally below the 1.6 rule of thumb — selectivity is not assured by the rule. At 800 A with the stated times, the downstream fuse clears first (0.02 s versus 0.15 s), so selectivity holds for this fault; a real check needs both manufacturers' time–current curves and I²t let-through values across the full current range, including tolerances, not one point.

## Essay prompts

1. Protection philosophy built for stiff utility sources fails quietly in inverter islands. Explain the mechanism, then design a protection scheme for a battery-inverter mini-grid: fault detection, selectivity, personnel protection, and what you would test at commissioning.
2. Anti-islanding protection deliberately disconnects generation during outages, frustrating owners who bought PV for backup. Explain the safety case, how intentional-island hybrid systems resolve the conflict, and where the boundary devices and interlocks sit.
