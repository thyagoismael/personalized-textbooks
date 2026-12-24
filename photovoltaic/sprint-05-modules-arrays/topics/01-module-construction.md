# Topic 1 — Module Construction: From Cells to a Weatherproof Product

A module packages fragile cells — silicon wafers 150–180 μm thick, thinner than a credit card is thick — into a product warranted for 25 years outdoors. The standard glass–backsheet construction, from sun side to rear, is: tempered low-iron glass about 3.2 mm thick, often with antireflection coating; encapsulant, usually ethylene-vinyl acetate (EVA) or polyolefin elastomer (POE), about 0.45 mm; the cell string with interconnect ribbons; a second encapsulant layer; and a polymer backsheet. An aluminium frame stiffens the laminate, provides mounting points and earthing continuity, and a junction box on the rear houses bypass diodes and cable terminations. Glass–glass modules replace the backsheet with a second glass sheet, commonly 2 mm + 2 mm, improving moisture barrier, fire behaviour and bifacial operation at higher mass.

Each layer earns its place optically, mechanically and chemically. Low-iron glass transmits about 91–92% of usable light, more with antireflection coating; tempering gives hail and load resistance, with modules tested for hailstones of 25 mm diameter at about 23 m/s and mechanical loads of 2400 Pa front and rear as standard, 5400 Pa for snow-rated designs. Encapsulant must transmit light, adhere to glass and cells, cushion thermal expansion mismatch, and resist ultraviolet degradation and moisture; EVA can release acetic acid as it degrades, contributing to corrosion, while POE offers higher resistivity and moisture resistance, helping against potential-induced degradation. The backsheet is the moisture and electrical insulation barrier; its degradation — cracking, delamination — is a leading long-term failure mode in older fleets. Lamination, heating the stack under vacuum to about 140–150 °C, melts encapsulant and bonds the sandwich; voids or poor cure become delamination and moisture paths.

Cells are interconnected into substrings. In a conventional 72-cell module, three substrings of 24 cells in series each have a bypass diode across them in the junction box. Half-cut modules use 144 half-cells arranged as two parallel sets of three substrings, halving current per path and cutting resistive loss. Interconnect ribbons or round wires solder or glue cell to cell; multi-busbar designs use 9–16 wires, reducing silver, shading and crack sensitivity, since a crack isolating part of a cell still leaves wire paths collecting from the remainder. Shingled modules overlap cell strips with conductive adhesive, eliminating ribbons and gaps. Back-contact modules move all contacts rearward, simplifying the front but complicating interconnection. Architecture choices trade efficiency, cost, crack tolerance and hot-spot behaviour.

Electrical ratings follow from cell count and format. A 72-series-cell module (or half-cut equivalent) has V_oc near 49–51 V and V_mp near 41–43 V; a 60-cell module, V_oc near 41 V, V_mp near 34 V; currents are set by cell area and cutting, I_mp roughly 13–14 A for 182 mm formats, up to about 18 A for 210 mm. Power has climbed with area and efficiency: residential modules around 440–460 W, utility formats 550–720 W. Mass runs about 10–13 kg/m² framed; a 2.6 m² utility module weighs near 32 kg, a two-person lift and a roof-load input. Dimensions matter for layout: row pitch, roof fit and handling are set by module size as much as by watts.

Certification tests simulate decades in weeks: damp heat (85 °C, 85% relative humidity, 1000 h), thermal cycling (−40 to 85 °C, 200 cycles), humidity-freeze, ultraviolet exposure, mechanical load, hail, hot-spot endurance, insulation and wet-leakage tests, under the IEC 61215 and 61730 families. Passing certifies a design, not every module; production quality control, factory audits and extended reliability testing separate manufacturers whose field degradation matches warranty from those whose does not. Degradation warranties typically promise at least 87–90% of nameplate at 25 years, about 0.4–0.55%/yr after year one. The module is thus simultaneously an optical device, a structural panel, an electrical component and a 25-year chemical experiment; construction quality decides all four.

