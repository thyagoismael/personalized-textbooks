# Topic 2 — Pre-Installation Verification and Staging

Most installation-day failures are decided before anyone arrives on site: wrong equipment delivered, design that does not fit the measured roof, missing approvals, unplanned access, weather ignored. Pre-installation verification checks design against site and equipment against design, while staging organises materials, tools, people and safety equipment so the sequence in Topic 1 runs without improvisation. This topic is planning and verification reasoning, performable on paper and from the ground; it authorises no roof or electrical work.

**Design-to-site verification** replays the survey (PV-016, Topic 8) against the final layout: module count fits usable area with gaps and setbacks; string lengths satisfy cold-Voc and hot-Vmp limits (PV-015, Topic 6); inverter rating and DC/AC ratio as designed; cable route lengths match voltage-drop calculations; roof covering and structure flags resolved — re-covering done, engineer's assessment obtained where required. A worked check: design string of 11 modules, module cold Voc 52.2 V, inverter maximum 600 V. String cold Voc = 574 V, inside limit with 26 V margin. If the delivered modules are a different model with Voc 50.5 V nominal and cold Voc 53.2 V, string voltage becomes 585 V — still inside, but margin shrank; if the inverter substituted has a 550 V maximum, the design now fails and strings must be reconfigured before installation day. Verification catches paper incompatibilities while they are still paper.

**Equipment verification** matches delivery against the bill of materials: module model, wattage, count and condition (cracked glass, bent frames, damaged connectors rejected and recorded); inverter model and certification for the local grid; mounting components complete for the roof type; cable type, cross-section and length; protection devices as designed; battery model and capacity. Serial numbers are recorded for warranty and string-map documentation. Substitutions trigger the re-verification list from Topic 1, Exercise 5, and a documented design revision — never silent acceptance because the truck is already there.

**Approvals and notifications** are verified as complete or scheduled: utility connection approval for grid systems, municipal or condominium permissions where applicable, neighbour notification for access or crane use, and any required inspections booked. Energising a grid-connected system before approval, or exporting before settings are configured, can breach regulations and insurance; the programme places approval milestones ahead of commissioning, not after it.

**Staging and logistics** plan where materials are stored (modules flat, protected, not leaning where they can topple or be struck), lifting route to the roof (manual handling limits, module mass about 28 kg each, two-person carries, mechanical lifting where appropriate), tool and test-equipment availability with calibration in date for insulation and continuity testers, spare connectors, clamps and tiles for breakage, waste and packaging removal. A 10-module system stages 280 kg of modules plus rails and inverter; ground storage, vehicle access and roof loading during installation — stacked modules concentrate weight on a small roof area — are planned, not discovered.

**Safety planning** names the hazards of this site: roof pitch and fragility, access ladder or scaffold, fall-protection anchors, overhead power lines near the work area, weather limits for wind and lightning, heat and hydration, electrical isolation points, and emergency arrangements. Roles are assigned: who supervises, who is qualified for electrical work, who performs roof work, who may stop work. The plan is briefed to the crew before work starts. Owners verify that a plan exists and that qualified persons are assigned; directing the technical execution is not the owner's role.

**Programme and weather window.** Tasks are sequenced with durations and dependencies, weather-sensitive tasks (roof penetrations, module handling in wind, any work in rain) placed in suitable forecast windows, and contingency allowed. A forecast of afternoon storms argues for completing and sealing penetrations in the morning or postponing — a roof left with unsealed penetrations overnight in rain is a leak delivered by schedule pressure.

The output is a pre-installation checklist signed before mobilisation: design verified, equipment verified, approvals in place, staging planned, safety plan briefed, programme and weather checked. Each item is a question with evidence, not a tick from memory.

Verification also covers people and permissions, not only hardware. Crew qualifications and authorisations for electrical and height work are confirmed for the actual persons attending, not the company in general. Insurance validity, utility approval status, municipal or condominium permissions and neighbour access arrangements are checked against dates: an approval expiring before commissioning, or a neighbour agreement for crane access on a different day, is a programme failure found cheaply on paper. The owner confirms access, parking, water and power for tools, pet and occupant arrangements, and a contact person for decisions. Installers confirm emergency arrangements, hospital route, and communication where mobile coverage is poor. None of this appears in equipment lists, and all of it can stop a job.

A final verification is the design-basis replay: load, PSH, PR, expected delivery, autonomy, string limits, area fit and budget are read once more against the final equipment list. Substitutions accumulated during procurement — a different module wattage, a larger inverter, a smaller battery — can quietly change every derived number. Recomputing delivery and autonomy with as-delivered equipment, before mobilisation, keeps promises honest. If the recomputed system no longer meets the design basis, the owner decides on paper whether to accept, upgrade or renegotiate, rather than discovering the shortfall in the first electricity bill.

