# Topic 7 — Loss Mechanisms: Where the Other 75% Goes

A production silicon module converts about 21–23% of incident sunlight to electricity at standard test conditions; a record laboratory cell exceeds 27%. The remaining three quarters is not one loss but a stack of them, and engineering progress consists of shaving the stack layer by layer. A loss analysis for silicon under AM1.5G, in round numbers per 100 units of incident power, runs as follows. Sub-band-gap photons (λ > 1107 nm) carry away about 19 units untouched. Thermalisation of above-gap photons down to the band edge costs about 33 units. Together these two fundamental spectral losses leave about 48 units as the maximum chemical potential energy of pairs at the band edge — before voltage deficit, recombination, resistance and optics take their shares. Reflection and grid shading remove roughly 3–5 units. Incomplete absorption and parasitic absorption, 1–2. The voltage deficit — operating at V_mp near 0.58 V rather than E_g/q = 1.12 V, through radiative and non-radiative recombination and the fill-factor rounding — accounts for most of the remaining gap, bringing the total to the low twenties. The exact split varies by architecture; the ordering does not: spectrum first, voltage second, everything else third.

It helps to separate losses into three classes. **Fundamental losses** apply to any single-junction cell with that band gap under that spectrum: sub-gap transmission, thermalisation, and radiative recombination (the cell must emit light as a warm body in detailed balance with its surroundings; Topic 8). **Material and device losses** are reducible in principle: non-radiative recombination at defects and surfaces, reflection, parasitic absorption, incomplete collection. **Resistive and system losses** are engineering: series resistance in fingers, ribbons and cables, mismatch between cells, inverter conversion, soiling, temperature. Confusing the classes produces both despair ("efficiency is capped near 23%") and hype ("a coating will double output"). The single-junction fundamental cap for silicon's gap is near 32–33% in the Shockley–Queisser accounting and about 29.4% with silicon-specific Auger and absorption details; production at 23% module level leaves real but hard-won headroom, not a doubling.

Non-radiative recombination deserves emphasis because it is the largest reducible loss. Each decade of excess J_0 above the radiative limit costs 59.5 mV (Topic 5). Silicon's radiative J_0 is of order 10⁻¹⁷–10⁻¹⁶ A/cm² in the relevant accounting once Auger is included the practical floor is higher; production cells operate with effective J_0 around 10⁻¹³–10⁻¹² A/cm² in simple diode fits, several decades above the floor, costing hundreds of millivolts against the gap. Passivated contacts and heterojunctions attack exactly this term, which is why they, not new optics, drove the last efficiency decade. Electroluminescence quantum efficiency — how efficiently the cell emits light when driven as an LED — measures the radiative fraction directly: a cell emitting at 1% external quantum efficiency sits about V_T ln 100 = 119 mV below its radiative V_oc limit. Record cells emit at several percent; the metric makes recombination loss visible as missing light.

Optical losses, though smaller, are the cheapest to shave. Front reflectance of a textured, coated cell is 1–3% weighted over the spectrum; grid shading 2–4% with conventional fingers, less with multi-busbar round wires that also refract light onto the cell, and near zero in back-contact cells where all metallisation moves to the rear — at the cost of patterning complexity. Encapsulation adds glass reflection (about 4% at an air–glass interface, halved by antireflection coatings) and absorption, partly compensated by optical coupling that improves cell light trapping. Module efficiency is therefore typically 1–2 points below cell efficiency: cell-to-module loss. Bifacial gain, collecting rear irradiance, can return several percent in ground-mounted systems with bright ground cover.

Thermal losses in operation are separate from standard-test-condition accounting. A module at 60 °C cell temperature delivers about 12% less power than its nameplate at the same irradiance (Topic 5). Nameplate efficiency is a laboratory rating, not a field promise; annual yield calculations apply temperature through the performance ratio (PV-001 Topic 7). Similarly, low-irradiance efficiency loss, angular reflection loss at oblique incidence (reflectance rising sharply beyond 60° incidence), and soiling (1–5% typical, worse in dusty dry seasons without cleaning or rain) all tax field energy without appearing in the cell efficiency figure. A complete loss budget states which accounting it uses: cell at STC, module at STC, or system over a year.

