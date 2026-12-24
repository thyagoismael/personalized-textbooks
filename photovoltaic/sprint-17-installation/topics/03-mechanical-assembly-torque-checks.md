# Topic 3 — Mechanical Assembly and Torque Checks

Mechanical assembly — feet, rails, clamps, module frames — must resist wind uplift (PV-016, Topic 3) for decades without loosening, leaking or damaging modules. The controlling ideas are fixing into structure, clamping modules only where manufacturers allow, and tightening fasteners to specified torque: enough to clamp securely, not so much that threads strip, frames deform or glass is stressed. This topic teaches the concepts and verification logic. Performing roof assembly is work for trained installers with fall protection.

**Fixing into structure.** Roof feet or hooks must connect to rafters, purlins or slab — the load path — not merely to tiles, battens or sheet covering. Locating structural members, spacing feet to rail-span tables, and flashing penetrations so water sheds over, not into, the roof are the core skills. A foot pattern that misses rafters concentrates uplift into covering that was never meant to carry it: at net uplift 900 Pa, a module of 2.6 m² pulls with 2,340 N; shared by four clamp/rail/foot paths, each path carries about 585 N in that gust, repeatedly. Pull-out resistance of a screw in sound timber, correctly embedded, is measured in kilonewtons; in a tile or thin batten it is a fraction of that. The difference is invisible once modules are laid, which is why Topic 1 placed a hold point before covering the structure.

**Rail alignment and spans.** Rails must be straight and coplanar within tolerance so modules sit without twisting. A module forced onto misaligned rails is pre-stressed; glass and cells tolerate little bending, and microcracks from installation stress degrade output over years. Rail span between feet and cantilever beyond end feet follow manufacturer tables for the wind load; exceeding span lets rails flex in gusts, working clamps loose and fatiguing fixings. Splices join rail lengths with specified connectors, maintaining alignment and electrical bonding where required.

**Clamp zones and module handling.** Manufacturers specify where clamps may grip the frame — typically zones along the long edges, away from corners — and the maximum loads with those clamps. Clamping outside the zones, or on glass, voids load ratings and can crack modules. Modules are carried by frame edges, never by junction box or cables, never stepped on, and set down on protected surfaces. A module that flexes audibly or is dropped is inspected and, if damaged, rejected: cell microcracks are invisible yet permanent. Handling discipline is quality control.

**Torque.** Bolted connections are specified by torque, for example clamp bolts in the range of roughly 10–20 N·m depending on system and manufacturer — the specified value for the actual hardware governs, never a generic number from memory. Under-torqued clamps slip under uplift cycling; over-torqued bolts strip threads, deform frames or crack modules. Torque is applied with a calibrated torque wrench or driver, in sequence, and often marked with torque-seal paint so later inspection can see movement. The physics: torque T relates to bolt preload F approximately by T = K × F × d, where d is bolt diameter and K a friction-dependent factor around 0.2. For an M8 bolt (d = 0.008 m) at T = 14 N·m, preload F ≈ 14 / (0.2 × 0.008) = 8,750 N of clamping force. Friction scatter means preload varies at fixed torque, which is why specifications, lubrication state and calibrated tools matter, and why "tight by feel" is not a specification.

**Bonding and earthing of metalwork.** Module frames and rails are bonded to earth as the design and standards require, so faults do not leave metalwork live and lightning-induced voltages are controlled. Bonding connections need clean metal contact — anodised aluminium is an insulator until the coating is penetrated by listed bonding hardware — and corrosion protection. Verification is by continuity measurement (Topic 5), not by looking at a green-yellow wire.

**Verification.** Mechanical completion checks: feet into structure (sampled or fully verified before covering), flashing sealed, rail alignment and spans, clamp positions in zones, torque marks present, module gaps and row alignment, no trapped cables under modules, no damage. Photographs before and after module laying form the record. Defects found here cost minutes; found after commissioning they cost module removal.

