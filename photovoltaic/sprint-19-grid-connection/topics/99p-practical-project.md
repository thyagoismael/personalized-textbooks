# Practical Project — PV-019 Mock Utility Application Dossier and Bill Analysis

Optional, for interest only: not an assignment, not evaluated or graded, does not unlock the next sprint, not fed back unless you discuss it.

## Goal

Assemble a complete mock grid-connection dossier for a fictional house, and analyse a fictional month of bidirectional-meter data, so that every number in the dossier agrees with every other number and the bill arithmetic reconciles exactly. This is a paper/spreadsheet project: no electrical work of any kind.

## Physics used

Self-consumed = generated − exported; billed energy = max(imports − credits used, 0); export current I ≈ P/V (single phase) or P/(√3·V_LL·pf) (three phase); voltage rise ΔV ≈ I·R; DC/AC ratio = array kWp ÷ inverter kW; value = G·t·[s + (1−s)f] with generic tariff t and compensation fraction f. Compensation parameters here are teaching values; rules change, so a real dossier checks current regulation and utility requirements.

## Materials

Notebook or spreadsheet; a calculator; this sprint's topics. Optional: a blank single-line diagram sketched on paper (boxes and lines only — a document, not wiring).

## Estimated cost and time

R$ 0 with a spreadsheet you already have; 2–3 hours.

## Safety limits

Paper only. No live mains work, no opening meter boxes or switchboards, no roof work, no connecting anything to a real network. Fictional premises, fictional account, generic numbers. If you later pursue a real connection, it goes through the utility approval process with qualified professionals.

## Procedure

1. Invent the premises: monthly consumption 520 kWh, daytime base load about 250 W, single-phase 220 V service. State these as assumptions.
2. Design the system on paper: choose module count and wattage, inverter AC rating, and any export limit. Compute DC kWp, DC/AC ratio, and full-export current. Check the current against a stated assumed service rating with margin.
3. Estimate monthly generation from a stated specific yield (for example 135 kWh/kWp in a good month, 105 in a poor month) and an assumed self-consumption fraction justified from the daytime load. Compute exported energy, imports (consumption − self-consumed), credits at f = 1.0 and at f = 0.65, billed energy, and bill with a stated fixed charge.
4. Draw the single-line diagram as boxes: array → DC isolator → inverter → AC protection → bidirectional meter → grid, with earthing and isolation points labelled. Annotate ratings; verify they match step 2.
5. Write the dossier checklist: premises identification (fictional), capacities, equipment certification statement, diagram, earthing, generation/consumption estimates, responsible professional sign-off line. Cross-check every number appearing twice.
6. Sensitivity page: recompute the bill and annual value for f = 1.0, 0.8, 0.65, 0.5 and self-consumption 0.3, 0.5, 0.7. State which design choices are robust across the table.

## Observe and record

The dossier, the reconciled bill arithmetic for both months, the sensitivity table, and every inconsistency you caught while cross-checking. Note which parameters you had to assume because regulation, not physics, sets them.

## Expected results

Numbers agree across documents; the poor month imports more and exports less; lowering f raises the bill and increases the value of self-consumption; fixed charges keep the bill above zero even in the good month. A dossier that survives your own cross-check is the deliverable.

## Troubleshooting

Bill negative: credits were allowed to offset fixed charges or exceed imports — cap credits used at imports and carry the remainder. Self-consumption implausibly high: compare noon generation with daytime base load. Ratings mismatch: module count × wattage, inverter kW, and export limit are three different numbers; label each.

## Harder variation

Redo the design three-phase at 380 V with phases allocated, estimate voltage rise for two feeder resistances (0.15 Ω and 0.6 Ω loop), and write the paragraph you would send a utility engineer explaining why the design should pass a hosting-capacity screen.