Staging includes waste and neighbour management: packaging removal, broken tile disposal, vehicle movements, noise hours and protection of gardens and driveways. These details decide whether installation is remembered as professional or intrusive, and they belong in the plan rather than in apologies afterwards. Battery and module storage conditions — temperature, moisture, stacking limits from manufacturers — are also staging items, because equipment damaged before installation carries hidden defects into a system expected to last decades.

> **Misconception:** "Verification happens during installation; checking beforehand just delays the job." Incompatibilities found on paper cost a phone call; found on the roof they cost rework, substitution under pressure, or silent acceptance of a design that no longer satisfies voltage limits, approvals or structural flags. Pre-installation verification is the cheapest stage of the whole project.

## Worked examples

**Example 1 — String limit recheck.** Delivered module Voc 49.9 V, coefficient −0.27%/°C, design minimum 5 °C: cold Voc = 49.9 × 1.054 = 52.6 V. Design string 11 modules: 578 V against inverter maximum 600 V, margin 22 V (3.7%). Acceptable as designed; record the check. A proposed 12th module for extra energy would give 631 V — rejected on paper.

**Example 2 — Roof loading during staging.** Ten modules stacked on a roof section of 3 m²: mass 280 kg, pressure 93 kg/m², about seven times the installed array dead load of 13.8 kg/m², concentrated where the stack sits. Staging plan spreads modules, stages on the ground and lifts as needed, or verifies the roof area for the stack load with the installer's professional judgement.

**Example 3 — Cable length verification.** Design home run 18 m each way; site measurement before installation finds the route is 26 m each way around obstructions. At 13.25 A, 6 mm²: design drop = 36 × 0.0031 × 13.25 = 1.48 V; actual = 52 × 0.0031 × 13.25 = 2.14 V. Still under 1% of a 330 V string, but cable ordered at design length is 16 m short. Verification catches quantity as well as performance.

## Exercises

1. Module cold Voc 53.0 V, inverter maximum 1,000 V, design strings of 18. String voltage and margin. A substitution raises cold Voc to 54.5 V: recheck.
2. Delivery check finds 9 modules for a 10-module design and an inverter of a different model. List immediate actions and what must not happen.
3. Stage 14 modules (28 kg each) plus 90 kg of rails. Total mass. If stacked on 4 m² of roof, pressure in kg/m² versus installed dead load 14 kg/m².
4. Test equipment: insulation tester calibration expired last month. Why does this matter for commissioning records, and what is the correct response?
5. Forecast: clear morning, thunderstorms from 14:00. Programme the day's stages qualitatively: what must be finished and sealed before the storm, what should not start?
6. Write five pre-installation checklist items with the evidence that satisfies each.

## Solutions

1. Design: 18 × 53.0 = 954 V, margin 46 V. Substitution: 18 × 54.5 = 981 V, margin 19 V — still inside limit, but margin shrank; record re-verification and check all other parameters of the substituted module (current, dimensions, clamp zones).
2. Stop and resolve on paper: confirm correct delivery or revise design (module count, strings, inverter compatibility, approvals) with documented revision. Must not happen: silent substitution, energising with unverified equipment, or pressuring the crew to "make it fit".
3. Modules 392 kg + rails 90 = 482 kg. Stacked pressure = 482/4 = 120 kg/m², about 8.6 times installed dead load. Stage on ground or spread and verify.
4. Test results are evidence for safety and warranty; an out-of-calibration tester undermines every recorded value. Correct response: use a calibrated instrument, reschedule testing, do not record results from unverified equipment as commissioning evidence.
5. Complete and seal roof penetrations and secure all materials/modules against wind before the storm; do not start module handling or roof work that cannot be made safe and watertight by early afternoon; electrical testing/commissioning rescheduled if conditions compromise safety or validity.
6. Examples: design-to-site fit (signed layout with dimensions); equipment match (delivery note versus bill of materials, serial numbers); approvals (utility approval document); safety plan (written plan, named qualified persons, briefing record); test equipment (calibration certificates); weather/programme (forecast check and contingency).

## Essay prompts

1. Pre-installation verification as quality engineering: design-to-site, equipment-to-design, approvals, staging and safety planning. Give failure examples each check prevents.
2. Substitution under schedule pressure is a recurring project failure. Analyse the pressures, the re-verification a substitution demands, and the owner's role in holding the line.