Corrosion protection is part of mechanical assembly, not an afterthought. Cut rail ends, drilled holes and scratched coatings are treated as manufacturers specify; dissimilar metals are isolated where required; fasteners are the specified material for the exposure environment, especially near the coast. A fixing that loses section to corrosion loses pull-out strength invisibly, and the first evidence may be a module displaced in a storm years later. Assembly inspection therefore checks material compatibility and coating integrity alongside torque and alignment. Drainage paths are preserved: rails and feet must not dam water against penetrations or block flat-roof falls, and cable routes must not create debris traps. Mechanical completion means the structure carries load, sheds water and resists corrosion as a system.

Module-level mechanical checks close the stage: frames undamaged, glass uncracked, junction boxes and cables intact, clamps in zones with specified gaps, rows aligned, no module bearing on a rail edge or trapped cable. Serial numbers or positions are recorded for the string map while modules are accessible. Defective modules are replaced now, while the crew, lifting route and spares are present, not after scaffolding is struck. The mechanical hold-point record — checklist, torque marks, photographs, exceptions and rectifications — is signed before electrical stages proceed. That record is the evidence, years later, that the hidden structure was verified when verification was possible.

> **Misconception:** "Tighter is safer; use the biggest wrench and lean on it." Over-torque strips threads, deforms frames and stresses glass, reducing the very clamping reliability it aims for. Specified torque with a calibrated tool, correct clamp zones and fixings into structure are the safety case. Strength comes from the system as designed, not from force applied to one bolt.

## Worked examples

**Example 1 — Clamp path load.** Net uplift 1,000 Pa on a 2.6 m² module: force 2,600 N. Four clamps share it: 650 N per clamp path. If one clamp was under-torqued and slips, three clamps carry 867 N each and the module flexes, increasing load on neighbours — a progressive failure the torque specification exists to prevent.

**Example 2 — Preload from torque.** M6 clamp bolt, d = 0.006 m, specified torque 10 N·m, K = 0.2. Preload = 10 / (0.2 × 0.006) = 8,333 N. Friction between clamp and frame, coefficient say 0.3, resists sliding with about 2,500 N — comfortably above the 650 N uplift share, provided surfaces and torque are as specified.

**Example 3 — Rail span.** Manufacturer table allows 1.6 m span at the design wind load; rafter spacing forces feet at 1.8 m in one bay. Options: add a foot, use a stronger rail, or redesign layout — not simply accept 12% over-span, because rail deflection scales with span cubed: (1.8/1.6)^(3) = 1.42, 42% more deflection, with clamp fatigue consequences.

## Exercises

1. Net uplift 850 Pa, module 2.55 m², four clamps. Force per clamp. If clamps are six, force per clamp?
2. M8 bolt, torque 16 N·m, K = 0.2. Preload? If lubrication halves K to 0.1 at the same torque, preload? Lesson?
3. Rail span increased from 1.4 m to 1.75 m. Deflection ratio, using span-cubed scaling.
4. A clamp is placed 50 mm from the module corner, outside the specified zone. Consequences for load rating and warranty?
5. Torque-seal paint marks are found broken on several clamps at inspection. Interpretation and response?
6. Feet spaced for 1.2 m rafter spacing; actual rafters at 0.9 m. Layout consequence and verification?

## Solutions

1. Total force = 850 × 2.55 = 2,168 N. Four clamps: 542 N each. Six clamps: 361 N each.
2. Preload = 16 / (0.2 × 0.008) = 10,000 N. With K = 0.1: 20,000 N — double preload at the same torque, risking stripped threads or frame damage. Lubrication state is part of the specification; do not lubricate unless specified.
3. Ratio = (1.75/1.4)^(3) = 1.95, about double the deflection.
4. Module load rating no longer applies as tested; frame stress concentrates near the corner; manufacturer warranty may be void. Reposition clamps into specified zones.
5. Marks broken indicate bolt movement since torquing — loosening under cycling or disturbance. Professional re-inspection, re-torque to specification, investigate cause (under-torque, span flex, corrosion) rather than merely repainting marks.
6. Foot positions must move to land on rafters, changing rail spans; verify spans remain within table limits at the new spacing, add feet where spans grow, and record as-built positions before modules cover them.

## Essay prompts

1. Mechanical assembly as a load-path problem: fixings into structure, rail spans, clamp zones, torque and preload. Quantify uplift per clamp and explain progressive failure.
2. Why are specified torque and calibrated tools a safety system, while "as tight as possible" is not? Include friction scatter and over-torque damage.