Degradation adds losses over time: light-induced degradation in boron-doped wafers (largely engineered out by gallium doping and regeneration), potential-induced degradation under system voltage in humid conditions, encapsulant yellowing, corrosion of interconnects, microcracks from handling and thermal cycling. Modern modules are warranted to degrade roughly 0.4–0.55% per year after the first year, retaining about 87–90% of nameplate at 25 years. Each mechanism maps back to this topic's categories — new recombination, new resistance, new optical absorption — which is why loss analysis is also the language of failure analysis.

Loss accounting must also state its boundary. Cell efficiency excludes glass, spacing and interconnect; module efficiency includes them; system performance ratio includes temperature, inverter, soiling and wiring over time. Comparing a 26 percent cell with a 22 percent module and a system delivering 80 percent of nameplate-proportional energy mixes three boundaries and produces meaningless rankings. Each boundary has its own loss budget and its own engineering owners. Clear boundary statements are what allow loss analysis to direct effort: cell physicists to recombination, module engineers to optics and interconnection, system designers to temperature, shading and conversion.

Degradation is loss analysis extended in time. Each mechanism — encapsulant yellowing, interconnect corrosion, potential-induced shunting, microcracks, backsheet failure — enters the budget as optical, resistive or recombination loss with a rate. Warranty schedules are negotiated loss budgets: first-year allowance, then linear decline to a guaranteed fraction at year 25. Fleet monitoring that attributes observed decline to mechanisms can distinguish normal ageing from actionable defects while warranty remedies still exist. Without the budget framework, degradation is a single disappointing number; with it, degradation is a set of named processes with owners and countermeasures.

> **Misconception:** The missing 75% is mostly reflection and poor materials, so a better coating or purer silicon could approach 80% efficiency. Spectrum losses alone cap a silicon single junction near one third; reflection is a few percent, and the remaining fight is over recombination millivolts.

## Worked examples

1. **Spectral budget.** Per 100 units incident: sub-gap 19, thermalisation 33. Remaining maximum pair energy = 48 units. A 24% cell converts half of that remainder.
2. **Recombination millivolts.** Electroluminescence external quantum efficiency 0.5%: voltage below radiative limit = V_T ln(1/0.005) = 25.85 × ln 200 = 25.85 × 5.30 = 137 mV.
3. **Cell-to-module.** Cells at 24.5% efficiency, module at 22.8%: absolute loss 1.7 points, relative loss 1.7/24.5 = 6.9%.

## Exercises

1. Incident 1000 W/m². Using the text budget, state power lost to sub-gap photons and to thermalisation, and the remainder.
2. EL quantum efficiency improves from 0.2% to 2%. Find V_oc gain in mV.
3. Module efficiency 21.5%, cell efficiency 23.6%. Find cell-to-module relative loss.
4. A module degrades 0.5%/yr for 24 years after year one at 98% of nameplate. Estimate output fraction at year 25. (0.995²⁴ ≈ 0.887.)
5. Soiling cuts irradiance 4%; temperature cuts power a further 11%; inverter efficiency 97%. Starting from nameplate-proportional power 100 units, find delivered units.
6. Rank these by typical size for a silicon module at STC: reflection, sub-gap, thermalisation, grid shading. Justify in one line each.

## Solutions

1. Sub-gap ≈ 190 W/m²; thermalisation ≈ 330 W/m²; remainder ≈ 480 W/m² as pair energy at the band edge.
2. Gain = V_T ln(2/0.2) = 25.85 × ln 10 = 59.5 mV.
3. Relative loss = (23.6 − 21.5)/23.6 = 8.9%.
4. Fraction = 0.98 × 0.887 = 0.869, about 87% of nameplate.
5. 100 × 0.96 × 0.89 × 0.97 = 82.9 units.
6. Thermalisation (~33%) > sub-gap (~19%) > reflection (1–3% after coating) ≈ grid shading (2–4%). Spectrum losses dominate; optical losses are single-digit.

## Essay prompts

1. Construct a loss budget from 100 units of AM1.5G sunlight to a 23% module, classifying each loss as fundamental, device, or system, and identify the largest reducible term.
2. Electroluminescence efficiency measures distance from the radiative limit. Explain the physics and compute the voltage penalty at 0.1%, 1% and 10% emission efficiency.
