# Practical Project — PV-025 Design Dossier and Scale Layout Model

Optional, for interest only: not an assignment, not evaluated or graded, does not unlock the next sprint, and is not fed back unless you choose to discuss it.

## Goal

Produce the complete design dossier for the stated capstone case (10.0 kWh/day household, 3.3 kWp array, 3 kW hybrid inverter, 7.68 kWh battery) as a single organised document, and build a scale layout model on paper — roof plan, equipment wall, and cable routes drawn to scale — so every number in the sprint can be traced to a drawing, a schedule, or a calculation.

## Physics used

The full sprint chain: load audit and coincident peak; yield = peak sun hours × performance ratio; string voltage window across temperature; inverter DC/AC ratio, surge, and standby; usable storage = nominal × depth of discharge × efficiency, and autonomy at essential load; cable voltage drop ΔV = IR with R = ρL/A; energy value split between self-consumption and export; payback, net present value, and sensitivity. No new physics: the project is integration and documentation.

## Materials

Paper (A3 if available, otherwise taped A4), ruler, pencil, calculator, and a spreadsheet or notebook for the dossier tables. Optional: printed module and inverter datasheets for generic components of the classes used in the sprint, to practise extracting V_oc, temperature coefficients, MPPT window, surge, and standby figures from real documents. Card or foam board and scissors if you want the roof model in three dimensions.

## Estimated cost and time

R$0–30 for paper and printing. About 3–5 hours spread over two sessions: one for drawings, one for the dossier and cross-checks.

## Safety limits

Paper exercise only. LOW-VOLTAGE ONLY: do not open distribution boards, do not measure mains or battery circuits, do not climb on a roof to measure it for this project. Roof dimensions come from the stated case (40 m² usable) or from ground-level estimation and existing drawings. If a real installation follows from a dossier like this, it is designed and installed by qualified professionals under applicable norms; this project produces the paper, not the installation.

## Procedure

1. Roof plan to scale (1:50 fits 40 m² on A3): draw the usable roof rectangle, setbacks, water tank and its shadow path for morning and afternoon sun, six modules (2.6 m² each, about 2.28 m × 1.13 m) in two rows of three with access gaps, and the reserved expansion area for four more modules. Dimension everything; check total module area 15.6 m² against the drawing.
2. Equipment wall elevation to scale: inverter and battery with manufacturer-style clearances, distribution board, essential-load panel, isolators, and cable routes with lengths annotated — DC string run 10 m one-way, battery cables 1 m one-way, AC run 15 m one-way, or your measured drawing lengths if you redesign the layout. Recompute voltage drops from your lengths and compare with Topic 6.
3. Single-line diagram: array string, DC isolator and surge protection, inverter, battery with fuse, grid connection with breaker and residual-current protection, backup output to essential panel with its circuits listed, non-essential circuits grid-only including the shower. Label every device with rating and the current it was sized from.
4. Dossier document, in sprint order: brief and exclusions; load audit table with bill cross-check; resource and yield estimate with loss budget; array and string calculations including cold/hot voltage checks; inverter selection with rejected alternatives; storage sizing, reserve policy, autonomy at full and reserve-floor charge; cable and protection schedules; itemised economics with sensitivity table; risk review with mitigations and residuals; commissioning checklist with predicted values; maintenance plan and design-review trigger conditions.
5. Cross-check pass: every headline number (4517 kWh/year, R$22,700, 6.3-year payback, about 19 hours autonomy, string 311 V cold open-circuit) traced to its calculation; every drawing dimension traced to a schedule; assumptions dated and listed in one place. Mark anything you cannot trace — that list is the most valuable page in the dossier.
6. Owner summary: one page, plain language, headline numbers with assumptions attached, the battery decision priced honestly, and the decisions reserved to the owners. Read it as an owner would: what would you ask?

## What to observe

Whether the layout actually fits with access and shadow clearance, not just area arithmetic; how cable lengths from the drawing compare with the lengths assumed in calculations; which dossier numbers depend on a single fragile assumption (export credit, self-consumption fraction); and how many decisions were implicit until the drawing or schedule forced them explicit.

## Expected results

A dossier of roughly 8–12 pages plus three drawings (roof plan, equipment elevation, single-line diagram) that mutually agree: module count, string configuration, cable lengths, device ratings, and economics all consistent. Voltage drops at or below about 1 percent per segment. The cross-check list should be short; if it is empty, the check was not honest.

## Troubleshooting

Modules do not fit with access gaps: revisit row spacing, orientation, or module count — and record the change and its yield consequence in the dossier rather than quietly shrinking clearances. Cable lengths longer than Topic 6 assumed: recompute drops; a section increase is a legitimate design change if priced. Dossier numbers disagree between sections: find which assumption diverged (self-consumption fraction and PR are the usual suspects) and align them. Owner summary longer than one page: cut adjectives before numbers.

## Harder variation

Redo the dossier for the evaluation's fresh case (18.0 kWh/day, workshop, 4.5 peak sun hours) or for a variant of your own with stated inputs, and write a one-page comparison of what changed and why. Alternatively, add a shading study: model the water-tank shadow across seasons on the roof plan and estimate annual yield loss, then decide whether module placement or count should change.