Manufacturing quality is visible in details that ratings do not capture: solder joint consistency, ribbon alignment, encapsulant cure, edge sealing, junction-box potting, connector brand and crimp quality. These decide whether a module reaches its degradation warranty or fails early through corrosion, delamination or hot spots. Factory audits and extended testing exist because datasheet equality does not imply construction equality. Two modules at 570 W can differ in glass thickness, encapsulant chemistry, backsheet quality and diode rating, and therefore in 25-year delivered energy by several percent. Procurement that compares only watts and price systematically selects for invisible quality reduction.

End of life belongs to construction thinking as well. Glass, aluminium and copper are recyclable; encapsulant-bonded laminates are hard to separate; silver recovery and silicon reuse are active process development. Design choices — frameless glass-glass, thermoplastic encapsulants, lead-free solder — affect recyclability and hazardous-material content. Regulations in several markets now require producer take-back and recycling. A module is a 25-year material commitment, and construction decides both its service life and its disposal cost.

Module format growth — larger wafers, larger glass, higher power per unit — reduces installation labour and mounting cost per watt while raising handling, wind-load and replacement-matching challenges. A 720 W module that needs two installers and a larger roof crew trades factory efficiency against site logistics. Construction choices propagate into every later decision, which is why module selection is system design, not purchasing.

Construction quality is therefore audited, tested and warranted as a system. Watts describe a module on its first day; construction describes it on its ten-thousandth. Both belong in specification, and neither substitutes for the other.

Specification therefore lists construction attributes explicitly — glass, encapsulant, rear sheet, frame, diode rating, connector type — beside power and efficiency. A purchase decided on watts alone invites invisible substitution in exactly the layers that determine service life.

> **Misconception:** A module is just cells under glass, so cell efficiency is module efficiency. Encapsulation, spacing, interconnect and glass losses cost 1–2 efficiency points, while construction quality decides whether nameplate performance survives decades outdoors.

## Worked examples

1. **Cell-to-module.** Cells 25.0% efficient, module area 2.58 m², cell area coverage 96% of module area, optical/electrical cell-to-module factor 0.97. Module efficiency ≈ 25.0 × 0.96 × 0.97 = 23.3%. P_mp ≈ 0.233 × 2580 = 601 W.
2. **Substring voltage.** 72-cell module, V_oc = 49.7 V, three substrings: each substring V_oc = 16.6 V; bypass diode across each must block that voltage in normal operation and carry string current when bypassing.
3. **Roof load.** Modules plus mounting 14 kg/m² over 40 m²: mass 560 kg, distributed load 14 × 9.81 = 137 Pa average — small against snow/wind design loads, but point loads at feet need structural checking by qualified professionals.

## Exercises

1. Cells 24.6% efficient; coverage 95%; cell-to-module factor 0.96. Estimate module efficiency.
2. Module 2.28 × 1.13 m, 32 kg. Find mass per m² and P_mp if efficiency is 22.3%.
3. A 60-cell module V_oc = 41.4 V with three substrings. Find substring V_oc and cell V_oc.
4. Mechanical load rating 5400 Pa. Express as equivalent mass per m² (g = 9.81).
5. Half-cut module: 144 half-cells, I_mp = 13.4 A total. Current per parallel path and resistive-loss advantage versus full cells at same total current, qualitatively with factor.
6. Name the function of each layer: glass, encapsulant, backsheet, frame, junction box.

## Solutions

1. 24.6 × 0.95 × 0.96 = 22.4%.
2. Area = 2.58 m²; mass/area = 12.4 kg/m². P_mp = 0.223 × 2580 = 575 W.
3. Substring = 41.4/3 = 13.8 V. Cell = 41.4/60 = 0.69 V.
4. 5400/9.81 = 550 kg/m² equivalent static load.
5. Each of two parallel paths carries 6.7 A. I²R loss per path quarters versus 13.4 A in one path of equal resistance; total resistive loss roughly halves after accounting for two paths.
6. Glass: protection, transmission, structural strength. Encapsulant: adhesion, cushioning, optical coupling, moisture resistance. Backsheet: insulation and moisture barrier. Frame: stiffness, mounting, earthing. Junction box: bypass diodes and cable termination.

## Essay prompts

1. Walk the module stack layer by layer, assigning optical, mechanical, chemical and electrical functions, and name the failure mode each layer prevents or causes.
2. Half-cut, multi-busbar, shingled and back-contact architectures: what loss or risk does each attack, and what does each cost?
